#!/usr/bin/env python3
import importlib.util,unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location("route",Path(__file__).with_name("load-route.py"));r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
class Tests(unittest.TestCase):
    def test_bird(self):
        s=r.render(["B","D","J"]);self.assertIn("references/tracing.md",s);self.assertIn("references/svg-math.md",s);self.assertIn("## B.",s);self.assertIn("## J.",s);self.assertNotIn("## A. Interface icons",s);self.assertTrue(s.endswith("END REFERENCE PACKET"))
    def test_dashboard(self):
        s=r.render(["C","D","K"]);self.assertIn("## K. Educational",s);self.assertNotIn("--- references/tracing.md ---",s)
    def test_deduplicate(self):
        routes,docs=r.plan(["B","B","J"]);self.assertEqual(routes,("B","J"));self.assertEqual(len(docs),len(set(docs)))
    def test_trial(self):
        s=r.render(["C"],trial=True,list_only=True);self.assertIn("references/scenario-testing.md",s);self.assertNotIn("--- references/qa.md ---",s)
    def test_invalid(self):
        with self.assertRaises(ValueError):r.plan(["Z"])
if __name__=="__main__":unittest.main()
