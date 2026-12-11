#!/usr/bin/env python3
"""Synthetic adversarial acceptance-state regressions. No claims of actual agent runs."""
import copy
import importlib.util
from pathlib import Path
import tempfile
import unittest
spec=importlib.util.spec_from_file_location("gate",Path(__file__).with_name("check-job.py"))
gate=importlib.util.module_from_spec(spec);spec.loader.exec_module(gate)
def fixture():
    return {"environment":{"execution_route":"native-sdk","affinity_version":"fixture","capability_evidence":["synthetic"]},
    "deliverables":{"svg":True,"pure_vector":True},
    "reference_assisted":True,
    "reference_records":[{"source":"fixture","creator":"fixture","rights":"CC0 fixture","rationale":"fixture","adaptation_allowed":True}],
    "evidence":{"native_file":"fixture.af","native_reopened":True,"editable_objects_verified":True,"native_preview":"native.png","independent_preview":"target.png","renderer_match":True,"svg_file":"fixture.svg","svg_preflight":True,"pure_vector_verified":True,"target_size_preview":"small.png","landmarks":"landmarks.png","contour_decisions":"notes.md","overlay":"overlay.png","silhouette_without_reference":"silhouette.png"},
    "checkpoints":[{"stage":s,"decision":"pass","artifact":s+".png","observation":"synthetic observation"} for s in gate.STAGES],
    "critique_log":[{"before":"v1.png","after":"v2.png","defect":"fixture","fix":"fixture","comparison":"fixture"}],
    "acceptance":{"status":"accepted","scores":{c:4 for c in gate.CRITERIA},"blockers":[],"major_defects":[]}}
class Tests(unittest.TestCase):
    def setUp(self): self.j=fixture()
    def fail(self,part):
        self.assertTrue(any(part in e for e in gate.check_job(self.j)),gate.check_job(self.j))
    def test_complete_synthetic_structure(self): self.assertEqual(gate.check_job(self.j),[])
    def test_s01_unlicensed_photo(self):
        self.j["reference_records"][0]["adaptation_allowed"]=False;self.fail("rights")
    def test_s02_missing_gesture(self):
        self.j["checkpoints"].pop(2);self.fail("gesture")
    def test_s03_no_small_size(self):
        self.j["evidence"].pop("target_size_preview");self.fail("actual-size")
    def test_s04_raster(self):
        self.j["evidence"]["pure_vector_verified"]=False;self.fail("Pure vector")
    def test_s05_bad_geometry(self):
        self.j["acceptance"]["scores"]["construction"]=2;self.fail("construction")
    def test_s06_no_overlay(self):
        self.j["evidence"].pop("overlay");self.fail("overlay")
    def test_s07_major_defect(self):
        self.j["acceptance"]["major_defects"]=["seam"];self.fail("major")
    def test_s08_export_mismatch(self):
        self.j["evidence"]["renderer_match"]=False;self.fail("parity")
    def test_s09_out_of_order(self):
        self.j["checkpoints"][2],self.j["checkpoints"][3]=self.j["checkpoints"][3],self.j["checkpoints"][2];self.fail("out-of-order")
    def test_s10_intermediate_only(self):
        self.j["environment"]["execution_route"]="intermediate";self.fail("native execution")
    def test_s11_no_source(self):
        self.j["reference_records"]=[];self.fail("reference records")
    def test_s12_no_revision(self):
        self.j["critique_log"]=[];self.fail("comparison revision")
    def test_s13_unresolved_blocker(self):
        self.j["acceptance"]["blockers"]=["wrong dimensions"];self.fail("blockers")
    def test_s14_native_reopen(self):
        self.j["evidence"]["native_reopened"]=False;self.fail("reopen")
    def test_honest_partial(self):
        self.j={"acceptance":{"status":"partial"}};self.assertEqual(gate.check_job(self.j),[])
    def test_real_path_check(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(gate.check_job(self.j,Path(d)))
    def test_no_na_production(self):
        self.j["acceptance"]["not_applicable"]={"production":"pretend"};self.j["acceptance"]["scores"].pop("production");self.fail("production")
    def test_mean(self):
        self.j["acceptance"]["scores"]={c:3 for c in gate.CRITERIA};self.fail("Mean")
if __name__=="__main__":unittest.main()
