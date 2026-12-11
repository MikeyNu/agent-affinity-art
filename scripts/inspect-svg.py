#!/usr/bin/env python3
"""Make native-size proofs and named, genuinely rerendered vector detail crops.

Example: inspect-svg.py art.svg review/v004 --sizes 96 240 640 --zoom 4
         --region stage 170 240 180 80 --compare previous.svg
Regions use SVG viewBox coordinates. Both versions use the exact same crop.
Source files remain unchanged. Nothing is marked visually inspected or approved.
"""
import argparse
import hashlib
import importlib.util
import io
import json
import math
import re
import tempfile
from pathlib import Path
import xml.etree.ElementTree as ET
from svg_render import Renderer, BACKENDS, pixel_size

LABEL = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]{0,59}$")
LENGTH = re.compile(r"^\s*([+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)\s*(px|in|cm|mm|q|pt|pc)?\s*$", re.I)
PIXELS_PER_UNIT = {"": 1, "px": 1, "in": 96, "cm": 96/2.54, "mm": 96/25.4, "q": 96/101.6, "pt": 96/72, "pc": 16}


def viewbox(data):
    values = [float(x) for x in re.split(r"[\s,]+", ET.fromstring(data).get("viewBox", "").strip())]
    if len(values) != 4 or not all(math.isfinite(x) for x in values) or min(values[2:]) <= 0:
        raise ValueError("A finite positive viewBox is required")
    return values


def fit(box, edge):
    scale = edge / max(box[2:])
    return max(1, round(box[2] * scale)), max(1, round(box[3] * scale))


def check_viewport(data, box):
    """Reject letterboxed or context-dependent mappings before naming crops."""
    root = ET.fromstring(data)
    css = [root.get("style", "")] + [(node.text or "") for node in root.iter() if node.tag.rsplit("}",1)[-1] == "style"]
    if any(re.search(r"(?<![\w-])(?:width|height|min-width|max-width|min-height|max-height|aspect-ratio|box-sizing|padding(?:-[a-z]+)?|border(?:-[a-z]+)?)\s*:", value, re.I) for value in css):
        raise ValueError("CSS viewport sizing is unresolved; named inspection needs a separately resolved proof source")
    dimensions = [root.get("width"), root.get("height")]
    if dimensions == [None, None]:
        return
    matches = [LENGTH.fullmatch(value or "") for value in dimensions]
    if not all(matches):
        raise ValueError("Named inspection needs both absolute root width/height or neither; relative or incomplete dimensions need a separately resolved proof source")
    pixels = [float(match[1]) * PIXELS_PER_UNIT[(match[2] or "").lower()] for match in matches]
    if not all(math.isfinite(value) and value > 0 for value in pixels):
        raise ValueError("Root viewport dimensions must be finite and positive")
    if not math.isclose(pixels[0]/pixels[1], box[2]/box[3], rel_tol=1e-6, abs_tol=1e-9):
        raise ValueError("Root width/height and viewBox have different aspect ratios; named crops would be misregistered. Use a separately registered proof source; the original is unchanged")


def region_box(region, box):
    if len(region) != 5 or not LABEL.fullmatch(str(region[0])):
        raise ValueError("Region needs a unique label and x y width height")
    values = [float(x) for x in region[1:]]
    if not all(math.isfinite(x) for x in values) or min(values[2:]) <= 0:
        raise ValueError("Region dimensions must be finite and positive")
    x, y, w, h = values
    bx, by, bw, bh = box
    if x < bx or y < by or x + w > bx + bw + 1e-9 or y + h > by + bh + 1e-9:
        raise ValueError("Region falls outside the SVG viewBox")
    return values


def crop_pixels(region, box, width, height):
    x, y, w, h = region
    bx, by, bw, bh = box
    result = (max(0, math.floor((x-bx)*width/bw)), max(0, math.floor((y-by)*height/bh)), min(width, math.ceil((x+w-bx)*width/bw)), min(height, math.ceil((y+h-by)*height/bh)))
    if result[2] <= result[0] or result[3] <= result[1]:
        raise ValueError("Region is smaller than one rendered pixel")
    return result


def sha(data):
    return hashlib.sha256(data).hexdigest()


def inspect(svg, output, compare=None, sizes=(96, 240, 640), zoom=4, regions=(), backend="auto"):
    svg, output = Path(svg).resolve(), Path(output).resolve()
    if output.exists():
        raise ValueError("Use a new output directory; previous evidence is preserved")
    if not sizes or len(sizes) > 6 or len(set(sizes)) != len(sizes) or any(type(s) is not int or not 8 <= s <= 1024 for s in sizes):
        raise ValueError("Use up to six distinct sizes from 8 to 1024 pixels")
    if type(zoom) is not int or not 2 <= zoom <= 8:
        raise ValueError("Use an integer detail zoom from 2 to 8")
    if len(regions) > 8 or len({r[0] for r in regions}) != len(regions):
        raise ValueError("Use at most eight distinctly named regions")
    spec = importlib.util.spec_from_file_location("svg_validator", Path(__file__).with_name("validate-svg.py"))
    validator = importlib.util.module_from_spec(spec); spec.loader.exec_module(validator)
    sources = [("candidate", svg)] if compare is None else [("before", Path(compare).resolve()), ("after", svg)]
    items = []
    for role, path in sources:
        errors, warnings = validator.lint(path, "pure")
        if errors:
            raise ValueError("SVG preflight " + path.name + ": " + "; ".join(errors))
        data = path.read_bytes()
        box = viewbox(data)
        check_viewport(data, box)
        items.append({"role": role, "path": str(path), "data": data, "viewbox": box, "sha256": sha(data), "warnings": warnings})
    box = items[0]["viewbox"]
    if any(item["viewbox"] != box for item in items):
        raise ValueError("Aligned comparison requires identical viewBoxes; register versions first")
    from PIL import Image, ImageDraw
    resampling = getattr(Image, "Resampling", Image)
    named = [(r[0], region_box(r, box)) for r in regions]
    base_w, base_h = fit(box, max(sizes))
    zoom_w, zoom_h = pixel_size(base_w * zoom, base_h * zoom)
    output.parent.mkdir(parents=True, exist_ok=True)
    # Atomic directory publication prevents an interrupted proof looking complete.
    with tempfile.TemporaryDirectory(prefix=".svg-inspect-", dir=output.parent) as temp:
        stage = Path(temp)
        manifest = {"status": "not-reviewed", "actual_images_viewed": False, "sizes": list(sizes), "zoom": zoom, "region_units": "SVG viewBox", "sources": [], "regions": [], "note": "Details are cropped from a fresh high-resolution render of the unchanged SVG, never an enlarged low-resolution PNG. Scale proofs are separate renders. A tool result is not a visual review. Open individual PNGs at 100% for exact pixels."}
        comparison_rows = []
        with Renderer(backend) as renderer:
            manifest.update(backend=renderer.backend, renderer_version=renderer.version, fallback_reasons=renderer.failures)
            for item in items:
                role = item["role"]
                proofs = []
                for edge in sizes:
                    w, h = fit(box, edge)
                    data = renderer.render(item["data"], w, h)
                    name = role + f"-{w}x{h}.png"
                    (stage/name).write_bytes(data)
                    proofs.append({"file": name, "width": w, "height": h, "sha256": sha(data)})
                largest = Image.open(stage/proofs[sizes.index(max(sizes))]["file"]).convert("RGBA")
                overview = Image.new("RGB", largest.size, "white"); overview.paste(largest, mask=largest.getchannel("A"))
                draw = ImageDraw.Draw(overview)
                for number, (label, reg) in enumerate(named, 1):
                    pixels = crop_pixels(reg, box, base_w, base_h)
                    draw.rectangle(pixels, outline="#d14035", width=2)
                    draw.text((pixels[0]+3, pixels[1]+3), f"{number}: {label}", fill="#9b231c")
                overview.save(stage/(role+"-regions.png"))
                row = [overview]
                if named:
                    large = Image.open(io.BytesIO(renderer.render(item["data"], zoom_w, zoom_h))).convert("RGBA")
                    for number, (label, reg) in enumerate(named, 1):
                        pixels = crop_pixels(reg, box, zoom_w, zoom_h)
                        crop = large.crop(pixels)
                        name = role + f"-detail-{number:02d}-{label}.png"
                        crop.save(stage/name)
                        manifest["regions"].append({"source_role": role, "label": label, "viewbox_region": reg, "full_render_pixels": [zoom_w,zoom_h], "crop_pixels": list(pixels), "file": name, "sha256": sha((stage/name).read_bytes())})
                        row.append(crop)
                comparison_rows.append((role,row))
                manifest["sources"].append({k:item[k] for k in ("role","path","viewbox","sha256","warnings")}|{"proofs":proofs})
        # This navigational sheet fits details; the original-resolution crops remain separate.
        cell_w, cell_h = 520, 420
        sheet = Image.new("RGB", (cell_w*len(items), cell_h*(1+len(named))), "#e4e7e8")
        draw = ImageDraw.Draw(sheet)
        for col, (role,row) in enumerate(comparison_rows):
            for row_index, original in enumerate(row):
                panel = original.copy(); panel.thumbnail((cell_w-24,cell_h-54),resampling.LANCZOS)
                x,y=col*cell_w,row_index*cell_h
                title = "Whole / crop locations" if row_index==0 else named[row_index-1][0]+f" / {zoom}x source render, fitted here"
                draw.text((x+12,y+8),role+": "+title,fill="#1c3038")
                if panel.mode=="RGBA":
                    white=Image.new("RGBA",panel.size,"white");white.alpha_composite(panel);panel=white.convert("RGB")
                sheet.paste(panel,(x+(cell_w-panel.width)//2,y+40+(cell_h-54-panel.height)//2))
        sheet.save(stage/"inspection-sheet.png")
        manifest["inspection_sheet_sha256"]=sha((stage/"inspection-sheet.png").read_bytes())
        (stage/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
        if output.exists():raise ValueError("Output was created by another process; no overwrite")
        stage.rename(output)
    return output/"inspection-sheet.png"


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("svg",type=Path);p.add_argument("output",type=Path)
    p.add_argument("--compare",type=Path);p.add_argument("--sizes",nargs="+",type=int,default=[96,240,640])
    p.add_argument("--zoom",type=int,choices=range(2,9),default=4,help="Detail render multiplier, 2 through 8 (default: 4)");p.add_argument("--region",action="append",nargs=5,default=[],metavar=("LABEL","X","Y","W","H"))
    p.add_argument("--backend",choices=BACKENDS,default="auto")
    a=p.parse_args()
    try:
        sheet = inspect(a.svg,a.output,a.compare,a.sizes,a.zoom,a.region,a.backend)
        manifest_path = sheet.parent / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        # Emit authoritative paths so callers never have to guess candidate/after.
        print(json.dumps({
            "status": "not-reviewed",
            "inspection_sheet": str(sheet),
            "manifest": str(manifest_path),
            "proofs": [{"role": source["role"], "file": str(sheet.parent/proof["file"]), "width": proof["width"], "height": proof["height"]} for source in manifest["sources"] for proof in source["proofs"]],
            "details": [{"role": region["source_role"], "label": region["label"], "file": str(sheet.parent/region["file"])} for region in manifest["regions"]]
        }, indent=2))
    except (OSError,ImportError,ValueError,TypeError) as exc:p.error(str(exc))

if __name__=="__main__":main()
