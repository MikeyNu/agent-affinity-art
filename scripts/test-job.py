#!/usr/bin/env python3
"""Synthetic acceptance fixtures; not real artistic reviews."""
import importlib.util,json,tempfile,unittest,hashlib
from pathlib import Path
spec=importlib.util.spec_from_file_location("gate",Path(__file__).with_name("check-job.py"));g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
SVG='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="6"/></svg>'
PNG=b"\x89PNG\r\n\x1a\nsynthetic fixture, not a real image"
class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        def write(p,data=b"synthetic"):
            (self.root/p).write_bytes(data);return p
        self.write=write
        write("art.svg",SVG.encode());write("preview.png",PNG)
        o={"svg":"art.svg","preview":"preview.png","svg_sha256":g.digest(self.root/"art.svg"),"preview_sha256":g.digest(self.root/"preview.png"),"viewbox":[0,0,24,24],"profile":"pure","target_render_verified":True}
        b=g.bundle_hash([o])
        self.j={"schema_version":2,"scope":"original","outputs":[o],"checkpoints":[{"stage":s,"decision":"pass","artifact":write(s+".txt"),"observation":"synthetic"} for s in g.STAGES],
        "critique_log":[{"before":write("before.png"),"after":write("after.png"),"location":"synthetic","defect":"synthetic","fix":"synthetic","comparison":"synthetic"}],
        "evidence":{"target_size_preview":write("small.png")},
        "acceptance":{"status":"accepted","scores":{k:4 for k in g.CRITERIA},"score_evidence":{k:"synthetic" for k in g.CRITERIA},"blockers":[],"major_defects":[]},
        "visual_review":{"author":"author-fixture","verdict":"review-ready","professional_gap":False,"generic_clip_art":False,"creative_premise":"synthetic","comparison_sheet":write("compare.png"),"author_report":write("report.md"),
        "benchmarks":[{"source":"fixture-"+str(i),"creator":"fixture","observation":"synthetic","transfer":"synthetic","relevance":"synthetic","viewed":True,"viewing_record":write("ref"+str(i)+".md")} for i in range(3)],
        "comparisons":[{"dimension":k,"location":"synthetic","candidate":"synthetic","benchmark":"synthetic","effect":"synthetic","resolution":"synthetic","outcome":"meets"} for k in ("concept","construction","shape_relationships","composition","style")],
        "user_decision":{"decision":"not-reviewed"},"independent_review":{"reviewer":"peer-fixture","kind":"fresh-vision-agent","verdict":"approved","bundle_sha256":b,"actual_images_viewed":True,"benchmarks_viewed":True,"report":write("peer.md"),"calibration_passed":True,"calibration_report":write("calibration.md")}}}
    def tearDown(self):self.tmp.cleanup()
    def fail(self,s):self.assertTrue(any(s in e for e in g.check_job(self.j,self.root)),g.check_job(self.j,self.root))
    def test_good_record(self):self.assertEqual(g.check_job(self.j,self.root),[])
    def test_stale_svg(self):self.write("art.svg",SVG.replace('r="6"','r="7"').encode());self.fail("SVG review is stale")
    def test_stale_preview(self):self.write("preview.png",PNG+b"x");self.fail("Preview review is stale")
    def test_lint_actual(self):self.write("art.svg",SVG.replace("</svg>",'<image href="a.png"/></svg>').encode());self.fail("SVG lint failed")
    def test_artistic_gap(self):self.j["visual_review"]["professional_gap"]=True;self.fail("professional-quality")
    def test_generic(self):self.j["visual_review"]["generic_clip_art"]=True;self.fail("clip-art")
    def test_owner_rejection(self):self.j["visual_review"]["user_decision"]={"decision":"rejected"};self.fail("User rejection")
    def test_peer_rejection(self):self.j["acceptance"]["status"]="review-ready";self.j["visual_review"]["independent_review"]["verdict"]="rejected";self.fail("reviewer rejected")
    def test_no_peer(self):self.j["visual_review"]["independent_review"]=None;self.fail("Accepted requires")
    def test_review_ready(self):self.j["visual_review"]["independent_review"]=None;self.j["acceptance"]["status"]="review-ready";self.assertEqual(g.check_job(self.j,self.root),[])
    def test_self_approval(self):self.j["visual_review"]["independent_review"]["reviewer"]="author-fixture";self.fail("Self-review")
    def test_unseen(self):self.j["visual_review"]["benchmarks"][0]["viewed"]=False;self.fail("viewing not evidenced")
    def test_few_refs(self):self.j["visual_review"]["benchmarks"].pop();self.fail("three viewed")
    def test_duplicate_refs(self):self.j["visual_review"]["benchmarks"][0]["source"]="fixture-1";self.fail("distinct")
    def test_missing_comp(self):self.j["visual_review"]["comparisons"].pop();self.fail("comparison dimensions")
    def test_unresolved_comp(self):self.j["visual_review"]["comparisons"][0]["outcome"]="fails";self.fail("comparison gap")
    def test_uncalibrated(self):self.j["visual_review"]["independent_review"]["calibration_passed"]=False;self.fail("calibration")
    def test_stale_peer(self):self.j["visual_review"]["independent_review"]["bundle_sha256"]="0"*64;self.fail("Independent review is stale")
    def test_score(self):self.j["acceptance"]["scores"]["construction"]=2;self.fail("construction")
    def test_no_mean_beauty_gate(self):
        self.j["acceptance"]["scores"]={k:3 for k in g.CRITERIA}
        self.assertEqual(g.check_job(self.j,self.root),[])
    def test_qualitative_benchmark_assessment(self):
        self.j["acceptance"].update(scores={},score_evidence={})
        self.assertEqual(g.check_job(self.j,self.root),[])
        self.j["visual_review"]["comparisons"][0]["outcome"]="fails"
        self.fail("comparison gap")
    def test_high_scores_cannot_offset_major_defect(self):
        self.j["acceptance"]["major_defects"]=["Hand does not grip the handle"]
        self.fail("Unresolved major defects")
    def test_no_score_evidence(self):self.j["acceptance"]["score_evidence"].pop("concept");self.fail("score evidence")
    def test_no_revision(self):self.j["critique_log"]=[];self.fail("comparison revision")
    def test_no_stage(self):self.j["checkpoints"].pop(2);self.fail("gesture")
    def test_out_of_order(self):self.j["checkpoints"][2],self.j["checkpoints"][3]=self.j["checkpoints"][3],self.j["checkpoints"][2];self.fail("out-of-order")
    def test_reference_rights(self):self.j["reference_assisted"]=True;self.j["reference_records"]=[{"adaptation_allowed":False}];self.fail("rights")
    def test_no_target(self):self.j["outputs"][0]["target_render_verified"]=False;self.fail("Target renderer")
    def test_missing_preview(self):self.j["outputs"][0]["preview"]="absent.png";self.fail("Missing PNG")
    def test_escape_path(self):self.j["outputs"][0]["svg"]="../other.svg";self.fail("Missing SVG")
    def test_duplicate_svg(self):self.j["outputs"].append(dict(self.j["outputs"][0]));self.fail("Duplicate SVG")
    def test_valid_owner_approval(self):
        v=self.j["visual_review"];v["independent_review"]=None;v["user_decision"]={"decision":"approved","bundle_sha256":g.bundle_hash(self.j["outputs"]),"evidence":self.write("approval.md")};self.assertEqual(g.check_job(self.j,self.root),[])
    def test_local_repair(self):
        self.j["scope"]="local-repair";self.j["evidence"].update(approved_source=self.write("old.svg",SVG.encode()),scope_comparison=self.write("diff.png"),scope_preserved=True)
        v=self.j["visual_review"];v["benchmarks"]=[];v["comparisons"]=[{**v["comparisons"][0],"dimension":k} for k in ("fidelity","craft")]
        self.assertEqual(g.check_job(self.j,self.root),[])
        self.j["evidence"]["scope_preserved"]=False;self.fail("preservation")
    def test_honest_partial(self):self.assertEqual(g.check_job({"acceptance":{"status":"partial"}},self.root),[])
if __name__=="__main__":unittest.main()
