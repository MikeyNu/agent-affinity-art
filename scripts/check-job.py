#!/usr/bin/env python3
"""Validate a job's claimed acceptance evidence, not the art itself."""
import argparse
import hashlib
import re
import json
import math
from pathlib import Path

STAGES=("brief","thumbnails","gesture","silhouette","vector","colour","finish","revision","export")
CRITERIA=("brief","composition","construction","silhouette","colour","line_style","craft","production")

def filled(x):
    return isinstance(x,str) and bool(x.strip())

def check_job(job, root=None):
    errors=[]
    def require(ok, msg):
        if not ok: errors.append(msg)
    def artifact(p):
        if not filled(p): return False
        if root is None: return True  # Synthetic tests only, never evidence of file existence.
        candidate=Path(p)
        if not candidate.is_absolute(): candidate=root/candidate
        try:
            return candidate.resolve().is_relative_to(root.resolve()) and candidate.is_file() and candidate.stat().st_size>0
        except (OSError,ValueError): return False
    if not isinstance(job,dict): return ["Job must be an object"]
    accept=job.get("acceptance",{})
    if not isinstance(accept,dict): return ["Invalid acceptance record"]
    status=accept.get("status","not-reviewed")
    require(status in {"not-reviewed","blocked","partial","rejected","review-ready","accepted"},"Unknown acceptance status")
    if status not in {"review-ready","accepted"}: return errors
    env=job.get("environment",{})
    proof=job.get("evidence",{})
    deliver=job.get("deliverables",{})
    require(isinstance(env,dict) and isinstance(proof,dict) and isinstance(deliver,dict),"Missing environment/evidence/deliverables object")
    if not all(isinstance(x,dict) for x in (env,proof,deliver)):return errors
    require(env.get("execution_route") in {"native-sdk","gui","svg-import-native"},"No verified native execution route")
    require(filled(env.get("affinity_version")),"Missing actual Affinity version")
    require(bool(env.get("capability_evidence")),"Missing capability evidence")
    require(proof.get("native_reopened") is True and proof.get("editable_objects_verified") is True,"Native reopen/editability not verified")
    require(artifact(proof.get("native_file")),"Missing native artifact")
    require(str(proof.get("native_file","")).lower().endswith((".af",".afdesign")),"Native extension required")
    require(artifact(proof.get("native_preview")) and artifact(proof.get("independent_preview")),"Missing native/independent render")
    require(proof.get("renderer_match") is True,"Renderer parity not verified")
    if deliver.get("svg",True):
        require(artifact(proof.get("svg_file")),"Missing SVG")
        require(proof.get("svg_preflight") is True,"SVG preflight failed or not run")
        if deliver.get("pure_vector",True): require(proof.get("pure_vector_verified") is True,"Pure vector not verified")
    checkpoints=job.get("checkpoints",[])
    require(isinstance(checkpoints,list),"Invalid checkpoints")
    if isinstance(checkpoints,list):
        stages=[]
        for item in checkpoints:
            if not isinstance(item,dict): require(False,"Invalid checkpoint");continue
            if item.get("decision")=="pass":
                stages.append(item.get("stage"))
                require(artifact(item.get("artifact")),"Missing checkpoint artifact")
                require(filled(item.get("observation")),"Missing observed checkpoint review")
        last=-1
        for stage in STAGES:
            # For exact format-only conversion, explicit user-approved exemption and reason required.
            if proof.get("exact_conversion") is True and filled(proof.get("conversion_reason")) and stage in {"thumbnails","gesture","colour","finish","revision"}:continue
            try: idx=stages.index(stage,last+1)
            except ValueError: require(False,"Missing/out-of-order passed stage: "+stage);continue
            last=idx
    if job.get("reference_assisted") is True:
        refs=job.get("reference_records",[])
        require(isinstance(refs,list) and len(refs)>0,"Missing reference records")
        if isinstance(refs,list):
            for r in refs:
                require(isinstance(r,dict) and all(filled(r.get(k)) for k in ("source","creator","rights","rationale")) and r.get("adaptation_allowed") is True,"Unverified tracing rights or missing reference rationale")
        for field in ("landmarks","contour_decisions","overlay","silhouette_without_reference"):
            require(artifact(proof.get(field)),"Missing tracing proof: "+field)
    if not (proof.get("exact_conversion") is True and filled(proof.get("conversion_reason"))):
        revisions=job.get("critique_log",[])
        require(isinstance(revisions,list) and any(isinstance(r,dict) and artifact(r.get("before")) and artifact(r.get("after")) and filled(r.get("defect")) and filled(r.get("fix")) and filled(r.get("comparison")) for r in revisions),"Missing observed comparison revision")
    require(artifact(proof.get("target_size_preview")),"Missing actual-size proof")
    # This gate verifies the existence and consistency of a visual review record.
    # It cannot evaluate the image, the honesty of observations, or aesthetic merit.
    visual=job.get("visual_review")
    if not isinstance(visual,dict):
        require(False,"Missing mandatory visual review")
    else:
        author=visual.get("author")
        require(filled(author),"Missing artwork author/review identity")
        require(visual.get("verdict")=="review-ready","Author visual verdict must be review-ready")
        require(visual.get("professional_gap") is False,"Unresolved or unassessed professional-quality gap")
        require(visual.get("generic_clip_art") is False,"Generic clip-art quality not ruled out")
        require(filled(visual.get("creative_premise")),"Missing creative premise")
        require(artifact(visual.get("isolated_preview")),"Missing isolated artwork preview")
        require(artifact(visual.get("comparison_sheet")),"Missing matched-scale benchmark comparison")
        require(artifact(visual.get("author_report")),"Missing observed author visual critique")
        expected=proof.get("svg_file") if deliver.get("svg",True) else proof.get("native_file")
        require(filled(expected) and visual.get("candidate_file")==expected,"Review must identify final deliverable")
        digest=visual.get("candidate_sha256")
        preview_digest=visual.get("preview_sha256")
        for file,d,label in ((expected,digest,"Candidate"),(visual.get("isolated_preview"),preview_digest,"Preview")):
            valid_digest=isinstance(d,str) and bool(re.fullmatch(r"[0-9a-f]{64}",d))
            require(valid_digest,label+" SHA-256 missing or malformed")
            if root is not None and valid_digest and artifact(file):
                try:
                    candidate=(root/Path(file)).resolve()
                    with candidate.open("rb") as stream:
                        h=hashlib.sha256()
                        for chunk in iter(lambda:stream.read(1048576),b""):h.update(chunk)
                    require(h.hexdigest()==d,label+" review is stale: SHA-256 mismatch")
                except (OSError,ValueError):require(False,label+" digest could not be verified")
        exact=proof.get("exact_conversion") is True and filled(proof.get("conversion_reason"))
        if exact:
            require(artifact(visual.get("approved_reference")),"Missing approved source for exact conversion")
        else:
            refs=visual.get("benchmarks")
            require(isinstance(refs,list) and len(refs)>=3,"At least three viewed professional references required")
            if isinstance(refs,list):
                sources=set()
                for r in refs:
                    if not isinstance(r,dict):
                        require(False,"Invalid benchmark record");continue
                    require(all(filled(r.get(k)) for k in ("source","creator","observation","transfer","relevance")),"Incomplete visual benchmark observation")
                    require(r.get("viewed") is True and artifact(r.get("viewing_record")),"Benchmark viewing not evidenced")
                    if filled(r.get("source")):sources.add(r["source"].strip())
                require(len(sources)>=3,"Three distinct professional references required")
        observations=visual.get("comparisons")
        require(isinstance(observations,list) and bool(observations),"Missing location-specific visual comparisons")
        observed=set()
        if isinstance(observations,list):
            for c in observations:
                if not isinstance(c,dict):
                    require(False,"Invalid visual comparison");continue
                require(all(filled(c.get(k)) for k in ("dimension","location","candidate","benchmark","effect","resolution")),"Ungrounded visual comparison")
                require(c.get("outcome")=="meets","Unresolved visual comparison gap")
                if filled(c.get("dimension")):observed.add(c["dimension"])
        mandatory={"fidelity","craft"} if exact else {"concept","construction","shape_relationships","composition","style"}
        require(mandatory.issubset(observed),"Missing visual comparison dimensions: "+", ".join(sorted(mandatory-observed)))
        decision=visual.get("user_decision")
        require(isinstance(decision,dict),"Missing explicit latest user decision record")
        user_approved=False
        if isinstance(decision,dict):
            choice=decision.get("decision")
            require(choice in {"not-reviewed","approved","rejected"},"Unknown user decision")
            require(choice!="rejected","User rejection vetoes acceptance and review-ready")
            if choice=="approved":
                user_approved=(decision.get("candidate_sha256")==digest and artifact(decision.get("evidence")))
                require(user_approved,"User approval must evidence this exact candidate")
        peer=visual.get("independent_review")
        # A negative independent review also blocks review-ready; it may not be silently ignored.
        if isinstance(peer,dict) and peer.get("verdict")=="rejected":
            require(False,"Independent reviewer rejected candidate")
        if status=="accepted" and not user_approved:
            require(isinstance(peer,dict),"Accepted requires independent visual review or explicit user approval")
            if isinstance(peer,dict):
                require(filled(peer.get("reviewer")) and peer.get("reviewer")!=author,"Self-review cannot certify acceptance")
                require(peer.get("kind") in {"human","fresh-vision-agent"},"Invalid independent review route")
                require(peer.get("verdict")=="approved","Independent visual approval missing")
                require(peer.get("candidate_sha256")==digest and peer.get("preview_sha256")==preview_digest,"Independent review is stale")
                require(peer.get("actual_images_viewed") is True and peer.get("benchmarks_viewed") is True,"Independent visual comparison not verified")
                require(artifact(peer.get("report")),"Missing independent visual report")
                if peer.get("kind")=="fresh-vision-agent":
                    require(peer.get("calibration_passed") is True and artifact(peer.get("calibration_report")),"Vision reviewer calibration not evidenced")

    require(not accept.get("blockers"),"Unresolved blockers")
    require(not accept.get("major_defects"),"Unresolved major defects")
    scores=accept.get("scores",{})
    na=accept.get("not_applicable",{})
    require(isinstance(scores,dict) and isinstance(na,dict),"Invalid scores")
    valid=[]
    if isinstance(scores,dict) and isinstance(na,dict):
        for key in CRITERIA:
            if key not in ("brief","craft","production") and filled(na.get(key)):continue
            s=scores.get(key)
            ok=type(s) in (int,float) and math.isfinite(s) and 3<=s<=4
            require(ok,"Missing/failed score: "+key)
            if ok:valid.append(s)
        require(bool(valid) and sum(valid)/len(valid)>=3.5,"Mean score below 3.5")
    return errors

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("job",type=Path)
    a=p.parse_args()
    try: job=json.loads(a.job.read_text(encoding="utf-8-sig")); errors=check_job(job,a.job.resolve().parent)
    except (OSError,ValueError) as exc: p.error(str(exc))
    for e in errors: print("FAIL:",e)
    status=job.get("acceptance",{}).get("status") if isinstance(job,dict) and isinstance(job.get("acceptance",{}),dict) else "invalid"
    print(("FAIL" if errors else "PASS")+" evidence structure; claimed status: "+str(status))
    print("This is an evidence-record integrity check, not an artistic review, authenticated approval, or proof of genuine tool actions.")
    return int(bool(errors))
if __name__=="__main__": raise SystemExit(main())
