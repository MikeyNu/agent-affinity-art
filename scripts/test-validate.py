#!/usr/bin/env python3
"""Run from anywhere: python scripts/test-validate.py."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec=importlib.util.spec_from_file_location("validator",Path(__file__).with_name("validate-svg.py"))
validator=importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)
BASE='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">{}</svg>'
class Tests(unittest.TestCase):
    def check(self, text, fail=False, **kw):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/"x.svg"; p.write_text(text,encoding="utf-8")
            errors,_=validator.lint(p,**kw)
            self.assertEqual(bool(errors),fail,errors)
    def test_good(self): self.check(BASE.format('<path d="M2 2L22 22" stroke="black"/>'),profile="icon",expected=[0,0,24,24])
    def test_duplicate(self): self.check(BASE.format('<rect id="a"/><circle id="a"/>'),True)
    def test_dangling(self): self.check(BASE.format('<rect fill="url(#bad)"/>'),True)
    def test_image(self): self.check(BASE.format('<image href="data:image/png;base64,AA"/><rect/>'),True)
    def test_external(self): self.check(BASE.format('<use href="https://example.org/a.svg#x"/>'),True)
    def test_script(self): self.check(BASE.format('<rect onclick="x()"/><script/>'),True)
    def test_dimensions(self): self.check(BASE.format('<rect/>'),True,expected=[0,0,16,16])
    def test_malformed(self): self.check("<svg>",True)
    def test_dtd(self): self.check('<!DOCTYPE svg>'+BASE.format('<rect/>'),True)
    def test_resolved(self): self.check(BASE.format('<defs><linearGradient id="a"/></defs><rect fill="url(#a)"/>'))
    def test_icon_text(self): self.check(BASE.format('<text>Hi</text>'),True,profile="icon")
    def test_empty_path(self): self.check(BASE.format('<path/>'),True)
    def test_bad_path_arity(self): self.check(BASE.format('<path d="M1 2C3 4 5 6"/>'),True)
    def test_compact_arc(self): self.check(BASE.format('<path d="M2 2A4 4 0 0110 10"/>'))
    def test_bad_arc_flags(self): self.check(BASE.format('<path d="M2 2A4 4 0 2 0 10 10"/>'),True)
    def test_relative_repeat(self): self.check(BASE.format('<path d="m1 2 3 4l1-2.5z"/>'))
    def test_trailing_comma(self): self.check(BASE.format('<path d="M1 2,"/>'),True)
    def test_no_moveto(self): self.check(BASE.format('<path d="L1 2"/>'),True)
    def test_demo(self):
        errors,_=validator.lint(Path(__file__).resolve().parents[1]/"assets/kingfisher-stages.svg")
        self.assertEqual(errors,[])
if __name__=="__main__": unittest.main()
