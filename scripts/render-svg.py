#!/usr/bin/env python3
"""Render trusted local static SVG to a PNG at explicit size. No automatic installs."""
import argparse,base64,importlib.util,re,xml.etree.ElementTree as ET
from pathlib import Path
def load_linter():
    spec=importlib.util.spec_from_file_location("validator",Path(__file__).with_name("validate-svg.py"))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
def size(svg,width=None,height=None):
    vb=[float(x) for x in re.split(r"[\s,]+",ET.fromstring(svg).get("viewBox","").strip())]
    if width is None and height is None:width=round(vb[2]);height=round(vb[3])
    elif width is None:width=max(1,round(height*vb[2]/vb[3]))
    elif height is None:height=max(1,round(width*vb[3]/vb[2]))
    if not 1<=width<=8192 or not 1<=height<=8192 or width*height>32000000:raise ValueError("Render dimensions outside safe range")
    return width,height
def render(path,out,width=None,height=None,backend="auto",background=None):
    path,out=Path(path),Path(out)
    if out.exists() or out.suffix.lower()!=".png":raise ValueError("Use new .png path")
    errs,warns=load_linter().lint(path,"pure")
    if errs:raise ValueError("SVG preflight: "+"; ".join(errs))
    data=path.read_bytes();w,h=size(data,width,height)
    failures=[]
    if backend in ("auto","browser"):
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                browser=p.chromium.launch(headless=True)
                try:
                    page=browser.new_page(viewport={"width":w,"height":h},device_scale_factor=1)
                    page.route("**/*",lambda route:route.abort())
                    url="data:image/svg+xml;base64,"+base64.b64encode(data).decode("ascii")
                    bg=background or "transparent"
                    page.set_content(f'<html><body style="margin:0;background:{bg};overflow:hidden"><img id="art" src="{url}" style="display:block;width:{w}px;height:{h}px;object-fit:contain"></body></html>')
                    page.locator("#art").evaluate("(el)=>el.decode()")
                    page.screenshot(path=str(out),omit_background=background is None)
                finally:browser.close()
            return "browser",w,h,warns
        except Exception as e:
            failures.append("Browser: "+str(e).splitlines()[0])
            if backend=="browser":raise ValueError(failures[-1]) from e
    if backend in ("auto","cairo"):
        try:
            import cairosvg
            cairosvg.svg2png(bytestring=data,write_to=str(out),output_width=w,output_height=h,background_color=background,unsafe=False)
            return "cairo",w,h,warns
        except Exception as e:failures.append("Cairo: "+str(e).splitlines()[0])
    raise ValueError("No renderer available: "+"; ".join(failures)+". Use a verified installed renderer; no packages installed.")
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("svg",type=Path);p.add_argument("out",type=Path)
    p.add_argument("--width",type=int);p.add_argument("--height",type=int);p.add_argument("--backend",choices=["auto","browser","cairo"],default="auto");p.add_argument("--background",choices=["white","black","gray"]);a=p.parse_args()
    try:
        a.out.parent.mkdir(parents=True,exist_ok=True)
        b,w,h,warnings=render(a.svg,a.out,a.width,a.height,a.backend,a.background)
        print(f"Rendered {w}x{h} via {b}: {a.out}. Inspect actual image.")
        for note in warnings:print("Review:",note)
    except (ValueError,OSError) as e:p.error(str(e))
if __name__=="__main__":main()
