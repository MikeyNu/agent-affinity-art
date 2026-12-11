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
    def test_clip_matches_base(self):
        p=json.loads((ROOT/"assets/geometry-lab-plan.json").read_text(encoding="utf-8"))
        r=ET.fromstring(c.compile_stage(p,"geometry"))
        ns={"s":"http://www.w3.org/2000/svg"}
        base=r.find(".//s:rect[@id='lab-base-silhouette']",ns)
        grp=next(g for g in r.findall(".//s:g",ns) if base in list(g))
        clip_id=grp.get("clip-path")[5:-1]
        crop=r.find(".//s:clipPath[@id='"+clip_id+"']/s:rect",ns)
        for key in ("x","y","width","height","rx"):self.assertEqual(base.get(key),crop.get(key))
        self.assertNotIn("fill",crop.attrib)
    def test_clip_to_requires_direct_child(self):
        p=json.loads((ROOT/"assets/geometry-lab-plan.json").read_text(encoding="utf-8"))
        group=next(x for x in p["stages"]["geometry"] if x["name"]=="Clipped planes")
        group["clip_to"]="lab-teal"
        with self.assertRaisesRegex(ValueError,"direct child"):c.compile_stage(p,"geometry")
    def test_typed_paint_reference(self):
        self.plan["stages"]["silhouette"][0]["id"]="not-a-gradient"
        self.plan["stages"]["silhouette"][0]["fill"]="url(#not-a-gradient)"
        with self.assertRaisesRegex(ValueError,"gradient"):c.compile_stage(self.plan,"silhouette")
    def test_typed_clip_reference(self):
        p=json.loads((ROOT/"assets/geometry-lab-plan.json").read_text(encoding="utf-8"))
        p["stages"]["geometry"][0]["clip"]="lab-teal"
        with self.assertRaisesRegex(ValueError,"clipPath"):c.compile_stage(p,"geometry")
    def test_prefix(self):
        p=json.loads((ROOT/"assets/geometry-lab-plan.json").read_text(encoding="utf-8"))
        a=ET.fromstring(c.compile_stage(p,"geometry","asset-a"))
        b=ET.fromstring(c.compile_stage(p,"geometry","asset-b"))
        ia={x.get("id") for x in a.iter() if x.get("id")}
        ib={x.get("id") for x in b.iter() if x.get("id")}
        self.assertFalse(ia & ib)
        for node in a.iter():
            for v in node.attrib.values():
                if v.startswith("url(#"):self.assertIn(v[5:-1],ia)
    def test_clip_evenodd_transform(self):
        p={"width":100,"height":100,"stages":{"x":[{"type":"group","name":"g","clip_to":"base","children":[{"name":"mass","id":"base","fill":"black","fill_rule":"evenodd","transform":[1,0,0,1,10,15],"paths":[[["M",0,0],["L",40,0],["L",40,40],["Z"]],[["M",5,5],["L",12,5],["L",12,12],["Z"]]]}]}]}}
        r=ET.fromstring(c.compile_stage(p,"x"))
        ns={"s":"http://www.w3.org/2000/svg"}
        crop=r.find(".//s:clipPath/s:path",ns)
        self.assertEqual(crop.get("clip-rule"),"evenodd");self.assertEqual(crop.get("transform"),"matrix(1 0 0 1 10 15)")
    def test_text_escape(self):
        self.plan["stages"]["text"]=[{"name":"label","type":"text","x":1,"y":10,"font_size":10,"value":"<a>&","fill":"black"}]
        self.assertIn("&lt;a&gt;&amp;",c.compile_stage(self.plan,"text"))
if __name__=="__main__":unittest.main()
