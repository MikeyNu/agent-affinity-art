#!/usr/bin/env python3
"""Validate a job's claimed acceptance evidence, not the art itself."""
import argparse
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
    require(status in {"not-reviewed","blocked","partial","accepted"},"Unknown acceptance status")
    if status!="accepted": return errors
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
    print("Not an artistic review or proof of genuine tool actions.")
    return int(bool(errors))
if __name__=="__main__": raise SystemExit(main())
