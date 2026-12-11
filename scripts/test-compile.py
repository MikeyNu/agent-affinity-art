#!/usr/bin/env python3
import copy,importlib.util,json,unittest,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("compiler",ROOT/"scripts/compile-stage.py");c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
class Tests(unittest.TestCase):
    def setUp(self):self.plan=json.loads((ROOT/"assets/leaf-stage-plan.json").read_text(encoding="utf-8"))
    def test_all_leaf_stages(self):
        for stage,objects in self.plan["stages"].items():
            svg=c.compile_stage(self.plan,stage);r=ET.fromstring(svg);self.assertEqual(r.get("viewBox"),"0 0 256 256");self.assertEqual(len(r.findall(".//{http://www.w3.org/2000/svg}path")),len(objects))
    def test_lab(self):
        p=json.loads((ROOT/"assets/geometry-lab-plan.json").read_text(encoding="utf-8"))
        s=c.compile_stage(p,"geometry");r=ET.fromstring(s)
        self.assertEqual(r.get("viewBox"),"0 0 960 480");self.assertIn("clip-path",s);self.assertIn("linearGradient",s);self.assertIn("evenodd",s)
    def test_invalid_stage(self):
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"bad")
    def test_open_fill(self):
        self.plan["stages"]["silhouette"][0]["paths"][0].pop()
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"silhouette")
    def test_bad_command(self):
        self.plan["stages"]["gesture"][0]["paths"][0][0]=["M",2]
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"gesture")
    def test_bad_arc(self):
        self.plan["stages"]["gesture"][0]["paths"][0].append(["A",2,2,0,3,1,4,4])
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"gesture")
    def test_external_paint(self):
        self.plan["stages"]["silhouette"][0]["fill"]="url(https://example.org)"
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"silhouette")
    def test_duplicate(self):
        self.plan["stages"]["gesture"].append(copy.deepcopy(self.plan["stages"]["gesture"][0]))
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"gesture")
    def test_nonfinite(self):
        self.plan["width"]=float("nan")
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"gesture")
    def test_unknown_field(self):
        self.plan["stages"]["gesture"][0]["onclick"]="alert(1)"
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"gesture")
    def test_unresolved(self):
        self.plan["stages"]["silhouette"][0]["fill"]="url(#missing)"
        with self.assertRaises(ValueError):c.compile_stage(self.plan,"silhouette")
    def test_text_escape(self):
        self.plan["stages"]["text"]=[{"name":"label","type":"text","x":1,"y":10,"font_size":10,"value":"<a>&","fill":"black"}]
        self.assertIn("&lt;a&gt;&amp;",c.compile_stage(self.plan,"text"))
if __name__=="__main__":unittest.main()
