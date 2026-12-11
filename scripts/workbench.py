#!/usr/bin/env python3
"""Create a local SVG job and batch actual candidate/peer proof renders.

This is a production aid, not an art generator or review authority. No network
or installations. Browser proof uses one installed Playwright Chromium process.
"""
import argparse
import base64
import hashlib
import importlib.util
import io
import json
import math
import re
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
LABEL=re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]{0,59}$")
BACKGROUNDS={"white":"#ffffff","dark":"#17212b","gray":"#808080"}

def module(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/"scripts"/file)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def init_job(root,routes,brief,scope="original"):
    root=Path(root).resolve()
    if not root.name or not isinstance(brief,str) or not brief.strip():
        raise ValueError("Provide a job directory and real brief")
    if not routes or any(r not in set("ABCDEFGHIJK") for r in routes):raise ValueError("Choose valid routes")
    if scope not in ("original","recreation","local-repair","exact-conversion"):raise ValueError("Invalid scope")
    path=root/"job.json"
    if path.exists():raise ValueError("Job already exists; resume without overwriting")
    root.mkdir(parents=True,exist_ok=True)
    for sub in ("references","work","review","exports"):
        (root/sub).mkdir(exist_ok=True)
    j=json.loads((ROOT/"assets/job-template.json").read_text(encoding="utf-8"))
    j.update(job_id=root.name,scope=scope,routes=list(dict.fromkeys(routes)),outputs=[])
    j["brief"]["subject"]=brief
    with path.open("x",encoding="utf-8") as f:json.dump(j,f,indent=2);f.write("\n")
    return path

def job_file(root,rel):
    p=Path(rel)
    if p.is_absolute():raise ValueError("Use paths relative to the job directory")
    p=(root/p).resolve()
    if not p.is_relative_to(root.resolve()) or not p.is_file():raise ValueError("Missing or out-of-job file: "+str(rel))
    return p

def dimensions(data):
    r=ET.fromstring(data)
    vals=[float(x) for x in re.split(r"[\s,]+",r.get("viewBox","").strip())]
    if len(vals)!=4 or not all(math.isfinite(x) for x in vals) or min(vals[2:])<=0:raise ValueError("Invalid viewBox")
    return vals

def fit(vb,s):
    ratio=vb[2]/vb[3]
    return max(1,round(s*min(1,ratio))),max(1,round(s*min(1,1/ratio)))

def sha(data):return hashlib.sha256(data).hexdigest()

def theme_variant(data,bg,enabled=False):
    """Review-only SVG root color override; original bytes and digest unchanged."""
    if not enabled or bg!="dark" or b"currentcolor" not in data.lower():return data
    root=ET.fromstring(data)
    root.set("style",root.get("style","").rstrip(";")+";color:#edf3f6 !important;")
    ET.register_namespace("","http://www.w3.org/2000/svg")
    return ET.tostring(root,encoding="utf-8")

def inputs(root,candidates,peers,profile,expected):
    v=module("svg_validator","validate-svg.py")
    paths=[(job_file(root,x),False) for x in candidates]+[(job_file(root,x),True) for x in peers]
    if not candidates or len(paths)>24 or len({p for p,_ in paths})!=len(paths):
        raise ValueError("Choose 1..24 unique candidate/peer files")
    result=[]
    for path,peer in paths:
        if path.suffix.lower()!=".svg":raise ValueError("Use local SVGs")
        errors,warnings=v.lint(path,"pure" if peer else profile,None if peer else expected)
        if errors:raise ValueError(str(path.name)+": "+"; ".join(errors))
        data=path.read_bytes()
        result.append(dict(path=path,peer=peer,data=data,viewbox=dimensions(data),warnings=warnings))
    return result

def proof(root,candidates,peers=(),sizes=(16,24,48),profile="pure",expected=None,label="v001",backend="auto",backgrounds=("white","dark"),theme_current_color=False):
    root=Path(root).resolve()
    if not LABEL.fullmatch(label):raise ValueError("Invalid proof label")
    if not sizes or len(sizes)>6 or len(set(sizes))!=len(sizes) or any(type(s) is not int or not 8<=s<=1024 for s in sizes):
        raise ValueError("Choose up to six distinct sizes 8..1024")
    if not backgrounds or len(set(backgrounds))!=len(backgrounds) or any(x not in BACKGROUNDS for x in backgrounds):raise ValueError("Invalid backgrounds")
    if profile not in ("pure","icon") or backend not in ("auto","browser","cairo"):raise ValueError("Invalid profile/backend")
    items=inputs(root,candidates,peers,profile,expected)
    dest=(root/"review"/label).resolve()
    if not dest.is_relative_to(root) or dest.exists():raise ValueError("Use a new proof label inside this job")
    from PIL import Image,ImageDraw
    cell=max(116,max(sizes)+20);row_h=max(sizes)+42
    total_w=cell*len(sizes)*len(backgrounds)
    total_h=row_h*len(items)
    if total_w*total_h>40_000_000:raise ValueError("Sheet too large; split families or reduce sizes")
    # Open one renderer for all candidate and benchmark assets.
    from contextlib import ExitStack
    with ExitStack() as stack:
        engine=None;browser=None
        if backend in ("auto","browser"):
            try:
                from playwright.sync_api import sync_playwright
                pw=stack.enter_context(sync_playwright())
                browser=pw.chromium.launch(headless=True)
                stack.callback(browser.close)
                page=browser.new_page(device_scale_factor=1)
                page.route("**/*",lambda route:route.abort());engine="browser"
            except Exception as e:
                if backend=="browser":raise ValueError("Browser unavailable: "+str(e).splitlines()[0]) from e
        if engine is None:
            try:import cairosvg;engine="cairo"
            except ImportError as e:raise ValueError("No installed renderer; use an authorized browser or CairoSVG") from e
        def render(data,w,h):
            if engine=="browser":
                page.set_viewport_size({"width":w,"height":h})
                url="data:image/svg+xml;base64,"+base64.b64encode(data).decode("ascii")
                page.set_content(f'<html><body style="margin:0;overflow:hidden"><img id="art" src="{url}" style="display:block;width:{w}px;height:{h}px;object-fit:contain"></body></html>')
                page.locator("#art").evaluate("(el)=>el.decode()")
                return page.screenshot(omit_background=True)
            return cairosvg.svg2png(bytestring=data,output_width=w,output_height=h,unsafe=False)
        dest.mkdir(parents=True,exist_ok=False)
        sheet=Image.new("RGB",(total_w,total_h),"#d2d5d6");draw=ImageDraw.Draw(sheet)
        outputs=[];manifest=[]
        for ri,item in enumerate(items):
            largest=None
            for ci,s in enumerate(sizes):
                w,h=fit(item["viewbox"],s);raw=render(item["data"],w,h)
                art=Image.open(io.BytesIO(raw)).convert("RGBA")
                if art.size!=(w,h):raise ValueError("Unexpected pixel dimensions")
                if s==max(sizes):largest=raw
                for bi,bg in enumerate(backgrounds):
                    x=(bi*len(sizes)+ci)*cell;y=ri*row_h
                    tile=Image.new("RGBA",(cell-8,row_h-32),BACKGROUNDS[bg])
                    variant=theme_variant(item["data"],bg,theme_current_color)
                    display=art if variant==item["data"] else Image.open(io.BytesIO(render(variant,w,h))).convert("RGBA")
                    tile.alpha_composite(display,((tile.width-w)//2,(tile.height-h)//2))
                    sheet.paste(tile.convert("RGB"),(x+4,y+27))
                    title=("Peer" if item["peer"] else "Art")+" "+str(ri+1)+" / "+str(w)+"x"+str(h)+(" / themed" if variant!=item["data"] else "")
                    draw.text((x+6,y+4),title,fill="#17212b")
                    draw.text((x+6,y+15),item["path"].stem[:20],fill="#17212b")
            png=dest/(("peer" if item["peer"] else "art")+f"-{ri+1:02d}.png")
            png.write_bytes(largest)
            row={"svg":item["path"].relative_to(root).as_posix(),"preview":png.relative_to(root).as_posix(),
                 "viewbox":item["viewbox"],"profile":"pure" if item["peer"] else profile,
                 "svg_sha256":sha(item["data"]),"preview_sha256":sha(largest),"target_render_verified":False}
            manifest.append({**row,"peer":item["peer"],"warnings":item["warnings"]})
            if not item["peer"]:outputs.append(row)
        sheet.save(dest/"family-proof.png")
        (dest/"manifest.json").write_text(json.dumps({"backend":engine,"sizes":list(sizes),"backgrounds":list(backgrounds),"assets":manifest,"outputs":outputs,"status":"not-reviewed","theme_current_color":theme_current_color,"note":"Rendered only. Themed dark cells are review-only SVG root color overrides, not source changes or proof of target CSS integration. Individual PNG previews preserve actual source appearance. Actual reviewer must inspect and verify target."},indent=2)+"\n",encoding="utf-8")
    return dest/"family-proof.png"

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest="cmd",required=True)
    q=sub.add_parser("init");q.add_argument("job",type=Path);q.add_argument("--route",nargs="+",required=True);q.add_argument("--brief",required=True);q.add_argument("--scope",choices=["original","recreation","local-repair","exact-conversion"],default="original")
    q=sub.add_parser("proof");q.add_argument("job",type=Path);q.add_argument("--svg",nargs="+",required=True);q.add_argument("--peer",nargs="+",default=[]);q.add_argument("--sizes",type=int,nargs="+",default=[16,24,48]);q.add_argument("--profile",choices=["pure","icon"],default="pure");q.add_argument("--viewbox",type=float,nargs=4);q.add_argument("--label",default="v001");q.add_argument("--backend",choices=["auto","browser","cairo"],default="auto");q.add_argument("--backgrounds",nargs="+",choices=sorted(BACKGROUNDS),default=["white","dark"]);q.add_argument("--theme-current-color",action="store_true",help="Simulate light inherited currentColor in dark proof cells only")
    a=p.parse_args()
    try:
        if a.cmd=="init":print("Job:",init_job(a.job,a.route,a.brief,a.scope))
        else:
            path=proof(a.job,a.svg,a.peer,a.sizes,a.profile,a.viewbox,a.label,a.backend,a.backgrounds,a.theme_current_color)
            print("Proof:",path,"\nManifest:",path.parent/"manifest.json","\nActually inspect at target size. No artistic acceptance recorded.")
    except (ValueError,KeyError,TypeError,OSError,ImportError) as e:p.error(str(e))
if __name__=="__main__":main()
