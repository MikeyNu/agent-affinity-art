#!/usr/bin/env python3
"""Check claimed SVG acceptance record, file hashes and local evidence. Not an art judge."""
import argparse,hashlib,importlib.util,json,math,re
from pathlib import Path
STAGES=("brief","thumbnails","gesture","silhouette","geometry","colour","finish","revision","export")
CRITERIA=("brief","concept","composition","construction","silhouette","shape_relationships","colour","line_style","craft","production")
HASH=re.compile(r"^[0-9a-f]{64}$")
def filled(v):return isinstance(v,str) and bool(v.strip())
def digest(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda:f.read(1048576),b""):h.update(chunk)
    return h.hexdigest()
def bundle_hash(outputs):
    """Order-independent exact manifest; both SVG and preview digests included."""
    rows=[{k:o[k] for k in ("svg","preview","svg_sha256","preview_sha256","viewbox","profile")} for o in outputs]
    rows.sort(key=lambda o:o["svg"])
    return hashlib.sha256(json.dumps(rows,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode()).hexdigest()
def safe_path(root,p):
    if not filled(p) or Path(p).is_absolute():return None
    try:
        q=(root/Path(p)).resolve()
        if q.is_relative_to(root.resolve()) and q.is_file() and q.stat().st_size>0:return q
    except (ValueError,OSError):pass
    return None
def linter():
    spec=importlib.util.spec_from_file_location("validator",Path(__file__).with_name("validate-svg.py"));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def check_job(job,root):
    root=Path(root);errors=[]
    def req(ok,msg):
        if not ok:errors.append(msg)
    def art(p):return safe_path(root,p) is not None
    if not isinstance(job,dict):return ["Job must be object"]
    a=job.get("acceptance",{})
    if not isinstance(a,dict):return ["Invalid acceptance object"]
    status=a.get("status")
    if status not in {"not-reviewed","partial","blocked","rejected","review-ready","accepted"}:return ["Unknown acceptance status"]
    if status not in {"review-ready","accepted"}:return []
    req(job.get("schema_version")==2,"Expected SVG-first schema_version 2")
    scope=job.get("scope")
    req(scope in {"original","recreation","local-repair","exact-conversion"},"Unknown scope")
    preserve=scope in {"local-repair","exact-conversion"}
    evidence=job.get("evidence",{});visual=job.get("visual_review",{})
    if not isinstance(evidence,dict) or not isinstance(visual,dict):return errors+["Missing evidence/visual_review"]
    outputs=job.get("outputs")
    req(isinstance(outputs,list) and bool(outputs),"No deliverable SVGs")
    bundle=None;seen=set();previews=set();valid_rows=True
    validator=linter()
    if isinstance(outputs,list):
        for o in outputs:
            if not isinstance(o,dict):req(False,"Invalid output row");valid_rows=False;continue
            p=o.get("svg");pr=o.get("preview");vb=o.get("viewbox");profile=o.get("profile")
            f=safe_path(root,p);q=safe_path(root,pr)
            req(f is not None and str(p).lower().endswith(".svg"),"Missing SVG output")
            req(q is not None and str(pr).lower().endswith(".png"),"Missing PNG preview")
            if q is not None:
                try:
                    with q.open("rb") as stream:req(stream.read(8)==b"\x89PNG\r\n\x1a\n","Preview not PNG")
                except OSError:req(False,"Preview unreadable")
            req(f is not None and f not in seen,"Duplicate SVG output")
            req(q is not None and q not in previews,"Duplicate output preview")
            seen.add(f);previews.add(q)
            good_vb=isinstance(vb,list) and len(vb)==4 and all(type(v) in (int,float) and math.isfinite(v) for v in vb) and min(vb[2:])>0
            req(good_vb,"Invalid expected viewBox")
            req(profile in {"pure","icon"},"Unsupported final profile; pure vector only")
            if f and good_vb and profile in {"pure","icon"}:
                issues,_=validator.lint(f,profile,vb)
                req(not issues,"SVG lint failed: "+"; ".join(issues))
            for path,key,label in ((f,"svg_sha256","SVG"),(q,"preview_sha256","Preview")):
                value=o.get(key);good=isinstance(value,str) and HASH.fullmatch(value)
                req(good,label+" hash missing")
                if path and good:req(digest(path)==value,label+" review is stale: SHA-256 mismatch")
            req(o.get("target_render_verified") is True,"Target renderer inspection missing")
            if not all(k in o for k in ("svg","preview","svg_sha256","preview_sha256","viewbox","profile")):valid_rows=False
        if outputs and valid_rows:
            try:bundle=bundle_hash(outputs)
            except (KeyError,TypeError,ValueError):req(False,"Bundle manifest invalid")
    req(art(evidence.get("target_size_preview")),"Missing actual-size proof")
    if preserve:
        req(art(evidence.get("approved_source")) and art(evidence.get("scope_comparison")) and evidence.get("scope_preserved") is True,"Approved-source preservation evidence missing")
    stages=job.get("checkpoints",[])
    req(isinstance(stages,list),"Invalid checkpoints")
    if isinstance(stages,list):
        passed=[]
        for item in stages:
            if not isinstance(item,dict):req(False,"Invalid stage record");continue
            if item.get("decision")=="pass":
                passed.append(item.get("stage"))
                req(art(item.get("artifact")) and filled(item.get("observation")),"Missing stage proof/observation")
        mandatory=("brief","revision","export") if scope=="local-repair" else ("brief","export") if scope=="exact-conversion" else STAGES
        last=-1
        for name in mandatory:
            try:last=passed.index(name,last+1)
            except ValueError:req(False,"Missing/out-of-order passed stage: "+name)
    if job.get("reference_assisted") is True:
        refs=job.get("reference_records")
        req(isinstance(refs,list) and bool(refs),"Missing reference records")
        if isinstance(refs,list):
            for r in refs:req(isinstance(r,dict) and all(filled(r.get(k)) for k in ("source","creator","rights","rationale")) and r.get("adaptation_allowed") is True,"Unverified tracing rights")
        for name in ("landmarks","contour_decisions","overlay","silhouette"):req(art(evidence.get(name)),"Missing tracing proof: "+name)
    if scope!="exact-conversion":
        rev=job.get("critique_log",[])
        req(isinstance(rev,list) and any(isinstance(x,dict) and art(x.get("before")) and art(x.get("after")) and x.get("before")!=x.get("after") and all(filled(x.get(k)) for k in ("location","defect","fix","comparison")) for x in rev),"Missing observed comparison revision")
    req(not a.get("blockers"),"Unresolved blockers");req(not a.get("major_defects"),"Unresolved major defects")
    scores=a.get("scores",{});notes=a.get("score_evidence",{});na=a.get("not_applicable",{})
    req(isinstance(scores,dict) and isinstance(notes,dict) and isinstance(na,dict),"Invalid rubric")
    # Scores are optional descriptive anchors. An average cannot establish
    # commercial fitness; exact benchmark comparisons and defect vetoes below do.
    if all(isinstance(x,dict) for x in (scores,notes,na)) and scores:
        for k in CRITERIA:
            if k not in {"brief","craft","production","construction","silhouette","shape_relationships","composition","concept","line_style"} and filled(na.get(k)):continue
            if preserve and k=="concept" and filled(na.get(k)):continue
            s=scores.get(k);ok=type(s) in (int,float) and math.isfinite(s) and 3<=s<=4
            req(ok,"Missing/failed score: "+k);req(filled(notes.get(k)),"Missing observed score evidence: "+k)
    author=visual.get("author")
    req(filled(author) and filled(visual.get("creative_premise")),"Missing author/premise")
    req(visual.get("verdict")=="review-ready","Author verdict not review-ready")
    req(visual.get("professional_gap") is False,"Unresolved/unassessed professional-quality gap")
    req(visual.get("generic_clip_art") is False,"Generic clip-art quality not ruled out")
    req(art(visual.get("comparison_sheet")) and art(visual.get("author_report")),"Missing visual comparison/author report")
    if not preserve:
        refs=visual.get("benchmarks");req(isinstance(refs,list) and len(refs)>=3,"At least three viewed professional references required")
        sources=set()
        if isinstance(refs,list):
            for r in refs:
                if not isinstance(r,dict):req(False,"Invalid benchmark");continue
                req(all(filled(r.get(k)) for k in ("source","creator","observation","transfer","relevance")),"Incomplete benchmark observation")
                req(r.get("viewed") is True and art(r.get("viewing_record")),"Benchmark viewing not evidenced")
                if filled(r.get("source")):sources.add(r["source"].strip())
        req(len(sources)>=3,"Three distinct references required")
    comp=visual.get("comparisons")
    req(isinstance(comp,list) and bool(comp),"Missing location-specific comparisons")
    observed=set()
    if isinstance(comp,list):
        for c in comp:
            if not isinstance(c,dict):req(False,"Invalid comparison");continue
            req(all(filled(c.get(k)) for k in ("dimension","location","candidate","benchmark","effect","resolution")),"Ungrounded visual comparison")
            req(c.get("outcome")=="meets","Unresolved visual comparison gap")
            if filled(c.get("dimension")):observed.add(c["dimension"])
    mandatory={"fidelity","craft"} if preserve else {"concept","construction","shape_relationships","composition","style"}
    req(mandatory<=observed,"Missing comparison dimensions: "+", ".join(sorted(mandatory-observed)))
    u=visual.get("user_decision");approved=False
    req(isinstance(u,dict),"Missing latest user decision")
    if isinstance(u,dict):
        choice=u.get("decision")
        req(choice in {"not-reviewed","approved","rejected"},"Invalid user decision")
        req(choice!="rejected","User rejection vetoes approval")
        if choice=="approved":
            approved=bundle is not None and u.get("bundle_sha256")==bundle and art(u.get("evidence"))
            req(approved,"User approval must evidence exact bundle")
    peer=visual.get("independent_review")
    if isinstance(peer,dict) and peer.get("verdict")=="rejected":req(False,"Independent reviewer rejected candidate")
    if status=="accepted" and not approved:
        req(isinstance(peer,dict),"Accepted requires independent review or exact user approval")
        if isinstance(peer,dict):
            req(filled(peer.get("reviewer")) and peer.get("reviewer")!=author,"Self-review cannot certify acceptance")
            req(peer.get("kind") in {"human","fresh-vision-agent"},"Invalid review route")
            req(peer.get("verdict")=="approved","Independent visual approval missing")
            req(bundle is not None and peer.get("bundle_sha256")==bundle,"Independent review is stale")
            req(peer.get("actual_images_viewed") is True and peer.get("benchmarks_viewed") is True,"Independent visual comparison not verified")
            req(art(peer.get("report")),"Missing independent visual report")
            if peer.get("kind")=="fresh-vision-agent":req(peer.get("calibration_passed") is True and art(peer.get("calibration_report")),"Vision reviewer calibration not evidenced")
    return errors
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("job",type=Path);p.add_argument("--hash-bundle",action="store_true");a=p.parse_args()
    try:
        j=json.loads(a.job.read_text(encoding="utf-8-sig"))
        if a.hash_bundle:print(bundle_hash(j["outputs"]));return 0
        errors=check_job(j,a.job.resolve().parent)
    except (ValueError,TypeError,KeyError,OSError) as exc:p.error(str(exc))
    for e in errors:print("FAIL:",e)
    claimed=j.get("acceptance",{}).get("status")
    if not errors and claimed not in {"review-ready","accepted"}:
        print("STATUS ONLY; claimed status: "+str(claimed)+". Completeness and art quality were not checked for this status.")
    else:print(("FAIL" if errors else "PASS")+" evidence record; claimed status: "+str(claimed))
    print("Not artistic approval or authentication of reviewer claims.")
    return int(bool(errors))
if __name__=="__main__":raise SystemExit(main())
