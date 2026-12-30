"""Tests of the mutation runner's own exit codes (P12). Not part of the mutated suite.
Run: python -m unittest -v test_mutation_runner
"""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import mutate_v2_3 as R

FAST = ['--tests', 'test_audit_bug_repro']  # one test, so most mutants survive it


class RunnerExitCodes(unittest.TestCase):
    def run_main(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                code = R.main(list(args))
            except SystemExit as exc:
                code = exc.code
        return code, out.getvalue()

    def run_mutant(self, old, new, tests=FAST):
        with mock.patch.dict(R.SETS, {'C': [('probe', old, new)]}):
            return self.run_main('--sets', 'C', *tests)

    def test_p12_survivor_gives_nonzero_exit(self):
        code, text = self.run_mutant("VERSION = '2.3.0'", "VERSION = 'x'")
        self.assertEqual(code, 1, text)
        self.assertIn('SURVIVED', text)

    def test_killed_mutant_gives_zero_exit(self):
        code, text = self.run_mutant('if not 1 <= year <= 9998:', 'if True:',
                                     ['--tests', 'test_v2_1_mutation_gaps', 'test_v2_3_regressions'])
        self.assertEqual(code, 0, text)
        self.assertIn('KILLED', text)

    def test_skipped_mutant_gives_nonzero_exit(self):
        code, text = self.run_mutant('text that is not in the source', '')
        self.assertEqual(code, 1, text)
        self.assertIn('SKIPPED', text)

    def test_broken_mutant_is_invalid_not_killed(self):
        for new in ('def broken(', "raise RuntimeError('at import')"):
            with self.subTest(new=new):
                code, text = self.run_mutant("VERSION = '2.3.0'", new)
                self.assertEqual(code, 1, text)
                self.assertIn('INVALID', text)

    def test_hanging_mutant_is_a_timeout_not_killed(self):
        code, text = self.run_mutant('def interval(date, time):\n', 'def interval(date, time):\n    while True: pass\n',
                                     FAST + ['--timeout', '3'])
        self.assertEqual(code, 1, text)
        self.assertIn('TIMEOUT', text)

    def test_failing_baseline_and_empty_selection_give_two(self):
        with mock.patch.object(R, 'run_tests', return_value=('KILLED', 'x')):
            self.assertEqual(self.run_main(*FAST)[0], 2)
        self.assertEqual(self.run_main('--only', 'no such mutant')[0], 2)

    def test_json_report_is_never_overwritten(self):
        with tempfile.TemporaryDirectory() as d:
            report = Path(d) / 'r.json'
            args = ['--only', 'C28', '--json', str(report)] + FAST
            self.assertEqual(self.run_main(*args)[0], 1)
            before = report.read_bytes()
            self.assertEqual(json.loads(before)['summary']['all']['survived'], 1)
            self.assertEqual(self.run_main(*args)[0], 2)
            self.assertEqual(report.read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
