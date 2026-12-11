#!/usr/bin/env python3
import copy,importlib.util,json,unittest
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("compiler",ROOT/"scripts/compile-stage.py")
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
class Tests(unittest.TestCase):
    def setUp(self):self.plan=json.loads((ROOT/"assets/leaf-stage-plan.json").read_text(encoding="utf-8"))
    def test_all_stages(self):
        for name,objects in self.plan["stages"].items():
            js,svg=c.compile_stage(self.plan,name)
            root=ET.fromstring(svg)
            self.assertEqual(root.get("viewBox"),"0 0 256 256")
            self.assertEqual(len(root.findall(".//{http://www.w3.org/2000/svg}path")),len(objects))
            self.assertIn("CurveBuilder.create()",js)
    def test_missing_stage(self):
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"bad")
    def test_open_fill(self):
        self.plan["stages"]["silhouette"][0]["paths"][0].pop()
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"silhouette")
    def test_bad_command(self):
        self.plan["stages"]["gesture"][0]["paths"][0][0]=["M",2]
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"gesture")
    def test_bad_palette(self):
        self.plan["stages"]["silhouette"][0]["fill"]="url(https://example.org)"
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"silhouette")
    def test_duplicate_name(self):
        self.plan["stages"]["gesture"].append(copy.deepcopy(self.plan["stages"]["gesture"][0]))
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"gesture")
    def test_nonfinite(self):
        self.plan["width"]=float("nan")
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"gesture")
if __name__=="__main__":unittest.main()
