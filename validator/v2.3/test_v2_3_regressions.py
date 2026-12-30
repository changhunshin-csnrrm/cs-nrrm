"""Regression tests added for v2.3.0. All inputs are synthetic and live in temporary folders.
Test names carry the finding IDs of the 2026-12-30 reproduction report (P01..P15) and of the
2026-12-30 ChatGPT cross-review (R23-01, R23-02). E1..E4 are the exit-code findings of the
2026-12-30 final review of RC2.
Run: python -m unittest -v test_v2_3_regressions
"""
import builtins
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from unittest import mock

import validate_csnrrm_v2_3 as V
from test_validate_csnrrm_v2_3 import make_csv, row

HERE = Path(__file__).resolve().parent


class Folder(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)
        self.out = self.d / 'result.json'

    def raw(self, data):
        path = self.d / 'raw.csv'
        path.write_bytes(data if isinstance(data, bytes) else data.encode('utf-8'))
        return path

    def cli(self, *args, **kwargs):
        return subprocess.run([sys.executable, V.__file__] + [str(a) for a in args],
                              capture_output=True, text=True, **kwargs)

    def link(self, function, source, target):
        try:
            function(source, target)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(f'links unavailable here: {exc}')


class StrictParsing(Folder):
    def assert_parse_error(self, data, text, **kwargs):
        result = V.validate(self.raw(data), **kwargs)
        self.assertIn('csv_parse_error', result['issue_counts'])
        self.assertEqual(result['record_count'], 0)
        detail = next(i['detail'] for i in result['issues'] if i['type'] == 'csv_parse_error')
        self.assertIn(text, detail)
        return detail

    def test_p01_unterminated_quote_is_rejected(self):
        good = make_csv(self.d, [row(1), row(2)]).read_text(encoding='utf-8')
        cut = good.rindex('public sample')
        self.assert_parse_error(good[:cut] + '"' + good[cut:], 'unexpected end of data')

    def test_p01_hidden_lines_do_not_pass_the_expected_count(self):
        good = make_csv(self.d, [row(1), row(2)]).read_text(encoding='utf-8')
        cut = good.rindex('public sample')
        extra = ''.join(f'CSNRRM-OBS-{n:04d},x,x,{n},x,x,x,x,x,x\n' for n in range(3, 103))
        detail = self.assert_parse_error(good[:cut] + '"' + good[cut:] + extra,
                                         'unexpected end of data', expected_count=2)
        self.assertIn('physical line 2)', detail)  # header is line 1, record 1 is line 2

    def test_p01_text_after_closing_quote_is_rejected(self):
        good = make_csv(self.d, [row(1)]).read_text(encoding='utf-8')
        self.assert_parse_error(good.replace('public sample', '"public" sample'), 'expected after')

    def test_malformed_header_is_rejected(self):
        self.assert_parse_error('"observation_id', 'physical line 0)')

    def test_error_in_first_record_points_after_the_header(self):
        self.assert_parse_error(','.join(V.FIELDS) + '\n"open', 'physical line 1)')

    def test_p01_cli_reports_malformed_csv_as_validation_failure(self):
        proc = self.cli(self.raw(','.join(V.FIELDS) + '\n"open'), '--output', self.out)
        self.assertEqual(proc.returncode, 1, proc.stderr)
        self.assertIn('csv_parse_error', json.loads(self.out.read_text(encoding='utf-8'))['issue_counts'])

    def test_nul_is_rejected_on_every_python_version(self):
        good = make_csv(self.d, [row(1)]).read_text(encoding='utf-8')
        self.assert_parse_error(good.replace('public sample', 'public\0sample'), 'NUL')

    def test_valid_quoting_is_preserved(self):
        for note in ('a,b', 'say "hi"', "it's"):
            with self.subTest(note=note):
                result = V.validate(make_csv(self.d, [dict(row(1), observation_scope_note=note)]))
                self.assertEqual((result['issues'], result['warnings']), ([], []))

    def test_legal_line_break_in_field_is_a_warning_not_an_issue(self):
        for brk in ('\n', '\r'):
            with self.subTest(brk=repr(brk)):
                path = make_csv(self.d, [row(1), dict(row(2), observation_scope_note=f'one{brk}two')])
                result = V.validate(path)
                self.assertEqual(result['issues'], [])
                self.assertEqual(result['warnings'],
                                 [{'type': 'embedded_line_break', 'id': 'CSNRRM-OBS-0002'}])
        proc = self.cli(path, '--output', self.out)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("embedded_line_break in record 'CSNRRM-OBS-0002'", proc.stderr)


class OutputSafety(Folder):
    def setUp(self):
        super().setUp()
        self.csv = make_csv(self.d, [row(1)])
        self.before = self.csv.read_bytes()

    def assert_refused(self, output, message):
        proc = self.cli(self.csv, '--output', output)
        self.assertEqual(proc.returncode, 2, proc.stderr)
        self.assertIn(message, proc.stderr)
        self.assertEqual(self.csv.read_bytes(), self.before)

    def test_p02_same_path(self):
        self.assert_refused(self.csv, 'cannot overwrite input')

    def test_p02_hard_link_to_input(self):
        self.link(os.link, self.csv, self.out)
        self.assert_refused(self.out, 'cannot overwrite input')

    def test_p02_symlink_to_input(self):
        self.link(os.symlink, self.csv, self.out)
        self.assert_refused(self.out, 'cannot overwrite input')

    def test_p02_input_given_as_symlink(self):
        alias = self.d / 'alias.csv'
        self.link(os.symlink, self.csv, alias)
        proc = self.cli(alias, '--output', self.csv)
        self.assertEqual(proc.returncode, 2)
        self.assertEqual(self.csv.read_bytes(), self.before)

    def test_p03_existing_file_is_preserved(self):
        self.out.write_text('keep me', encoding='utf-8')
        self.assert_refused(self.out, 'already exists')
        self.assertEqual(self.out.read_text(encoding='utf-8'), 'keep me')

    def test_p03_existing_directory_is_refused(self):
        self.assert_refused(self.d, 'already exists')

    def test_dangling_symlink_is_not_followed(self):
        target = self.d / 'elsewhere.json'
        self.link(os.symlink, target, self.out)
        self.assert_refused(self.out, 'already exists')
        self.assertFalse(target.exists())

    def test_existing_output_is_refused_before_validation_starts(self):
        def refuse():
            with mock.patch.object(V, 'validate') as validate, contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as caught:
                    V.main([str(self.csv), '--output', str(self.out)])
            self.assertEqual(caught.exception.code, 2)
            validate.assert_not_called()
        self.out.write_text('old', encoding='utf-8')
        refuse()
        self.out.unlink()
        self.link(os.symlink, self.d / 'nowhere', self.out)
        refuse()

    def test_second_run_with_default_name_is_refused(self):
        first = self.cli(self.csv, cwd=self.d)
        saved = (self.d / 'validation_result_v2_3.json').read_bytes()
        second = self.cli(self.csv, cwd=self.d)
        self.assertEqual((first.returncode, second.returncode), (0, 2))
        self.assertEqual((self.d / 'validation_result_v2_3.json').read_bytes(), saved)

    def test_file_appearing_during_validation_is_preserved(self):
        real = V.validate

        def racing(*args):
            self.out.write_text('created meanwhile', encoding='utf-8')
            return real(*args)
        with mock.patch.object(V, 'validate', racing), contextlib.redirect_stderr(io.StringIO()) as err:
            with self.assertRaises(SystemExit) as caught:
                V.main([str(self.csv), '--output', str(self.out)])
        self.assertEqual(caught.exception.code, 2)
        self.assertIn('already exists', err.getvalue())
        self.assertEqual(self.out.read_text(encoding='utf-8'), 'created meanwhile')

    def test_write_new_file_itself_is_exclusive(self):
        self.out.write_bytes(b'old')
        with self.assertRaises(FileExistsError):
            V.write_new_file(self.out, b'new')
        self.assertEqual(self.out.read_bytes(), b'old')


class FailedWriteWithConcurrentReplacement(Folder):
    """R23-01: another program replaces the new output file just before the write fails."""

    def setUp(self):
        super().setUp()
        self.csv = make_csv(self.d, [row(1)])
        self.other = self.d / 'other-program.json'
        self.other.write_bytes(b'KEEP')
        self.moved = self.d / 'moved.json'

    def failing_open(self, error):
        test = self

        class Handle:
            def __init__(self, real):
                self.real = real

            def __enter__(self):
                return self

            def __exit__(self, *_):
                self.real.close()

            def write(self, data):
                self.real.write(data[:10])
                self.real.close()  # Windows cannot rename an open file
                os.replace(test.out, test.moved)
                os.replace(test.other, test.out)
                raise error
        return mock.patch.object(V, 'open', lambda *a: Handle(builtins.open(*a)), create=True)

    def test_r23_01_replacement_file_survives(self):
        for error in (OSError(28, 'No space left on device'), KeyboardInterrupt()):
            with self.subTest(error=repr(error)):
                for path in (self.out, self.moved):
                    path.unlink() if path.exists() else None
                self.other.write_bytes(b'KEEP')
                with self.failing_open(error), contextlib.redirect_stderr(io.StringIO()) as err:
                    with self.assertRaises(type(error)):
                        V.write_new_file(self.out, b'x' * 50)
                self.assertTrue(self.out.exists(), 'the other program\'s file was deleted')
                self.assertEqual(self.out.read_bytes(), b'KEEP')
                self.assertEqual(self.moved.read_bytes(), b'x' * 10)
                self.assertIn('incomplete file may remain', err.getvalue())

    def test_r23_01_whole_run_reports_failure_and_deletes_nothing(self):
        before = self.csv.read_bytes()
        with self.failing_open(OSError(28, 'No space left on device')), \
                contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()) as out:
            code = V.main([str(self.csv), '--output', str(self.out)])
        self.assertEqual(code, 3)
        self.assertEqual(out.getvalue(), '')
        self.assertTrue(self.out.exists(), 'the other program\'s file was deleted')
        self.assertEqual(self.out.read_bytes(), b'KEEP')
        self.assertEqual(self.csv.read_bytes(), before)

    def test_failure_to_create_the_file_does_not_mention_an_incomplete_file(self):
        denied = mock.Mock(side_effect=PermissionError(13, 'denied'))
        with mock.patch.object(V, 'open', denied, create=True), \
                contextlib.redirect_stderr(io.StringIO()) as err:
            code = V.main([str(self.csv), '--output', str(self.out)])
        self.assertEqual(code, 3)
        self.assertNotIn('incomplete', err.getvalue())


class ConsoleMessages(Folder):
    def test_r23_02_record_id_cannot_forge_or_control_console_lines(self):
        """The ID is shown escaped on one printable line; the JSON keeps it exactly."""
        for char in ('\n', '\r', '\r\n', '\t', '\x1b[2K', '\x7f', '\x85', '\u2028', '\u202e'):
            bad = f'bad-id{char}FAKE: message'
            with self.subTest(char=ascii(char)):
                path = make_csv(self.d, [dict(row(1), observation_id=bad, observation_scope_note='a\nb')])
                out = self.d / f'{ascii(char).encode().hex()}.json'
                proc = subprocess.run([sys.executable, V.__file__, str(path), '--output', str(out)],
                                      capture_output=True)
                self.assertEqual(proc.returncode, 1, proc.stderr)
                line = proc.stderr[:-len(os.linesep)]
                self.assertEqual(line, b'warning: embedded_line_break in record ' + ascii(bad).encode())
                self.assertTrue(all(32 <= byte < 127 for byte in line), line)
                result = json.loads(out.read_text(encoding='utf-8'))
                self.assertEqual(result['warnings'], [{'type': 'embedded_line_break', 'id': bad}])
                self.assertIn('id_sequence', result['issue_counts'])


class ExitCodesAndErrors(Folder):
    def setUp(self):
        super().setUp()
        self.csv = make_csv(self.d, [row(1)])

    def test_success_and_structural_issue(self):
        self.assertEqual(self.cli(self.csv, '--output', self.out).returncode, 0)
        bad = self.raw('wrong,header\n1,2\n')
        proc = self.cli(bad, '--output', self.d / 'bad.json')
        self.assertEqual(proc.returncode, 1, proc.stderr)

    def test_missing_input_is_a_usage_error(self):
        proc = self.cli(self.d / 'absent.csv', '--output', self.out)
        self.assertEqual(proc.returncode, 2)
        self.assertFalse(self.out.exists())

    def test_p04_missing_output_directory(self):
        proc = self.cli(self.csv, '--output', self.d / 'no-such-folder' / 'r.json')
        self.assertEqual(proc.returncode, 3)
        self.assertIn('output directory does not exist', proc.stderr)
        self.assertNotIn('Traceback', proc.stderr)

    def test_p04_read_failure(self):
        with mock.patch.object(V, 'validate', side_effect=PermissionError(13, 'denied')), \
                contextlib.redirect_stderr(io.StringIO()) as err:
            code = V.main([str(self.csv), '--output', str(self.out)])
        self.assertEqual(code, 3)
        self.assertIn('denied', err.getvalue())
        self.assertFalse(self.out.exists())

    @unittest.skipIf(os.name == 'nt' or (hasattr(os, 'geteuid') and os.geteuid() == 0),
                     'needs POSIX permissions and a non-root user')
    def test_p04_real_permission_errors(self):
        locked = self.d / 'locked'
        locked.mkdir()
        locked.chmod(0o500)
        self.assertEqual(self.cli(self.csv, '--output', locked / 'r.json').returncode, 3)
        self.csv.chmod(0)
        proc = self.cli(self.csv, '--output', self.out)
        self.assertEqual(proc.returncode, 3, proc.stderr)
        self.assertNotIn('Traceback', proc.stderr)

    @unittest.skipIf(os.name == 'nt', 'uses a POSIX file-size limit')
    def test_r23_01_failed_write_keeps_the_incomplete_file_and_says_so(self):
        """Changed in RC2: RC1 deleted the incomplete file by path, which was unsafe."""
        import resource

        def limit():
            resource.setrlimit(resource.RLIMIT_FSIZE, (100, 100))
        proc = self.cli(self.csv, '--output', self.out, preexec_fn=limit)
        self.assertEqual(proc.returncode, 3, proc.stderr)
        self.assertIn('incomplete file may remain', proc.stderr)
        self.assertNotIn('Saved:', proc.stdout)
        kept = self.out.read_bytes()
        self.assertEqual(len(kept), 100)
        with self.assertRaises(ValueError):  # cannot be mistaken for a result
            json.loads(kept)
        again = self.cli(self.csv, '--output', self.out)
        self.assertEqual(again.returncode, 2)
        self.assertEqual(self.out.read_bytes(), kept)

    def test_unexpected_error_is_not_reported_as_a_validation_result(self):
        with mock.patch.object(V, 'validate', side_effect=RuntimeError('boom')), \
                contextlib.redirect_stderr(io.StringIO()) as err:
            code = V.main([str(self.csv), '--output', str(self.out)])
        self.assertEqual(code, 4)
        self.assertIn('boom', err.getvalue())
        self.assertIn('no validation conclusion', err.getvalue())

    def test_p14_console_encoding_cannot_fail_the_run(self):
        out = self.d / '\uacb0\uacfc.json'
        try:
            out.touch()
            out.unlink()
        except (OSError, UnicodeError) as exc:
            self.skipTest(f'file name unsupported here: {exc}')
        proc = self.cli(self.csv, '--output', out, env=dict(os.environ, PYTHONIOENCODING='cp1252'))
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertTrue(out.is_file())
        self.assertIn('\\uacb0\\uacfc.json', proc.stdout)
        self.assertEqual(proc.stderr, '')

    def test_console_failure_after_saving_keeps_the_validation_exit_code(self):
        class Broken(io.StringIO):
            def write(self, text):
                raise BrokenPipeError('closed')
        with mock.patch.object(sys, 'stdout', Broken()), contextlib.redirect_stderr(io.StringIO()) as err:
            code = V.main([str(self.csv), '--output', str(self.out)])
            sys.stdout.close()
        self.assertEqual(code, 0)
        self.assertIn('console output failed', err.getvalue())
        self.assertTrue(self.out.is_file())

    @unittest.skipUnless(sys.platform.startswith('linux'), 'needs byte file names')
    def test_undecodable_input_name_still_gives_valid_json(self):
        odd = os.fsencode(self.d) + b'/na\xffme.csv'
        with open(odd, 'wb') as handle:
            handle.write(self.csv.read_bytes())
        proc = self.cli(os.fsdecode(odd), '--output', self.out)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(json.loads(self.out.read_text(encoding='utf-8'))['source_file'], 'na\udcffme.csv')


class Unwritable(io.StringIO):
    """A console stream on which every write fails, as on a full device."""

    def write(self, text):
        raise OSError(28, 'No space left on device')


class ConsoleCannotChangeExitCode(Folder):
    """E1..E4: the exit code describes the validation or file error, never the console."""

    def setUp(self):
        super().setUp()
        self.good = make_csv(self.d, [row(1)]).rename(self.d / 'good.csv')
        self.warn = make_csv(self.d, [dict(row(1), observation_scope_note='a\nb')]).rename(self.d / 'warn.csv')
        self.bad = make_csv(self.d, [dict(row(1), confidence_level='bad')]).rename(self.d / 'bad.csv')
        self.runs = 0

    def main(self, source, stdout, stderr, output=None):
        """Run in this process with the given streams; return the exit code and output path."""
        self.runs += 1
        out = output or self.d / f'run{self.runs}.json'
        with mock.patch.object(sys, 'stdout', stdout), mock.patch.object(sys, 'stderr', stderr):
            code = V.main([str(source), '--output', str(out)])
            for used, given in ((sys.stdout, stdout), (sys.stderr, stderr)):
                if used is not given:
                    used.close()  # the replacement null device
        return code, out

    def assert_saved(self, source, expected, stdout, stderr):
        code, out = self.main(source, stdout, stderr)
        self.assertEqual(code, expected)
        issues = json.loads(out.read_text(encoding='utf-8'))['issues']
        self.assertEqual(bool(issues), expected == 1)

    def test_e1_closed_stdout(self):
        for source, expected in ((self.good, 0), (self.bad, 1)):
            with self.subTest(source=source.name):
                err = io.StringIO()
                self.assert_saved(source, expected, None, err)
                self.assertEqual(err.getvalue(), '')

    def test_e2_warning_on_unwritable_stderr(self):
        out = io.StringIO()
        self.assert_saved(self.warn, 0, out, Unwritable())
        self.assertIn('Saved:', out.getvalue())

    def test_e3_no_writable_console_at_all(self):
        for source, expected in ((self.good, 0), (self.warn, 0), (self.bad, 1)):
            for stdout, stderr in ((Unwritable(), Unwritable()), (None, None), (Unwritable(), None)):
                with self.subTest(source=source.name, stdout=stdout, stderr=stderr):
                    self.assert_saved(source, expected, stdout, stderr)

    def test_e4_file_and_internal_errors_on_unwritable_stderr(self):
        for stderr in (Unwritable(), None):
            with self.subTest(stderr=stderr):
                out = io.StringIO()
                code, _ = self.main(self.good, out, stderr, self.d / 'no-such-folder' / 'r.json')
                self.assertEqual(code, 3)
                with mock.patch.object(V, 'validate', side_effect=PermissionError(13, 'denied')):
                    self.assertEqual(self.main(self.good, out, stderr)[0], 3)
                with mock.patch.object(V, 'validate', side_effect=RuntimeError('boom')):
                    self.assertEqual(self.main(self.good, out, stderr)[0], 4)
                self.assertEqual(out.getvalue(), '')  # messages for stderr do not leak into stdout

    def test_e4_failed_write_on_unwritable_stderr_keeps_the_original_error(self):
        with mock.patch.object(sys, 'stderr', Unwritable()):
            with self.assertRaises(TypeError):  # not replaced by the console's OSError
                V.write_new_file(self.out, 'text instead of bytes')
            sys.stderr.close()

    @unittest.skipUnless(os.path.exists('/dev/full'), 'needs /dev/full and a POSIX shell')
    def test_e1_to_e4_with_real_streams(self):
        """Whole processes, so failures at interpreter shutdown are covered too.

        Python's buffered and unbuffered modes fail at different moments, so both are run.
        """
        plain = {k: v for k, v in os.environ.items() if k != 'PYTHONUNBUFFERED'}
        missing = self.d / 'no-such-folder' / 'r.json'
        cases = [('E1', self.good, None, '>&-', 0), ('E1 issues', self.bad, None, '>&-', 1),
                 ('E2', self.warn, None, '>/dev/null 2>/dev/full', 0),
                 ('E3', self.good, None, '>/dev/full 2>/dev/full', 0),
                 ('E3 issues', self.bad, None, '>/dev/full 2>/dev/full', 1),
                 ('E3 closed', self.warn, None, '>&- 2>&-', 0),
                 ('E4', self.good, missing, '>/dev/null 2>/dev/full', 3),
                 ('E4 closed', self.good, missing, '>/dev/full 2>&-', 3)]
        for mode, env in (('buffered', plain), ('unbuffered', dict(plain, PYTHONUNBUFFERED='1'))):
            for number, (name, source, output, streams, expected) in enumerate(cases):
                with self.subTest(case=name, mode=mode):
                    out = output or self.d / f'{mode}{number}.json'
                    proc = subprocess.run(['sh', '-c', f'"$@" {streams}', 'sh', sys.executable, V.__file__,
                                           str(source), '--output', str(out)], env=env)
                    self.assertEqual(proc.returncode, expected)
                    if output is None:
                        issues = json.loads(out.read_text(encoding='utf-8'))['issues']
                        self.assertEqual(bool(issues), expected == 1)


class CutoffArgument(Folder):
    def test_p05_empty_or_blank_max_date_is_rejected(self):
        path = make_csv(self.d, [row(1)])
        for value in ('', ' '):
            with self.subTest(value=value):
                for args in (['--max-date', value], [f'--max-date={value}']):
                    proc = self.cli(path, '--output', self.out, *args)
                    self.assertEqual(proc.returncode, 2, proc.stderr)
                    self.assertIn('--max-date must be', proc.stderr)
                    self.assertFalse(self.out.exists())

    def test_p11_cli_forwards_cutoff_to_validation(self):
        path = make_csv(self.d, [row(1, '2025-07-01')])
        proc = self.cli(path, '--output', self.out, '--max-date', '2025-06-01')
        self.assertEqual(proc.returncode, 1, proc.stderr)
        result = json.loads(self.out.read_text(encoding='utf-8'))
        self.assertEqual(result['issue_counts'], {'date_after_max_date': 1})
        self.assertEqual(result['validation_parameters']['max_date'], '2025-06-01')

    def test_p15_no_cutoff_means_no_future_date_check(self):
        """Documented scope limit, not a guarantee of plausible dates."""
        self.assertEqual(V.validate(make_csv(self.d, [row(1, '3025-01-01')]))['issues'], [])


class IntervalContract(unittest.TestCase):
    def test_exact_bounds(self):
        self.assertEqual(V.interval('2025', 'unknown'),
                         (datetime(2025, 1, 1), datetime(2025, 12, 31, 23, 59, 59, 999999)))
        self.assertEqual(V.interval('2025-01-02', 'unknown'),
                         (datetime(2025, 1, 2), datetime(2025, 1, 2, 23, 59, 59, 999999)))
        self.assertEqual(V.interval('2025-01-02', '03:04:05'), (datetime(2025, 1, 2, 3, 4, 5),) * 2)

    def test_non_ascii_date_gets_the_format_message(self):
        with self.assertRaisesRegex(ValueError, 'date must be ASCII'):
            V.interval('\u0662\u0660\u0662\u0665-\u0660\u0661-\u0660\u0661', 'unknown')


class TestEntryPoints(unittest.TestCase):
    def test_p09_main_block_is_last_in_every_test_file(self):
        for path in sorted(HERE.glob('test_*.py')):
            with self.subTest(path=path.name):
                lines = [x for x in path.read_text(encoding='utf-8').splitlines() if x.strip()]
                self.assertTrue(lines[-2].startswith("if __name__ == '__main__':"), lines[-2])
                self.assertEqual(lines[-1].strip(), 'unittest.main()')


if __name__ == '__main__':
    unittest.main()
