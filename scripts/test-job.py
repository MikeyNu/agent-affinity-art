#!/usr/bin/env python3
"""Synthetic adversarial acceptance-state regressions. No claims of actual agent runs."""
import copy
import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest
spec=importlib.util.spec_from_file_location("gate",Path(__file__).with_name("check-job.py"))
gate=importlib.util.module_from_spec(spec);spec.loader.exec_module(gate)
def fixture():
    j={"environment":{"execution_route":"native-sdk","affinity_version":"fixture","capability_evidence":["synthetic"]},
    "deliverables":{"svg":True,"pure_vector":True},
    "reference_assisted":True,
    "reference_records":[{"source":"fixture","creator":"fixture","rights":"CC0 fixture","rationale":"fixture","adaptation_allowed":True}],
    "evidence":{"native_file":"fixture.af","native_reopened":True,"editable_objects_verified":True,"native_preview":"native.png","independent_preview":"target.png","renderer_match":True,"svg_file":"fixture.svg","svg_preflight":True,"pure_vector_verified":True,"target_size_preview":"small.png","landmarks":"landmarks.png","contour_decisions":"notes.md","overlay":"overlay.png","silhouette_without_reference":"silhouette.png"},
    "checkpoints":[{"stage":s,"decision":"pass","artifact":s+".png","observation":"synthetic observation"} for s in gate.STAGES],
    "critique_log":[{"before":"v1.png","after":"v2.png","defect":"fixture","fix":"fixture","comparison":"fixture"}],
    "acceptance":{"status":"accepted","scores":{c:4 for c in gate.CRITERIA},"blockers":[],"major_defects":[]}}
    d="a"*64
    j["visual_review"]={"author":"author-fixture","verdict":"review-ready","professional_gap":False,"generic_clip_art":False,
        "creative_premise":"synthetic fixture only","candidate_file":"fixture.svg","candidate_sha256":d,
        "isolated_preview":"isolated.png","preview_sha256":d,"comparison_sheet":"comparison.png","author_report":"author.md",
        "benchmarks":[{"source":"fixture-"+str(i),"creator":"fixture","observation":"synthetic","transfer":"synthetic","relevance":"synthetic","viewed":True,"viewing_record":"ref"+str(i)+".md"} for i in range(3)],
        "comparisons":[{"dimension":k,"location":"synthetic","candidate":"synthetic","benchmark":"synthetic","effect":"synthetic","resolution":"synthetic","outcome":"meets"} for k in ("concept","construction","shape_relationships","composition","style")],
        "user_decision":{"decision":"not-reviewed"},
        "independent_review":{"reviewer":"peer-fixture","kind":"fresh-vision-agent","verdict":"approved","candidate_sha256":d,"preview_sha256":d,"actual_images_viewed":True,"benchmarks_viewed":True,"report":"peer.md","calibration_passed":True,"calibration_report":"calibration.md"}}
    return j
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
    def test_no_visual_evidence(self):
        self.j.pop("visual_review");self.fail("mandatory visual review")
    def test_artistic_gap_overrides_perfect_scores(self):
        self.j["visual_review"]["professional_gap"]=True;self.fail("professional-quality gap")
    def test_generic_clipart_overrides_perfect_scores(self):
        self.j["visual_review"]["generic_clip_art"]=True;self.fail("clip-art")
    def test_user_rejection_overrides_peer(self):
        self.j["visual_review"]["user_decision"]={"decision":"rejected"};self.fail("User rejection")
    def test_fewer_than_three_benchmarks(self):
        self.j["visual_review"]["benchmarks"].pop();self.fail("three viewed")
    def test_duplicate_reference(self):
        self.j["visual_review"]["benchmarks"][0]["source"]="fixture-1";self.fail("distinct")
    def test_not_seen(self):
        self.j["visual_review"]["benchmarks"][0]["viewed"]=False;self.fail("viewing not evidenced")
    def test_missing_shape_comparison(self):
        self.j["visual_review"]["comparisons"].pop(2);self.fail("shape_relationships")
    def test_visual_gap_in_comparison(self):
        self.j["visual_review"]["comparisons"][0]["outcome"]="fails";self.fail("comparison gap")
    def test_stale_review(self):
        self.j["visual_review"]["independent_review"]["candidate_sha256"]="b"*64;self.fail("stale")
    def test_self_approval(self):
        self.j["visual_review"]["independent_review"]["reviewer"]="author-fixture";self.fail("Self-review")
    def test_uncalibrated_agent(self):
        self.j["visual_review"]["independent_review"]["calibration_passed"]=False;self.fail("calibration")
    def test_unseen_images(self):
        self.j["visual_review"]["independent_review"]["actual_images_viewed"]=False;self.fail("visual comparison")
    def test_no_peer_cannot_accept(self):
        self.j["visual_review"]["independent_review"]=None;self.fail("Accepted requires")
    def test_review_ready_without_peer(self):
        self.j["visual_review"]["independent_review"]=None
        self.j["acceptance"]["status"]="review-ready"
        self.assertEqual(gate.check_job(self.j),[])
    def test_negative_peer_blocks_review_ready(self):
        self.j["visual_review"]["independent_review"]["verdict"]="rejected"
        self.j["acceptance"]["status"]="review-ready";self.fail("reviewer rejected")
    def test_user_approval_instead_of_peer(self):
        v=self.j["visual_review"];v["independent_review"]=None;v["user_decision"]={"decision":"approved","candidate_sha256":v["candidate_sha256"],"evidence":"approval.md"}
        self.assertEqual(gate.check_job(self.j),[])
    def test_stale_user_approval(self):
        self.j["visual_review"]["user_decision"]={"decision":"approved","candidate_sha256":"b"*64,"evidence":"approval.md"}
        self.fail("exact candidate")
    def test_exact_conversion_uses_approved_source(self):
        self.j["evidence"].update(exact_conversion=True,conversion_reason="synthetic exact conversion")
        v=self.j["visual_review"];v["benchmarks"]=[];v["approved_reference"]="approved.svg"
        v["comparisons"]=[{**v["comparisons"][0],"dimension":x} for x in ("fidelity","craft")]
        self.assertEqual(gate.check_job(self.j),[])
        v["approved_reference"]="";self.fail("approved source")
    def test_actual_file_mutation_stales_digest(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/"fixture.svg").write_bytes(b"changed")
            (root/"isolated.png").write_bytes(b"preview")
            v=self.j["visual_review"]
            v["preview_sha256"]=hashlib.sha256(b"preview").hexdigest()
            self.assertTrue(any("Candidate review is stale" in e for e in gate.check_job(self.j,root)))
    def test_honest_artistic_rejection(self):
        self.assertEqual(gate.check_job({"acceptance":{"status":"rejected"}}),[])
if __name__=="__main__":unittest.main()
