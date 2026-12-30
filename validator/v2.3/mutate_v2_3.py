"""Mutation testing for CS-NRRM Validator v2.3.0. Run beside the validator and its tests.

Only temporary copies are modified. A score describes these selected mutants only; it is not
exhaustive coverage and not a proof of correctness.

Exit codes (P12): 0 every mutant had its expected outcome; 1 a mutant survived, timed out, was
invalid, was skipped, or an "equivalent" mutant was unexpectedly detected; 2 unusable run
(baseline tests fail, no mutant selected, bad arguments).
"""
import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
VALIDATOR = 'validate_csnrrm_v2_3.py'
TESTS = ['test_validate_csnrrm_v2_3', 'test_v2_1_mutation_gaps', 'test_audit_new', 'test_audit_bug_repro',
         'test_claude_2026_11_24', 'test_v2_3_regressions']

# Set A: the 30 mutants of the v2.2 runner, definitions unchanged.
SET_A = [
    ('adjacent inversion > to >=', 'if a[0] > b[1]:', 'if a[0] >= b[1]:'),
    ('adjacent overlap inclusive to strict', 'elif a[0] <= b[1] and b[0] <= a[1]:', 'elif a[0] < b[1] and b[0] < a[1]:'),
    ('nonadjacent > to >=', 'latest_start > bounds[1]:', 'latest_start >= bounds[1]:'),
    ('nonadjacent candidate > to >=', 'candidate[0] > latest_start', 'candidate[0] >= latest_start'),
    ('global overlap inclusive to strict', 'if b is not None and a[0] <= b[1] and b[0] <= a[1]:', 'if b is not None and a[0] < b[1] and b[0] < a[1]:'),
    ('drop previous_link check', "if row.get('previous_observation_id') != expected_prev:", 'if False:'),
    ('drop next_link check', "if row.get('next_observation_id') != expected_next:", 'if False:'),
    ('drop sequence_order check', "if row.get('sequence_order') != str(i+1):", 'if False:'),
    ('drop id_sequence check', "if rid != f'CSNRRM-OBS-{i+1:04d}':", 'if False:'),
    ('drop duplicate_id check', 'if frequency > 1:', 'if False:'),
    ('drop schema check', 'if columns != FIELDS:', 'if False:'),
    ('drop max_date after check', 'if bounds[0] > cutoff_end:', 'if False:'),
    ('drop max_date interval straddle', 'elif bounds[1] > cutoff_end:', 'elif False:'),
    ('drop missing_or_extra_field', 'if None in row or any(', 'if False and any('),
    ('confidence set add unknown', "CONFIDENCE = {'high', 'medium', 'low'}", "CONFIDENCE = {'high', 'medium', 'low', 'unknown'}"),
    ('year range 1..9998 to 0..9999', 'if not 1 <= year <= 9998:', 'if not 0 <= year <= 9999:'),
    ('year-only requires unknown drop', "if time != 'unknown':\n            raise ValueError('year-only date requires unknown time')", "if False:\n            raise ValueError('x')"),
    ('unknown_region case insensitive to sensitive', "region.lower().startswith('unknown')", "region.startswith('unknown')"),
    ('tie both sites to starts equal', 'a[0] == a[1] == b[0] == b[1]', 'a[0] == b[0]'),
    ('drop empty_dataset', 'if not rows:', 'if False:'),
    ('drop expected_count', 'if expected_count is not None and len(rows) != expected_count:', 'if False:'),
    ('drop confidence tally', "counts['confidence_' + confidence] += 1", 'pass'),
    ('drop year_only tally', "counts['year_only_date'] += 1", 'pass'),
    ('drop unknown_time tally', "counts['unknown_time'] += 1", 'pass'),
    ('replace csv sha256', 'hashlib.sha256(raw).hexdigest()', "'0'"),
    ('replace validator sha256', 'hashlib.sha256(Path(__file__).read_bytes()).hexdigest()', "'0'"),
    ('drop ambiguous append', 'ambiguous_adjacent.append(pair)', 'pass'),
    ('drop exact ties count', 'exact_tie_pairs += 1', 'pass'),
    ('drop whitespace region check', 'if region != region.strip():', 'if False:'),
    ('drop invalid encoding issue', "issues.append({'type': 'invalid_encoding', 'detail': 'Input must be UTF-8 or UTF-8 with BOM'})", 'pass'),
]

# Set B: the 32 mutants of the 2026-11-24 Claude review. Only X25 is adapted, because the
# exit statement it targets was rewritten in v2.3.
SET_B = [
    ('X01 adjacent None-skip continue->pass', "        if a is None or b is None:\n            continue\n        pair", "        if a is None or b is None:\n            pass\n        pair"),
    ('X02 nonadj candidate None guard removed', 'if candidate is not None and (latest_start', 'if (latest_start'),
    ('X03 nonadj bounds None guard removed', 'if bounds is not None and latest_start is not None and', 'if latest_start is not None and'),
    ('X04 global a None skip removed', "        if a is None:\n            continue\n        for b in", "        for b in"),
    ('X05 global b None guard removed', 'if b is not None and a[0] <= b[1]', 'if a[0] <= b[1]'),
    ('X06 global overlap drops a[0]<=b[1] clause', 'if b is not None and a[0] <= b[1] and b[0] <= a[1]:', 'if b is not None and b[0] <= a[1]:'),
    ('X07 global tie requires only a[0]==b[0] in tie-count', "if a[0] == a[1] == b[0] == b[1]:\n                    exact_tie_pairs", "if a[0] == b[0]:\n                    exact_tie_pairs"),
    ('X08 short-row isinstance guard removed', "any(not isinstance(row.get(k), str) or not row.get(k, '').strip() for k in FIELDS)", "any(not (row.get(k) or '').strip() for k in FIELDS)"),
    ('X09 extra-field detection (None in row) removed', 'if None in row or any(', 'if any('),
    ('X10 year-only count regex ASCII->\\d', "re.fullmatch(r'[0-9]{4}', row.get('observation_date') or '')", "re.fullmatch(r'\\d{4}', row.get('observation_date') or '')"),
    ('X11 year-only interval regex fullmatch->match', "if re.fullmatch(r'[0-9]{4}', date):", "if re.match(r'[0-9]{4}', date):"),
    ('X12 time regex ASCII->\\d', "re.fullmatch(r'[0-9]{2}:[0-9]{2}:[0-9]{2}', time)", "re.fullmatch(r'\\d{2}:\\d{2}:\\d{2}', time)"),
    ('X13 date regex ASCII->\\d (canonical check backstops)', "re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', date)", "re.fullmatch(r'\\d{4}-\\d{2}-\\d{2}', date)"),
    ('X14 day end -1us -> -1s (equiv at 1s granularity?)', "return day, day+timedelta(days=1)-timedelta(microseconds=1)", "return day, day+timedelta(days=1)-timedelta(seconds=1)"),
    ('X15 year-only end -1us -> -1s', "datetime(year+1, 1, 1)-timedelta(microseconds=1)", "datetime(year+1, 1, 1)-timedelta(seconds=1)"),
    ('X16 report record_count -> 0', "'record_count': len(rows)", "'record_count': 0"),
    ('X17 report ambiguous pair list -> []', "'temporally_ambiguous_adjacent_pairs': ambiguous_adjacent,", "'temporally_ambiguous_adjacent_pairs': [],"),
    ('X18 report max_date param -> None', "'max_date': f'{max_date.year:04d}-{max_date.month:02d}-{max_date.day:02d}' if max_date else None", "'max_date': None"),
    ('X19 report columns -> []', "'columns': columns,", "'columns': [],"),
    ('X20 except drops OverflowError (reachable?)', "except (ValueError, OverflowError) as exc:", "except ValueError as exc:"),
    ('X21 remove canonical-date backstop', "    if f'{day.year:04d}-{day.month:02d}-{day.day:02d}' != date:\n        raise ValueError('invalid canonical date')\n", ""),
    ('X22 cutoff end-of-day -> start-of-day', 'datetime.max.time()', 'datetime.min.time()'),
    ('X23 interval invalid_timestamp detail dropped', "'detail': str(exc)})\n            intervals.append(None)", "})\n            intervals.append(None)"),
    ('X24 unknown_region startswith -> ==', "region.lower().startswith('unknown')", "region.lower() == 'unknown'"),
    ('X25 exit code always 0', "return EXIT_ISSUES if result['issues'] else EXIT_OK", "return EXIT_OK"),
    ('X26 adjacent loop range start 1->2', 'for i in range(1, len(rows)):\n        a, b', 'for i in range(2, len(rows)):\n        a, b'),
    ('X27 nonadj threshold i>=2 -> i>=3', 'if i >= 2:', 'if i >= 3:'),
    ('X28 nonadj uses intervals[i-1]', 'candidate = intervals[i-2]', 'candidate = intervals[i-1]'),
    ('X29 duplicate-id report id dropped', "issues.append({'type': 'duplicate_id', 'id': identifier})", "issues.append({'type': 'duplicate_id'})"),
    ('X30 sequence_order compare str(i+1)->str(i)', "!= str(i+1)", "!= str(i)"),
    ('X31 invalid_confidence value field dropped', ", 'value': confidence})", "})"),
    ('X32 year-only requires unknown time: raise->pass', "raise ValueError('year-only date requires unknown time')", "pass"),
]

# Set C: mutants of the code added or changed in v2.3.0. C10 is redefined in RC2: the unsafe
# deletion that RC1 performed is now the mutant. C31..C35 are new in RC2.
# RC3 moved stderr output into print_message(), so the target text of C10, C24 and C31 is adapted
# with the same meaning. C36..C43 are new in RC3 (exit-code findings E1..E4).
SET_C = [
    ('C01 drop strict parsing', ", strict=True)", ")"),
    ('C02 drop NUL rejection', "if '\\0' in decoded:", "if False:"),
    ('C03 drop warning for LF', "'\\n' in v or '\\r' in v", "'\\r' in v"),
    ('C04 drop warning for CR', "'\\n' in v or '\\r' in v", "'\\n' in v"),
    ('C05 report no warnings', "'warnings': warnings,", "'warnings': [],"),
    ('C06 parse error keeps partial rows', "        columns, rows = [], []\n", ""),
    ('C07 last-line tracking dropped', "            last_line = reader.line_num\n", ""),
    ('C08 header line tracking dropped', "        last_line = reader.line_num\n        for", "        for"),
    ('C09 exclusive create to overwrite', "open(path, 'xb')", "open(path, 'wb')"),
    ('C10 delete by path after failed write (R23-01)', "'it is not a valid result')\n",
     "'it is not a valid result')\n        os.unlink(path)\n"),
    ('C11 drop same-file check', "if args.output.exists() and os.path.samefile(args.output, args.csv_file):", "if False:"),
    ('C12 same-file check back to path equality', "os.path.samefile(args.output, args.csv_file)",
     "args.output.resolve() == args.csv_file.resolve()"),
    ('C13 drop early existing-output check', "if os.path.lexists(args.output):", "if False:"),
    ('C14 existing check follows links', "os.path.lexists(args.output)", "os.path.exists(args.output)"),
    ('C15 drop missing-directory check', "if not args.output.parent.is_dir():", "if False:"),
    ('C16 empty max-date ignored again (P05)', "if args.max_date is not None:", "if args.max_date:"),
    ('C17 cutoff not forwarded (P11)', "validate(args.csv_file, args.expected_count, max_date)",
     "validate(args.csv_file, args.expected_count, None)"),
    ('C18 expected count not forwarded', "validate(args.csv_file, args.expected_count, max_date)",
     "validate(args.csv_file, None, max_date)"),
    ('C19 OSError handler returns 1', "        return EXIT_IO\n    except Exception", "        return EXIT_ISSUES\n    except Exception"),
    ('C20 missing directory returns 1', "        return EXIT_IO\n    result", "        return EXIT_ISSUES\n    result"),
    ('C21 internal error returns 1', "return EXIT_INTERNAL", "return EXIT_ISSUES"),
    ('C22 internal error returns 0', "return EXIT_INTERNAL", "return EXIT_OK"),
    ('C23 drop console encoding fallback', "errors='backslashreplace')\n        print", "errors='strict')\n        print"),
    ('C24 console failure not caught', "except (OSError, ValueError) as exc:\n        print_message(", "except KeyError as exc:\n        print_message("),
    ('C25 file-name bytes crash JSON encoding', "text.encode('utf-8', errors='backslashreplace')", "text.encode('utf-8')"),
    ('C26 late FileExistsError not handled', "    except FileExistsError:\n", "    except ZeroDivisionError:\n"),
    ('C27 warnings not printed', "for warning in result['warnings']:", "for warning in []:"),
    ('C28 noncanonical max-date accepted', "!= args.max_date:", "!= args.max_date and False:"),
    ('C29 expected-count lower bound dropped', "args.expected_count < 1", "args.expected_count < 0"),
    ('C30 missing input not refused', "if not args.csv_file.is_file():", "if False:"),
    ('C31 failed write swallowed', "'it is not a valid result')\n        raise\n", "'it is not a valid result')\n"),
    ('C32 incomplete file not mentioned', "an incomplete file may remain at", "no result was saved at"),
    ('C33 record ID printed raw (R23-02)', "{ascii(warning['id'])}", "{warning['id']}"),
    ('C34 record ID escaped as JSON only', "{ascii(warning['id'])}", "{json.dumps(warning['id'])}"),
    ('C35 warning ID altered in the JSON', "'id': r.get('observation_id') or ''} for r", "'id': ascii(r.get('observation_id') or '')} for r"),
    ('C36 closed stdout not handled (E1)', "    if sys.stdout is None:  # closed before start\n        return\n", ""),
    ('C37 stderr failure not caught (E2, E3, E4)', "    except (OSError, ValueError):\n        sys.stderr", "    except KeyError:\n        sys.stderr"),
    ('C38 failed stderr not replaced', "        sys.stderr = open(os.devnull, 'w')", "        pass"),
    ('C39 closed stderr falls back to stdout', "    if sys.stderr is None:  # closed before start; print() would fall back to stdout\n        return\n", ""),
    ('C40 warning printed directly (E2)', """print_message(f"warning: {warning['type']} in record {ascii(warning['id'])}")""",
     """print(f"warning: {warning['type']} in record {ascii(warning['id'])}", file=sys.stderr)"""),
    ('C41 console failure notice printed directly (E3)', "print_message(f'warning: result saved, but console output failed: {exc}')",
     "print(f'warning: result saved, but console output failed: {exc}', file=sys.stderr)"),
    ('C42 file error printed directly (E4)', "print_message(f'error: file input/output failed: {exc}')",
     "print(f'error: file input/output failed: {exc}', file=sys.stderr)"),
    ('C43 internal error printed directly (E4)', "print_message(traceback.format_exc() + 'error: unexpected internal error; no validation conclusion')",
     "print(traceback.format_exc() + 'error: unexpected internal error; no validation conclusion', file=sys.stderr)"),
]

# Mutants that cannot change behaviour. They are expected to survive and are reported separately.
EQUIVALENT = {
    'X08 short-row isinstance guard removed':
        'DictReader gives each of the ten columns a str or None, and both versions flag None and blank text.',
    'X20 except drops OverflowError (reachable?)':
        'Years are limited to 1..9998, so adding one day or one year cannot overflow; the branch is defensive.',
    'X21 remove canonical-date backstop':
        'The ASCII ####-##-## pattern plus strptime already implies the canonical spelling.',
}
# Text that legitimately occurs more than once.
MATCHES = {'tie both sites to starts equal': 2}
SETS = {'A': SET_A, 'B': SET_B, 'C': SET_C}


def run_tests(source, tests, timeout):
    """Run the tests against source in a temporary folder; return (outcome, detail)."""
    try:
        compile(source, VALIDATOR, 'exec')
    except SyntaxError as exc:
        return 'INVALID', f'mutant does not compile: {exc}'
    with tempfile.TemporaryDirectory() as folder:
        for name in TESTS:
            shutil.copy2(HERE / f'{name}.py', folder)
        Path(folder, VALIDATOR).write_bytes(source.encode('utf-8'))
        try:
            proc = subprocess.run([sys.executable, '-B', '-m', 'unittest'] + tests, cwd=folder,
                                  capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return 'TIMEOUT', f'no result within {timeout} s'
    ran = re.search(r'^Ran ([0-9]+) tests?', proc.stderr, re.M)
    if proc.returncode == 0 and ran and int(ran[1]):
        return 'SURVIVED', f'{ran[1]} tests passed'
    failed = re.search(r'^FAILED \((.+)\)$', proc.stderr, re.M)
    if failed and ran and '_FailedTest' not in proc.stderr:
        first = re.search(r'^(?:FAIL|ERROR): (\S+)', proc.stderr, re.M)
        return 'KILLED', f'{failed[1]}; first: {first[1] if first else "?"}'
    return 'INVALID', f'tests did not run normally (exit {proc.returncode}): {proc.stderr[-300:]}'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--sets', default='A,B,C', help='comma-separated mutant sets (default: %(default)s)')
    parser.add_argument('--only', default='', help='run only mutants whose name contains this text')
    parser.add_argument('--tests', nargs='+', choices=TESTS, default=TESTS, help='test modules to use')
    parser.add_argument('--timeout', type=float, default=120)
    parser.add_argument('--json', type=Path, help='write a new JSON report (never overwrites)')
    args = parser.parse_args(argv)
    if not set(args.sets.split(',')) <= set(SETS):
        parser.error('--sets accepts A, B and C')
    if args.json and os.path.lexists(args.json):
        parser.error('--json file already exists; choose a new file name')
    chosen = [(key, *mutant) for key in args.sets.split(',') for mutant in SETS[key] if args.only in mutant[0]]
    if not chosen:
        parser.error('no mutant selected')
    source = (HERE / VALIDATOR).read_text(encoding='utf-8')
    outcome, detail = run_tests(source, args.tests, args.timeout)
    if outcome != 'SURVIVED':
        print(f'BASELINE TESTS FAILED: {outcome}: {detail}', file=sys.stderr)
        return 2
    print(f'Baseline: PASS ({detail})')

    def evaluate(mutant):
        _, name, old, new = mutant
        found, wanted = source.count(old), MATCHES.get(name, 1)
        if found != wanted:
            return 'SKIPPED', f'target text found {found} times, expected {wanted}'
        return run_tests(source.replace(old, new), args.tests, args.timeout)
    with ThreadPoolExecutor(max_workers=os.cpu_count() or 1) as pool:
        outcomes = list(pool.map(evaluate, chosen))

    records, unexpected = [], 0
    for (key, name, _, _), (outcome, detail) in zip(chosen, outcomes):
        reason = EQUIVALENT.get(name)
        ok = outcome == ('SURVIVED' if reason else 'KILLED')
        unexpected += not ok
        note = f'expected, equivalent: {reason}' if reason and ok else detail
        print(f"{'ok ' if ok else '!! '} [{key}] {outcome:8} {name} -- {note}")
        records.append({'set': key, 'name': name, 'outcome': outcome, 'expected': ok,
                        'equivalent_reason': reason, 'detail': detail})
    summary = {}
    for key in args.sets.split(',') + ['all']:
        part = [r for r in records if key in ('all', r['set'])]
        tally = Counter(r['outcome'] for r in part)
        summary[key] = {'mutants': len(part), **{o.lower(): tally[o] for o in
                        ('KILLED', 'SURVIVED', 'TIMEOUT', 'INVALID', 'SKIPPED')},
                        'declared_equivalent': sum(r['equivalent_reason'] is not None for r in part)}
        print(f'set {key}: ' + ' '.join(f'{k}={v}' for k, v in summary[key].items()))
    code = 1 if unexpected else 0
    print(f'unexpected outcomes: {unexpected}; exit code {code}')
    if args.json:
        with open(args.json, 'x', encoding='utf-8') as handle:
            json.dump({'python': platform.python_version(), 'platform': platform.platform(),
                       'tests': args.tests, 'summary': summary, 'unexpected': unexpected,
                       'exit_code': code, 'mutants': records}, handle, indent=2)
            handle.write('\n')
    return code


if __name__ == '__main__':
    sys.exit(main())
