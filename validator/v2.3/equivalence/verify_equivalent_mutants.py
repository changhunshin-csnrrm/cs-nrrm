"""Check the three surviving mutants (X08, X20, X21) against the unmodified v2.3.0 validator.

The mutants are built from the definitions in mutate_v2_3.py, in temporary copies.
This supports the reasoning in MUTANT_EQUIVALENCE.md; it is not a formal proof.
Usage: python verify_equivalent_mutants.py --output NEW.json [--csv PUBLIC.csv]
Exit codes: 0 no difference; 1 difference found; 2 invalid arguments.
"""
import argparse
import csv
import hashlib
import importlib.util
import itertools
import json
import os
import platform
import random
import sys
import tempfile
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import mutate_v2_3 as R  # noqa: E402

SOURCE = (ROOT / R.VALIDATOR).read_text(encoding='utf-8')
IGNORED = ('validator_sha256', 'runtime')


def load(folder, name, source):
    path = Path(folder) / f'{name}.py'
    path.write_bytes(source.encode('utf-8'))
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def outcome(function, *args):
    try:
        return function(*args)
    except Exception as exc:  # the exact type and message are part of the behaviour
        return type(exc).__name__, str(exc)


def interval_inputs():
    """Every ASCII year; every real date 0001-01-01..9999-12-31; every ##-## and ##:##:## spelling."""
    for year in range(10000):
        yield 'all 4-digit years', f'{year:04d}', 'unknown'
    day, end = date(1, 1, 1), date(9999, 12, 31)
    while True:
        yield 'all real dates', f'{day.year:04d}-{day.month:02d}-{day.day:02d}', 'unknown'
        if day == end:
            break
        day += timedelta(days=1)
    for year in ('0000', '0001', '0004', '1900', '2000', '2023', '2024', '9998', '9999'):
        for month, dom in itertools.product(range(100), repeat=2):
            yield 'all month-day spellings, 9 years', f'{year}-{month:02d}-{dom:02d}', 'unknown'
    for n in range(10 ** 6):
        yield 'all time spellings', '2024-02-29', f'{n // 10000:02d}:{n // 100 % 100:02d}:{n % 100:02d}'


def random_csv(rng, fields):
    """Mostly irregular CSV: short, long and blank rows, blank-like cells, altered headers."""
    header = list(fields)
    change = rng.random()
    if change < 0.1:
        header.pop(rng.randrange(10))
    elif change < 0.2:
        header[rng.randrange(10)] = rng.choice(header)
    elif change < 0.3:
        header.append('extra')
    lines, count = [header], rng.randint(1, 5)
    for n in range(1, count + 1):
        line = [f'CSNRRM-OBS-{n:04d}', rng.choice(['2025', '2025-01-01', '2025-01-02', '9998-12-31', '9999', 'bad']),
                rng.choice(['unknown', '08:00:00', '09:00:00', '24:00:00']), str(n), 'region',
                'none' if n == 1 else f'CSNRRM-OBS-{n - 1:04d}',
                'none' if n == count else f'CSNRRM-OBS-{n + 1:04d}', 'selected', 'high', 'note']
        for _ in range(rng.choice([0, 0, 1, 2])):
            line[rng.randrange(10)] = rng.choice(['', ' ', '\t', '\u3000', '\u200b', 'x'])
        shape = rng.random()
        if shape < 0.2:
            line = line[:rng.randint(1, 9)]
        elif shape < 0.3:
            line += ['more'] * rng.randint(1, 2)
        lines.append(line)
    return lines


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--output', type=Path, required=True, help='new file to create')
    parser.add_argument('--csv', type=Path, help='public representative CSV (read only)')
    parser.add_argument('--cases', type=int, default=20000)
    parser.add_argument('--seed', type=int, default=20261230)
    args = parser.parse_args()
    if os.path.lexists(args.output):
        parser.error('--output already exists')
    definitions = {name.split()[0]: (name, old, new) for name, old, new in R.SET_B if name in R.EQUIVALENT}
    with tempfile.TemporaryDirectory() as folder:
        original = load(folder, 'original', SOURCE)
        mutants, used = {}, {}
        for key, (name, old, new) in definitions.items():
            assert SOURCE.count(old) == 1
            mutants[key] = load(folder, key, SOURCE.replace(old, new))
            used[key] = {'name': name, 'original_text': old, 'mutated_text': new}

        # 1. interval(): only X21 changes this function. Exception types also settle X20.
        tried, kinds, differences = Counter(), Counter(), []
        for group, day, clock in interval_inputs():
            expected = outcome(original.interval, day, clock)
            tried[group] += 1
            kinds['accepted' if isinstance(expected[0], datetime) else ': '.join(expected)] += 1
            if outcome(mutants['X21'].interval, day, clock) != expected:
                differences.append(['X21 interval', day, clock])

        # 2. Cutoff arithmetic inside the same try block, at the extremes of the cutoff date.
        path = Path(folder) / 'case.csv'
        cutoffs = [None, datetime(1, 1, 1), datetime(2025, 1, 1), datetime(9999, 12, 31)]

        # 3. validate(): complete reports for irregular files, and the value types DictReader produces.
        rng, types, issues = random.Random(args.seed), Counter(), Counter()
        strip = lambda report: {k: v for k, v in report.items() if k not in IGNORED}
        for case in range(args.cases):
            with path.open('w', encoding='utf-8', newline='') as handle:
                csv.writer(handle).writerows(random_csv(rng, original.FIELDS))
            with path.open(encoding='utf-8', newline='') as handle:
                for record in csv.DictReader(handle, strict=True):
                    types.update(type(record.get(k)).__name__ for k in original.FIELDS)
            cutoff = rng.choice(cutoffs)
            expected = outcome(original.validate, path, None, cutoff)
            issues.update(expected['issue_counts'].keys())
            for key, module in mutants.items():
                if strip(outcome(module.validate, path, None, cutoff)) != strip(expected):
                    differences.append([key, 'random case', case])
        public = 'not checked'
        if args.csv:
            expected = strip(original.validate(args.csv, 585))
            public = {key: strip(module.validate(args.csv, 585)) == expected for key, module in mutants.items()}

    overflow = sum(n for kind, n in kinds.items() if kind.startswith('OverflowError'))
    ok = (not differences and not overflow and set(types) <= {'str', 'NoneType'}
          and not any(k.startswith('ValueError: invalid canonical') for k in kinds)
          and (public == 'not checked' or all(public.values())))
    report = {'python': platform.python_version(), 'platform': platform.platform(),
              'validator_sha256': hashlib.sha256((ROOT / R.VALIDATOR).read_bytes()).hexdigest(),
              'mutants': used, 'interval_inputs': dict(tried), 'interval_outcomes': dict(kinds),
              'overflow_errors': overflow,
              'canonical_backstop_triggered': sum(n for k, n in kinds.items() if 'invalid canonical' in k),
              'random_csv_cases': args.cases, 'seed': args.seed, 'field_value_types': dict(types),
              'random_cases_per_issue_type': dict(sorted(issues.items())),
              'public_csv_same_report': public,
              'difference_count': len(differences), 'differences': differences[:20], 'no_difference': ok}
    text = json.dumps(report, indent=2) + '\n'
    with open(args.output, 'x', encoding='utf-8') as handle:
        handle.write(text)
    print(text, end='')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
