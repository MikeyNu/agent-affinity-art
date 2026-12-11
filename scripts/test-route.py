#!/usr/bin/env python3
import importlib.util
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location("route",Path(__file__).with_name("load-route.py"))
route=importlib.util.module_from_spec(spec);spec.loader.exec_module(route)
class Tests(unittest.TestCase):
    def test_bird(self):
        s=route.render(["B","D","J"])
        self.assertIn("references/tracing.md",s)
        self.assertIn("references/visual-standard.md",s)
        self.assertIn("absolute quality gate",s)
        self.assertIn("## B.",s);self.assertIn("## D.",s);self.assertIn("## J.",s)
        self.assertNotIn("## A. Interface icons",s)
        self.assertTrue(s.endswith("END REFERENCE PACKET"))
    def test_deduplicate(self):
        r,d=route.plan(["B","B","J"])
        self.assertEqual(r,("B","J"));self.assertEqual(len(d),len(set(d)))
    def test_repair(self):
        s=route.render(["I"])
        self.assertIn("## I.",s);self.assertNotIn("--- references/tracing.md ---",s)
    def test_optional(self):
        s=route.render(["C"],native=True,trial=True,list_only=True)
        self.assertIn("references/native-construction.md",s)
        self.assertIn("references/scenario-testing.md",s)
        self.assertNotIn("--- references/qa.md ---",s)
    def test_invalid(self):
        with self.assertRaises(ValueError):route.plan(["Z"])
if __name__=="__main__":unittest.main()
