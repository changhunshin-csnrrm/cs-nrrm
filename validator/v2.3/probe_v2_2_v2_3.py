"""Run the same synthetic situations through the v2.2 and v2.3 command lines and record both.

Finding IDs follow the 2026-12-30 reproduction report. Only temporary synthetic files are used.
Usage: python probe_v2_2_v2_3.py --output NEW.json   (exit 0 if every probe behaved as listed)
"""
import argparse
import json
import os
import platform
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = {'v2.2': HERE / 'reference_v2.2' / 'validate_csnrrm_v2_2.py', 'v2.3': HERE / 'validate_csnrrm_v2_3.py'}
HEADER = ('observation_id,observation_date,observation_time,sequence_order,anatomical_region,'
          'previous_observation_id,next_observation_id,source_type,confidence_level,observation_scope_note\n')
ROW = 'CSNRRM-OBS-0001,2025-07-01,08:00:00,1,region,none,none,selected,high,{}\n'
GOOD = HEADER + ROW.format('note')
HIDDEN = HEADER + ROW.format('"note') + ''.join(f'hidden line {n}\n' for n in range(100))


def situation(tool, folder, name):
    source, out = folder / 'in.csv', folder / 'out.json'
    extra, env = [], dict(os.environ)
    source.write_bytes((HIDDEN if name.startswith('P01') else GOOD).encode('utf-8'))
    if name.startswith('P01'):
        extra = ['--expected-count', '1']
    elif name.startswith('P02'):
        os.link(source, out)
    elif name.startswith('P03'):
        out.write_text('valuable', encoding='utf-8')
    elif name.startswith('P04'):
        out = folder / 'missing' / 'out.json'
    elif name.startswith('P05'):
        extra = ['--max-date', '']
    elif name.startswith('P11'):
        extra = ['--max-date', '2025-06-01']
    elif name.startswith('P14'):
        out, env['PYTHONIOENCODING'] = folder / '\uacb0\uacfc.json', 'cp1252'
    before = source.read_bytes()
    proc = subprocess.run([sys.executable, '-B', str(tool), str(source), '--output', str(out)] + extra,
                          capture_output=True, text=True, env=env)
    seen = {'exit_code': proc.returncode, 'traceback': 'Traceback' in proc.stderr,
            'input_preserved': source.read_bytes() == before}
    if name.startswith('P03'):
        seen['existing_file_preserved'] = out.read_text(encoding='utf-8') == 'valuable'
    elif out.is_file() and seen['input_preserved'] and not name.startswith('P02'):
        seen['issue_counts'] = json.loads(out.read_text(encoding='utf-8'))['issue_counts']
    seen['last_stderr_line'] = (proc.stderr.strip().splitlines() or [''])[-1].replace(str(folder), '<tmp>')
    return seen


# name: (v2.2 exit code, v2.3 exit code)
EXPECTED = {
    'control: valid CSV': (0, 0),
    'P01 unterminated quote hides 100 lines, expected count 1': (0, 1),
    'P02 output is a hard link to the input': (0, 2),
    'P03 output file already exists': (0, 2),
    'P04 output directory is missing': (1, 3),
    'P05 empty --max-date': (0, 2),
    'P11 cutoff earlier than the record (control)': (1, 1),
    'P14 non-ASCII output name on a cp1252 console': (1, 0),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--output', type=Path, required=True, help='new file to create')
    args = parser.parse_args()
    if os.path.lexists(args.output):
        parser.error('--output already exists')
    results, ok = {}, True
    for name, codes in EXPECTED.items():
        results[name] = {}
        for (version, tool), code in zip(TOOLS.items(), codes):
            with tempfile.TemporaryDirectory() as folder:
                results[name][version] = seen = situation(tool, Path(folder), name)
            ok = ok and seen['exit_code'] == code and (version == 'v2.2' or seen['input_preserved'])
    report = {'runtime': {'python': platform.python_version(), 'platform': platform.platform()},
              'all_as_listed': ok, 'probes': results}
    text = json.dumps(report, indent=2) + '\n'
    with open(args.output, 'x', encoding='utf-8') as handle:
        handle.write(text)
    print(text, end='')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
