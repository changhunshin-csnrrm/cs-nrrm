"""Compare Validator v2.2.0 and v2.3.0 without modifying either.

1. AST comparison: which parts of the source are identical.
2. Public CSV: every v2.2 result field, and the checked-in v2.2 reference JSON.
3. Random well-formed synthetic datasets (fixed seed): every v2.2 result field.

Usage: python compare_v2_2_v2_3.py --csv PATH [--reference PATH] --output NEW.json
Exit codes: 0 no unexpected difference; 1 difference found; 2 invalid arguments.
Agreement shows that behaviour was preserved, not that either version is correct.
"""
import argparse
import ast
import csv
import hashlib
import importlib.util
import json
import os
import platform
import random
import sys
import tempfile
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE / 'reference_v2.2' / 'validate_csnrrm_v2_2.py'
NEW = HERE / 'validate_csnrrm_v2_3.py'
OLD_SHA = 'd5f79ffbbfc648e1c1b8f3e8eda95b88290e68600edc7ccf1604eb71364b2e5d'
CSV_SHA = '745beb502ee5ed4641ce1b4226315b45973effec304ba965e9513ad7292dfa13'
VERSION_FIELDS = {'validator_version', 'validator_sha256', 'runtime'}


def load(path):
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def differing(old, new, ignored=VERSION_FIELDS):
    """Names of the v2.2 fields whose value differs or is missing in the new result."""
    return sorted(k for k in old if k not in ignored and (k not in new or old[k] != new[k]))


def ast_comparison():
    def parts(path):
        tree = ast.parse(path.read_text(encoding='utf-8'))
        functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
        body = functions['validate'].body
        is_ids = lambda n: isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'ids'
        first = next(i for i, n in enumerate(body) if is_ids(n))
        dump = lambda nodes: [ast.dump(n) for n in nodes]
        return dump([functions['interval']]), dump(body[first:-1])  # after parsing, before the report dict
    old, new = parts(OLD), parts(NEW)
    return {'interval_function_identical': old[0] == new[0],
            'record_checks_and_temporal_logic_identical': old[1] == new[1]}


def random_rows(rng):
    rows = []
    for n in range(1, rng.randint(1, 12) + 1):
        kind = rng.random()
        date = f'{rng.choice([2024, 2025])}'
        time = 'unknown'
        if kind > 0.2:
            date += f'-{rng.randint(1, 2):02d}-{rng.randint(1, 3):02d}'
            if kind > 0.4:
                time = f'{rng.randint(0, 2):02d}:{rng.choice([0, 30]):02d}:00'
        if rng.random() < 0.04:
            date, time = rng.choice([('2025-02-30', 'unknown'), ('bad', 'x'), ('2025', '10:00:00'),
                                     ('9999', 'unknown'), ('2025-01-01', '24:00:00')])
        rows.append([f'CSNRRM-OBS-{n:04d}', date, time, str(n), rng.choice(['region', 'Unknown x', ' pad']),
                     'none' if n == 1 else f'CSNRRM-OBS-{n-1:04d}', f'CSNRRM-OBS-{n+1:04d}',
                     'selected', rng.choice(['high', 'medium', 'low']), rng.choice(['note', 'a, "b"', 'c'])])
    rows[-1][6] = 'none'
    if rng.random() < 0.3:  # damage one arbitrary cell
        rng.choice(rows)[rng.randrange(10)] = rng.choice(['', 'bad', '  ', 'CSNRRM-OBS-0001'])
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--csv', type=Path, required=True, help='public representative CSV (read only)')
    parser.add_argument('--reference', type=Path, help='checked-in validation_result_v2_2.json (read only)')
    parser.add_argument('--cases', type=int, default=5000)
    parser.add_argument('--seed', type=int, default=20261230)
    parser.add_argument('--output', type=Path, required=True, help='new file to create')
    args = parser.parse_args()
    if os.path.lexists(args.output):
        parser.error('--output already exists')
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    if sha(OLD) != OLD_SHA:
        parser.error('reference_v2.2 source does not match the published v2.2 SHA-256')
    if sha(args.csv) != CSV_SHA:
        parser.error('CSV does not match the published SHA-256')
    old, new = load(OLD), load(NEW)
    report = {'runtime': {'python': platform.python_version(), 'platform': platform.platform()},
              'sha256': {'v2.2': sha(OLD), 'v2.3': sha(NEW), 'public_csv': sha(args.csv)},
              'ignored_fields': sorted(VERSION_FIELDS), 'source': ast_comparison(), 'public_csv': {}}
    for label, params in {'expected_count_585': (585, None), 'no_options': (None, None),
                          'max_date_2020-01-01': (585, datetime(2020, 1, 1))}.items():
        a, b = old.validate(args.csv, *params), new.validate(args.csv, *params)
        report['public_csv'][label] = {
            'record_count': [a['record_count'], b['record_count']],
            'issue_total': [len(a['issues']), len(b['issues'])],
            'differing_v2.2_fields': differing(a, b), 'fields_only_in_v2.3': sorted(set(b) - set(a)),
            'v2.3_warnings': len(b['warnings'])}
        if label == 'expected_count_585':
            report['public_csv'][label]['counts'] = {'v2.2': a['counts'], 'v2.3': b['counts']}
            report['checked_in_reference_json'] = 'not checked' if not args.reference else {
                'sha256': sha(args.reference),
                'differing_fields': differing(json.loads(args.reference.read_text(encoding='utf-8')), b)}
    rng, mismatches, seen, clean = random.Random(args.seed), [], Counter(), 0
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'case.csv'
        for case in range(args.cases):
            with path.open('w', encoding='utf-8', newline='') as handle:
                writer = csv.writer(handle)
                writer.writerow(old.FIELDS)
                writer.writerows(random_rows(rng))
            params = (rng.choice([None, 5]), rng.choice([None, datetime(2025, 1, 2)]))
            a, b = old.validate(path, *params), new.validate(path, *params)
            seen.update(a['issue_counts'].keys())
            clean += not a['issues']
            if differing(a, b):
                mismatches.append({'case': case, 'fields': differing(a, b)})
    report['synthetic'] = {'seed': args.seed, 'cases': args.cases, 'cases_without_issues': clean,
                           'cases_per_issue_type': dict(sorted(seen.items())),
                           'mismatch_count': len(mismatches), 'mismatches': mismatches[:20]}
    ok = (all(report['source'].values()) and not mismatches
          and not any(v['differing_v2.2_fields'] for v in report['public_csv'].values())
          and not (args.reference and report['checked_in_reference_json']['differing_fields']))
    report['behaviour_preserved'] = ok
    text = json.dumps(report, indent=2) + '\n'
    with open(args.output, 'x', encoding='utf-8') as handle:
        handle.write(text)
    print(text, end='')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
