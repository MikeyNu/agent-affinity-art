#!/usr/bin/env python3
"""Test review sizing and validation without requiring a graphics backend."""
import importlib.util
import tempfile
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location("sheet",Path(__file__).with_name("review-sheet.py"));sheet=importlib.util.module_from_spec(spec);spec.loader.exec_module(sheet)
class Tests(unittest.TestCase):
    def test_square(self):self.assertEqual(sheet.fitted_size(1,24),(24,24))
    def test_landscape(self):self.assertEqual(sheet.fitted_size(2,24),(24,12))
    def test_portrait(self):self.assertEqual(sheet.fitted_size(.5,24),(12,24))
    def test_extreme_ratio(self):self.assertEqual(sheet.fitted_size(1000,16),(16,1))
    def test_bad_ratio(self):
        with self.assertRaises(ValueError):sheet.fitted_size(float("nan"),24)
    def test_duplicate_sizes(self):
        with self.assertRaises(ValueError):sheet.create_sheet("a.svg","b.png",(24,24))
    def test_existing_output(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"proof.png";p.write_bytes(b"fixture")
            with self.assertRaisesRegex(ValueError,"no overwrite"):sheet.create_sheet("a.svg",p)
    def test_invalid_svg(self):
        with tempfile.TemporaryDirectory() as d:
            s=Path(d)/"bad.svg";s.write_text("<svg>",encoding="utf-8")
            with self.assertRaisesRegex(ValueError,"preflight"):sheet.create_sheet(s,Path(d)/"out.png")
if __name__=="__main__":unittest.main()
