#!/usr/bin/env python3
import importlib.util,json,tempfile,unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location("workbench",Path(__file__).with_name("workbench.py"));w=importlib.util.module_from_spec(spec);spec.loader.exec_module(w)
SVG=b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M3 3L21 21" fill="none" stroke="black"/></svg>'
class Tests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        (self.root/"a.svg").write_bytes(SVG)
    def tearDown(self):self.temp.cleanup()
    def test_init(self):
        path=w.init_job(self.root/"job",["A","A"],"icon family")
        j=json.loads(path.read_text());self.assertEqual(j["routes"],["A"]);self.assertEqual(j["outputs"],[]);self.assertEqual(j["acceptance"]["status"],"not-reviewed")
    def test_no_overwrite(self):
        w.init_job(self.root/"job",["A"],"a")
        with self.assertRaisesRegex(ValueError,"already exists"):w.init_job(self.root/"job",["A"],"b")
    def test_invalid_route(self):
        with self.assertRaises(ValueError):w.init_job(self.root/"job",["Z"],"a")
    def test_inputs(self):
        a=w.inputs(self.root,["a.svg"],[],"icon",[0,0,24,24]);self.assertEqual(a[0]["viewbox"],[0,0,24,24]);self.assertFalse(a[0]["peer"])
    def test_bad_viewbox(self):
        with self.assertRaises(ValueError):w.inputs(self.root,["a.svg"],[],"icon",[0,0,16,16])
    def test_duplicate(self):
        with self.assertRaises(ValueError):w.inputs(self.root,["a.svg"],["a.svg"],"icon",None)
    def test_absolute(self):
        with self.assertRaises(ValueError):w.job_file(self.root,str(self.root/"a.svg"))
    def test_bad_label(self):
        with self.assertRaises(ValueError):w.proof(self.root,["a.svg"],label="../bad")
    def test_sizes(self):
        self.assertEqual(w.fit([0,0,640,480],240),(240,180))
    def test_theme_variant(self):
        data=SVG.replace(b"black",b"currentColor");variant=w.theme_variant(data,"dark",True)
        self.assertIn(b"color:#edf3f6 !important",variant);self.assertNotIn(b"#edf3f6",data)
        self.assertEqual(w.theme_variant(data,"white",True),data)
        self.assertEqual(w.theme_variant(SVG,"dark",True),SVG)
        self.assertEqual(w.theme_variant(data,"dark",False),data)
    def test_bad_sizes(self):
        with self.assertRaises(ValueError):w.proof(self.root,["a.svg"],sizes=[16,16])
if __name__=="__main__":unittest.main()
