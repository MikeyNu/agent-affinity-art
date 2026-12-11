#!/usr/bin/env python3
"""Conservative structural lint for local SVG exports; never renders or follows URLs."""
import argparse
import collections
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SVG = "http://www.w3.org/2000/svg"
URL = re.compile(r"url\s*\(\s*['\"]?([^)'\"\s]+)['\"]?\s*\)", re.I)
NUMBER = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$")
GRAPHIC = {"path", "rect", "circle", "ellipse", "polygon", "polyline", "line", "text", "use"}


PATH_NUM=re.compile(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?")
PATH_ARITY={"M":2,"L":2,"H":1,"V":1,"C":6,"S":4,"Q":4,"T":2,"A":7,"Z":0}
def valid_path(d):
    """Check command grammar and finite parameters, not shape topology."""
    n=len(d);i=0;cmd=None;first=True
    def ws():
        nonlocal i
        while i<n and d[i].isspace():i+=1
    def parameter(flag=False,allow_comma=False):
        nonlocal i
        ws()
        if i<n and d[i]==",":
            if not allow_comma:raise ValueError()
            i+=1;ws()
        if flag:
            if i>=n or d[i] not in "01":raise ValueError()
            v=int(d[i]);i+=1;return v
        m=PATH_NUM.match(d,i)
        if not m:raise ValueError()
        i=m.end();v=float(m.group())
        if not math.isfinite(v):raise ValueError()
        return v
    try:
        while True:
            ws()
            if i>=n:return not first
            explicit=d[i].isalpha()
            if explicit:
                cmd=d[i];i+=1
                if cmd.upper() not in PATH_ARITY:return False
                if first and cmd.upper()!="M":return False
                if cmd.upper()=="Z":
                    first=False;cmd=None;continue
            elif cmd is None:return False
            op=cmd.upper();count=PATH_ARITY[op]
            vals=[parameter(op=="A" and j in (3,4),allow_comma=(j>0 or not explicit)) for j in range(count)]
            if op=="A" and min(vals[:2])<0:return False
            first=False
            if op=="M":cmd="L" if cmd.isupper() else "l"
    except (ValueError,OverflowError,KeyError):return False

def local(tag):
    return tag.rsplit("}", 1)[-1]

def lint(path, profile="pure", expected=None):
    errors, warnings = [], []
    try:
        data = Path(path).read_bytes()
        if len(data) > 20_000_000:
            return ["File exceeds 20 MB lint limit"], warnings
        # Reject DTD/entities and non-UTF8 rather than risk expansion or hidden markup.
        raw = data.decode("utf-8-sig")
        if re.search(r"<!\s*(DOCTYPE|ENTITY)|<\?xml-stylesheet", raw, re.I):
            return ["DTD, entities or external stylesheet processing instruction forbidden"], warnings
        root = ET.fromstring(raw)
    except (OSError, UnicodeError, ET.ParseError) as exc:
        return [f"Cannot parse UTF-8 SVG: {exc}"], warnings
    if root.tag != f"{{{SVG}}}svg":
        errors.append("Root must be SVG with the standard namespace")
    vb = re.split(r"[\s,]+", root.get("viewBox", "").strip())
    try:
        if len(vb) != 4 or not all(NUMBER.fullmatch(v) for v in vb):
            raise ValueError
        box = [float(v) for v in vb]
        if not all(math.isfinite(v) for v in box) or min(box[2:]) <= 0:
            raise ValueError
        if expected is not None and any(abs(a-b) > 1e-8 for a,b in zip(box, expected)):
            errors.append(f"viewBox mismatch: {box}, expected {expected}")
    except ValueError:
        errors.append("Missing or invalid four-number positive-size viewBox")
    ids = collections.Counter()
    refs = []
    shapes = 0
    for node in root.iter():
        tag = local(node.tag)
        ident = node.get("id")
        if ident:
            ids[ident] += 1
        if tag in GRAPHIC:
            shapes += 1
        if tag in {"script","foreignObject","animate","animateMotion","animateTransform","set","iframe","object","audio","video","discard"}:
            errors.append(f"Unsafe/nonstatic element <{tag}>")
        if tag in {"image","feImage"} and profile != "hybrid":
            errors.append(f"Raster/image-bearing element <{tag}> in pure vector profile")
        if tag in {"filter","mask","pattern","text"}:
            warnings.append(f"Review <{tag}> for target renderer parity and editability")
        if tag == "path":
            d=node.get("d","")
            if not d.strip():errors.append("Empty path d attribute")
            elif not valid_path(d):errors.append("Malformed path command data")
        if tag == "style":
            # Conservative: CSS escapes, imports and font-face can obscure remote dependencies.
            css = node.text or ""
            if re.search(r"@import|@font-face|\\", css, re.I):
                errors.append("External or escaped CSS dependency not supported")
            refs += URL.findall(css)
        for key, value in node.attrib.items():
            attr = local(key)
            if attr.lower().startswith("on"):
                errors.append(f"Event handler {attr} forbidden")
            if attr in {"href","src"}:
                if value.startswith("#"):
                    refs.append(value)
                elif profile == "hybrid" and tag == "image" and re.match(r"^data:image/(png|jpeg|webp);base64,", value, re.I):
                    warnings.append("Embedded raster permitted by hybrid profile")
                else:
                    errors.append(f"Nonlocal {attr} on <{tag}>")
            if attr == "style" and re.search(r"@import|@font-face|\\", value, re.I):
                errors.append("External or escaped inline CSS dependency not supported")
            refs += URL.findall(value)
    for ident,count in ids.items():
        if count > 1:
            errors.append(f"Duplicate id {ident}")
    for ref in refs:
        if not ref.startswith("#"):
            errors.append(f"Nonlocal URL reference: {ref[:100]}")
        elif ref[1:] not in ids:
            errors.append(f"Unresolved local reference {ref}")
    if not shapes:
        errors.append("No drawable shape elements found")
    if profile == "icon":
        if any(local(n.tag) in {"text","filter","image","feImage"} for n in root.iter()):
            errors.append("Icon profile requires portable geometry, no text/filter/image")
    return list(dict.fromkeys(errors)), list(dict.fromkeys(warnings))

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("svg", type=Path)
    p.add_argument("--profile", choices=["pure","icon","hybrid"], default="pure")
    p.add_argument("--viewbox", type=float, nargs=4, metavar=("X","Y","W","H"))
    args = p.parse_args()
    errors,warnings = lint(args.svg,args.profile,args.viewbox)
    for w in warnings: print("WARN:",w)
    for e in errors: print("FAIL:",e)
    print(f"{'FAIL' if errors else 'PASS'}: {args.svg} ({len(errors)} errors, {len(warnings)} review warnings)")
    return int(bool(errors))
if __name__ == "__main__":
    sys.exit(main())
