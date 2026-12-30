#!/usr/bin/env python3
"""CS-NRRM public representative CSV structural validator v2.3.0 (Python 3.9+).
Release status: see README.md. The version number alone does not show founder approval.
Read-only input; structural checks do not verify original archive or clinical claims.

Exit codes: 0 no structural issues; 1 structural issues reported in the JSON;
2 invalid arguments or refused output path; 3 file input/output failure;
4 unexpected internal error. An existing output path is never overwritten
and no file is ever deleted; after a failed write an incomplete new file may remain.
Once the arguments are accepted, a closed or unwritable console does not change these codes.
"""
import argparse
import csv
import hashlib
import io
import json
import os
import platform
import re
import sys
import traceback
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

VERSION = '2.3.0'
EXIT_OK, EXIT_ISSUES, EXIT_USAGE, EXIT_IO, EXIT_INTERNAL = 0, 1, 2, 3, 4
FIELDS = ['observation_id','observation_date','observation_time','sequence_order',
          'anatomical_region','previous_observation_id','next_observation_id',
          'source_type','confidence_level','observation_scope_note']
CONFIDENCE = {'high', 'medium', 'low'}


def interval(date, time):
    """Closed possible-time interval. Only ASCII YYYY, YYYY-MM-DD and HH:MM:SS."""
    if re.fullmatch(r'[0-9]{4}', date):
        year = int(date)
        if not 1 <= year <= 9998:
            raise ValueError('year outside supported range 0001..9998')
        if time != 'unknown':
            raise ValueError('year-only date requires unknown time')
        return datetime(year, 1, 1), datetime(year+1, 1, 1)-timedelta(microseconds=1)
    if not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', date):
        raise ValueError('date must be ASCII YYYY or YYYY-MM-DD')
    try:
        day = datetime.strptime(date, '%Y-%m-%d')
    except ValueError as exc:
        raise ValueError('invalid calendar date') from exc
    if f'{day.year:04d}-{day.month:02d}-{day.day:02d}' != date:
        raise ValueError('invalid canonical date')
    if day.year > 9998:
        raise ValueError('year outside supported range 0001..9998')
    if time == 'unknown':
        return day, day+timedelta(days=1)-timedelta(microseconds=1)
    if not re.fullmatch(r'[0-9]{2}:[0-9]{2}:[0-9]{2}', time):
        raise ValueError('time must be ASCII HH:MM:SS or unknown')
    try:
        clock = datetime.strptime(time, '%H:%M:%S').time()
    except ValueError as exc:
        raise ValueError('invalid clock time') from exc
    point = datetime.combine(day.date(), clock)
    return point, point


def validate(path, expected_count=None, max_date=None):
    path = Path(path)
    raw = path.read_bytes()
    issues = []
    try:
        decoded = raw.decode('utf-8-sig')
    except UnicodeDecodeError as exc:
        decoded = ''
        issues.append({'type': 'invalid_encoding', 'detail': 'Input must be UTF-8 or UTF-8 with BOM'})
    columns, rows, last_line = [], [], 0
    try:
        if '\0' in decoded:  # Python 3.11+ would otherwise accept NUL; older versions reject it.
            raise csv.Error('NUL character in input')
        reader = csv.DictReader(io.StringIO(decoded, newline=''), strict=True)
        columns = reader.fieldnames or []
        last_line = reader.line_num
        for parsed in reader:
            rows.append(parsed)
            last_line = reader.line_num
    except (csv.Error, UnicodeError) as exc:
        columns, rows = [], []
        issues.append({'type': 'csv_parse_error',
                       'detail': f'{exc} (last complete record ended at physical line {last_line})'})
    # Correctly quoted line breaks are legal CSV, so they are a warning, not an issue.
    # They matter because one field can then hold text that looks like further records.
    warnings = [{'type': 'embedded_line_break', 'id': r.get('observation_id') or ''} for r in rows
                if any(isinstance(v, str) and ('\n' in v or '\r' in v) for v in r.values())]
    if columns != FIELDS:
        issues.append({'type': 'schema', 'detail': 'Header must match expected ten columns in order'})
    if not rows:
        issues.append({'type': 'empty_dataset'})
    if expected_count is not None and len(rows) != expected_count:
        issues.append({'type': 'unexpected_record_count', 'expected': expected_count, 'actual': len(rows)})
    ids = [r.get('observation_id', '') or '' for r in rows]
    for identifier, frequency in sorted(Counter(ids).items()):
        if frequency > 1:
            issues.append({'type': 'duplicate_id', 'id': identifier})
    counts = Counter()
    intervals = []
    for i, row in enumerate(rows):
        rid = ids[i]
        if None in row or any(not isinstance(row.get(k), str) or not row.get(k, '').strip() for k in FIELDS):
            issues.append({'type': 'missing_or_extra_field', 'id': rid})
        if rid != f'CSNRRM-OBS-{i+1:04d}':
            issues.append({'type': 'id_sequence', 'id': rid, 'expected': f'CSNRRM-OBS-{i+1:04d}'})
        if row.get('sequence_order') != str(i+1):
            issues.append({'type': 'sequence_order', 'id': rid})
        expected_prev = 'none' if i == 0 else ids[i-1]
        expected_next = 'none' if i == len(rows)-1 else ids[i+1]
        if row.get('previous_observation_id') != expected_prev:
            issues.append({'type': 'previous_link', 'id': rid})
        if row.get('next_observation_id') != expected_next:
            issues.append({'type': 'next_link', 'id': rid})
        confidence = row.get('confidence_level', '') or ''
        if confidence not in CONFIDENCE:
            issues.append({'type': 'invalid_confidence_level', 'id': rid, 'value': confidence})
        else:
            counts['confidence_' + confidence] += 1
        if row.get('observation_time') == 'unknown':
            counts['unknown_time'] += 1
        region = row.get('anatomical_region') or ''
        if region.lower().startswith('unknown'):
            counts['unknown_region'] += 1
        if region != region.strip():
            issues.append({'type': 'noncanonical_region_whitespace', 'id': rid})
        if re.fullmatch(r'[0-9]{4}', row.get('observation_date') or ''):
            counts['year_only_date'] += 1
        try:
            bounds = interval(row.get('observation_date') or '', row.get('observation_time') or '')
            # An imprecise interval is after the cutoff only if its earliest possible time is later.
            # A separate issue reports intervals straddling the cutoff.
            if max_date is not None:
                cutoff_end = datetime.combine(max_date.date(), datetime.max.time())
                if bounds[0] > cutoff_end:
                    issues.append({'type': 'date_after_max_date', 'id': rid})
                elif bounds[1] > cutoff_end:
                    issues.append({'type': 'date_interval_exceeds_max_date', 'id': rid})
            intervals.append(bounds)
        except (ValueError, OverflowError) as exc:
            issues.append({'type': 'invalid_timestamp', 'id': rid, 'detail': str(exc)})
            intervals.append(None)
    ambiguous_adjacent, tied_adjacent = [], []
    for i in range(1, len(rows)):
        a, b = intervals[i-1], intervals[i]
        if a is None or b is None:
            continue
        pair = {'previous_id': ids[i-1], 'current_id': ids[i]}
        if a[0] > b[1]:
            issues.append({'type': 'definite_chronological_inversion', **pair})
        elif a[0] == a[1] == b[0] == b[1]:
            tied_adjacent.append(pair)
        elif a[0] <= b[1] and b[0] <= a[1]:
            ambiguous_adjacent.append(pair)
    # At most one witness per later row, excluding the adjacent pair (already checked).
    # Track max start among indices <= i-2; do not suppress a valid nonadjacent witness.
    latest_start, latest_index = None, None
    for i, bounds in enumerate(intervals):
        if i >= 2:
            candidate = intervals[i-2]
            if candidate is not None and (latest_start is None or candidate[0] > latest_start):
                latest_start, latest_index = candidate[0], i-2
        if bounds is not None and latest_start is not None and latest_start > bounds[1]:
            issues.append({'type': 'nonadjacent_chronological_inversion',
                           'earlier_id': ids[latest_index], 'later_id': ids[i]})
    global_overlap_count = 0
    exact_tie_pairs = 0
    for i, a in enumerate(intervals):
        if a is None:
            continue
        for b in intervals[i+1:]:
            if b is not None and a[0] <= b[1] and b[0] <= a[1]:
                global_overlap_count += 1
                if a[0] == a[1] == b[0] == b[1]:
                    exact_tie_pairs += 1
    counts['temporally_ambiguous_adjacent_pairs'] = len(ambiguous_adjacent)
    counts['identical_timestamp_adjacent_pairs'] = len(tied_adjacent)
    counts['overlapping_all_record_pairs_including_ties'] = global_overlap_count
    counts['identical_timestamp_all_record_pairs'] = exact_tie_pairs
    issue_counts = Counter(issue['type'] for issue in issues)
    return {
        'validator_version': VERSION,
        'source_file': path.name,
        'sha256': hashlib.sha256(raw).hexdigest(),
        'validator_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'runtime': {'python': platform.python_version(), 'platform': platform.platform()},
        'validation_parameters': {'expected_count': expected_count,
                                 'max_date': f'{max_date.year:04d}-{max_date.month:02d}-{max_date.day:02d}' if max_date else None},
        'record_count': len(rows), 'columns': columns,
        'counts': dict(sorted(counts.items())),
        'temporally_ambiguous_adjacent_pairs': ambiguous_adjacent,
        'identical_timestamp_adjacent_pairs': tied_adjacent,
        'issue_counts': dict(sorted(issue_counts.items())), 'issues': issues,
        'warnings': warnings,
        'interpretation': ('Structural checks on this public CSV only. Row-derived IDs and links do not prove '
                           'continuity in the private archive. Interval overlap is not an ordering error. '
                           'No private-original, clinical, or ground-truth verification.')
    }


def print_message(message):
    """Print to stderr. A closed or unwritable stderr must not change the exit code."""
    if sys.stderr is None:  # closed before start; print() would fall back to stdout
        return
    try:
        print(message, file=sys.stderr, flush=True)
    except (OSError, ValueError):
        sys.stderr = open(os.devnull, 'w')  # avoid a second failure at interpreter shutdown


def write_new_file(path, data):
    """Create path exclusively and write data. Never replaces, follows or deletes a path.

    After a failed write the incomplete file is left in place: another program may have put its
    own file at this path in the meantime, and deleting by path could remove that file (R23-01).
    """
    handle = open(path, 'xb')  # exclusive creation: refuses hard links, symlinks and races
    try:
        with handle:
            handle.write(data)
    except BaseException:
        print_message(f'error: writing failed; an incomplete file may remain at {ascii(str(path))}; '
                      'it is not a valid result')
        raise


def print_summary(result, output):
    """Console output only. The JSON is already saved, so a console failure is not fatal."""
    if sys.stdout is None:  # closed before start
        return
    try:
        if hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(errors='backslashreplace')
        print(json.dumps({k: result[k] for k in ('record_count', 'counts', 'issue_counts')}, indent=2))
        print('Saved:', output)
        sys.stdout.flush()
    except (OSError, ValueError) as exc:
        print_message(f'warning: result saved, but console output failed: {exc}')
        sys.stdout = open(os.devnull, 'w')  # avoid a second failure at interpreter shutdown


def run(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('csv_file', type=Path)
    parser.add_argument('--output', type=Path, default=Path('validation_result_v2_3.json'),
                        help='New file to create; an existing path is refused (default: %(default)s)')
    parser.add_argument('--expected-count', type=int, default=None)
    parser.add_argument('--max-date', type=str, default=None, help='Optional cutoff YYYY-MM-DD')
    args = parser.parse_args(argv)
    if not args.csv_file.is_file():
        parser.error('CSV file not found')
    max_date = None
    if args.max_date is not None:
        try:
            max_date = datetime.strptime(args.max_date, '%Y-%m-%d')
            if f'{max_date.year:04d}-{max_date.month:02d}-{max_date.day:02d}' != args.max_date:
                raise ValueError('noncanonical date')
        except ValueError:
            parser.error('--max-date must be a valid YYYY-MM-DD')
    if args.expected_count is not None and args.expected_count < 1:
        parser.error('--expected-count must be >= 1')
    if args.output.exists() and os.path.samefile(args.output, args.csv_file):
        parser.error('--output cannot overwrite input CSV (same file, including links)')
    if os.path.lexists(args.output):
        parser.error('--output already exists; choose a new file name')
    if not args.output.parent.is_dir():
        print_message(f'error: output directory does not exist: {args.output.parent}')
        return EXIT_IO
    result = validate(args.csv_file, args.expected_count, max_date)
    text = json.dumps(result, indent=2, ensure_ascii=False) + '\n'
    try:
        # backslashreplace keeps undecodable file-name bytes as valid JSON escapes.
        write_new_file(args.output, text.encode('utf-8', errors='backslashreplace'))
    except FileExistsError:
        parser.error('--output already exists; choose a new file name')
    for warning in result['warnings']:
        # ascii() keeps text from the CSV on one printable line (R23-02); the JSON has the exact ID.
        print_message(f"warning: {warning['type']} in record {ascii(warning['id'])}")
    print_summary(result, args.output)
    return EXIT_ISSUES if result['issues'] else EXIT_OK


def main(argv=None):
    try:
        return run(argv)
    except OSError as exc:
        print_message(f'error: file input/output failed: {exc}')
        return EXIT_IO
    except Exception:
        print_message(traceback.format_exc() + 'error: unexpected internal error; no validation conclusion')
        return EXIT_INTERNAL


if __name__ == '__main__':
    sys.exit(main())
