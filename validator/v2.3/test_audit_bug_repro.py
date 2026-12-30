"""Regression test for years 0001..0999, carried over from v2.2 audit_bug_repro.py.
The platform-dependent defect it once exposed is fixed; it is expected to PASS on all platforms.
Run: python -m unittest -v test_audit_bug_repro
"""
import unittest, validate_csnrrm_v2_3 as V
class YearBelow1000(unittest.TestCase):
    def test_documented_range_includes_0001_to_0999(self):
        for d in ('0001-01-01','0999-12-31'):
            with self.subTest(d=d): V.interval(d,'unknown')   # should not raise: documented range is 0001..9998


if __name__ == '__main__':
    unittest.main()
