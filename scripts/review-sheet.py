#!/usr/bin/env python3
"""Inspect one SVG at multiple true pixel sizes and backgrounds; no automatic installs."""
import argparse
import importlib.util
import tempfile
from pathlib import Path
import xml.etree.ElementTree as ET
import re
import math
from svg_render import BACKENDS

BACKGROUNDS={"white":"#ffffff","dark":"#17212b","gray":"#808080"}

def fitted_size(ratio,long_edge):
    if not math.isfinite(ratio) or ratio<=0 or type(long_edge) is not int or long_edge<=0:
        raise ValueError("Positive finite aspect ratio and integer long edge required")
    return (max(1,round(long_edge*min(1,ratio))),max(1,round(long_edge*min(1,1/ratio))))

def load_renderer():
    spec=importlib.util.spec_from_file_location("svg_renderer",Path(__file__).with_name("render-svg.py"))
    renderer=importlib.util.module_from_spec(spec);spec.loader.exec_module(renderer)
    return renderer

def create_sheet(svg,output,sizes=(16,24,48,256),backgrounds=("white","dark"),backend="auto"):
    svg,output=Path(svg),Path(output)
    if not sizes or len(sizes)>8 or any(type(s) is not int or s<8 or s>1024 for s in sizes):
        raise ValueError("Use 1-8 integer sizes from 8 to 1024 px")
    if len(set(sizes))!=len(sizes) or not backgrounds or len(backgrounds)>3 or len(set(backgrounds))!=len(backgrounds) or any(b not in BACKGROUNDS for b in backgrounds):
        raise ValueError("Use unique sizes and 1-3 distinct supported backgrounds")
    if output.suffix.lower()!=".png" or output.exists():
        raise ValueError("Use a new .png output path; no overwrite")
    renderer=load_renderer()
    errors,warnings=renderer.load_linter().lint(svg,"pure")
    if errors:raise ValueError("SVG preflight failed: "+"; ".join(errors))
    from PIL import Image,ImageDraw
    vb=[float(x) for x in re.split(r"[\s,]+",ET.fromstring(svg.read_bytes()).get("viewBox").strip())]
    ratio=vb[2]/vb[3]
    sw=max(sizes)+32;sh=max(sizes)+44
    sheet=Image.new("RGB",(sw*len(sizes),sh*len(backgrounds)),"#d2d5d6")
    draw=ImageDraw.Draw(sheet)
    used=[]
    # Render each distinct size once as a transparent PNG, then composite.
    # This avoids installing CairoSVG when an installed browser is available.
    with tempfile.TemporaryDirectory(prefix="svg-review-") as temp:
        for i,s in enumerate(sizes):
            w,h=fitted_size(ratio,s)
            temp_png=Path(temp)/f"proof-{s}.png"
            engine,actual_w,actual_h,_=renderer.render(svg,temp_png,w,h,backend)
            if (actual_w,actual_h)!=(w,h):raise ValueError("Renderer size mismatch")
            if engine not in used:used.append(engine)
            with Image.open(temp_png) as source:art=source.convert("RGBA")
            if art.size!=(w,h):raise ValueError("Unexpected rendered pixel dimensions")
            for j,bg in enumerate(backgrounds):
                tile=Image.new("RGBA",(sw-8,sh-28),BACKGROUNDS[bg])
                tile.alpha_composite(art,((tile.width-art.width)//2,(tile.height-art.height)//2))
                x,y=i*sw,j*sh
                sheet.paste(tile.convert("RGB"),(x+4,y+24))
                draw.text((x+8,y+6),f"{w}x{h} / {bg}",fill="#14212a")
    output.parent.mkdir(parents=True,exist_ok=True)
    sheet.save(output)
    return used,warnings

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("svg",type=Path);p.add_argument("output",type=Path)
    p.add_argument("--sizes",type=int,nargs="+",default=[16,24,48,256])
    p.add_argument("--backgrounds",nargs="+",choices=sorted(BACKGROUNDS),default=["white","dark"])
    p.add_argument("--backend",choices=BACKENDS,default="auto")
    a=p.parse_args()
    try:
        engines,warnings=create_sheet(a.svg,a.output,a.sizes,a.backgrounds,a.backend)
    except (ImportError,OSError,ValueError) as exc:p.error(str(exc))
    print(f"Saved {a.output} via {', '.join(engines)}. Inspect at 100% image zoom for actual-size readability.")
    for w in warnings:print("Review:",w)
if __name__=="__main__":main()
