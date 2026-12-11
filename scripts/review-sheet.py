#!/usr/bin/env python3
"""Optional independent local renderer: CairoSVG + Pillow; do not use as sole visual proof."""
import argparse
import importlib.util
import io
from pathlib import Path
import xml.etree.ElementTree as ET
import re

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("svg",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--sizes",type=int,nargs="+",default=[16,24,48,256])
    p.add_argument("--backgrounds",nargs="+",choices=["white","dark","gray"],default=["white","dark"])
    a=p.parse_args()
    if not a.sizes or not a.backgrounds or any(s<8 or s>1024 for s in a.sizes) or len(a.sizes)>8 or len(a.backgrounds)>3:
        p.error("Use 1-8 sizes from 8 to 1024 px, up to three backgrounds")
    if a.output.suffix.lower()!=".png" or a.output.exists():
        p.error("Use a new .png output path; no overwrite")
    spec=importlib.util.spec_from_file_location("validator",Path(__file__).with_name("validate-svg.py"))
    v=importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
    errors,warnings=v.lint(a.svg,"pure")
    if errors: p.error("SVG preflight failed: "+"; ".join(errors))
    try:
        import cairosvg
        from PIL import Image, ImageDraw
    except (ImportError,OSError) as exc:
        p.error(f"Optional renderer unavailable: {exc}. Use verified local browser instead.")
    data=a.svg.read_bytes()
    vb=[float(x) for x in re.split(r"[\s,]+",ET.fromstring(data).get("viewBox").strip())]
    ratio=vb[2]/vb[3]
    sw=max(a.sizes)+32; sh=max(a.sizes)+44
    sheet=Image.new("RGB",(sw*len(a.sizes),sh*len(a.backgrounds)),"#d2d5d6")
    draw=ImageDraw.Draw(sheet)
    backgrounds={"white":"#ffffff","dark":"#17212b","gray":"#808080"}
    for j,bg in enumerate(a.backgrounds):
        for i,s in enumerate(a.sizes):
            w=max(1,round(s*min(1,ratio))); h=max(1,round(s*min(1,1/ratio)))
            render=cairosvg.svg2png(bytestring=data,output_width=w,output_height=h,unsafe=False)
            art=Image.open(io.BytesIO(render)).convert("RGBA")
            tile=Image.new("RGBA",(sw-8,sh-28),backgrounds[bg])
            tile.alpha_composite(art,((tile.width-art.width)//2,(tile.height-art.height)//2))
            x,y=i*sw,j*sh
            sheet.paste(tile.convert("RGB"),(x+4,y+24))
            draw.text((x+8,y+6),f"{s}px / {bg}",fill="#14212a")
    sheet.save(a.output)
    print(f"Saved {a.output}. Inspect visually; CairoSVG may differ from target renderer.")
    for w in warnings: print("Review:",w)
if __name__=="__main__": main()
