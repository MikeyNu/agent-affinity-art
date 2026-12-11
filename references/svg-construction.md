# SVG production, layering and interoperability

## Choose the appropriate construction method

1. Direct authoring of SVG is the default for bespoke art: use a stable canvas and named groups, controlled path commands, shared coordinate values and selective detail. Keep a build script when repeating or calculating many components.
2. Use [svg_geometry.py](../scripts/svg_geometry.py) to calculate coordinates, tangent handles, arcs, fits, bounds, projection, offsets or contrast. These are helpers, not a generator of professional artwork from text.
3. Use [compile-stage.py](../scripts/compile-stage.py) to turn a deliberately authored JSON plan into an SVG stage. It supports nested semantic groups, explicit geometry, primitives, smooth-point and arc/ribbon recipes, palettes and named definitions. It is intentionally limited. For nuanced gradients, complicated paths or typography, author arbitrary safe static SVG directly. Never flatten into bitmap to work around schema limitations.

## Markup and visual craft

Root: xmlns="http://www.w3.org/2000/svg", viewBox="0 0 W H", dimensions if required, title/desc as appropriate. Draw in logical user units, not physical output pixel count. Shapes draw in document order (later elements cover earlier); group by semantic part rather than visual effect. Store reference/guide layers in separate work SVGs, not hidden raster in final. Use unique stable IDs, prefix IDs per asset when embedding multiple inline. Avoid duplicate gradients/group IDs. Use XML escaping for text. Keep title and live text editable; outline a separate copy using actual licensed font files and verified shaping tools if necessary. Browser SVG text baseline is y coordinate; measure getBBox/getComputedTextLength in actual renderer when appropriate. Font family lists may fall back; choose installed/target fonts and visually inspect. Do not embed fonts from your environment. UI SVG is static artwork, not a substitute for semantic HTML/accessible controls.

| Element | Best use |
|---|---|
| rect/circle/ellipse | true geometric primitives and blockouts; keep parameters editable |
| path M/L/H/V/Q/T/C/S/A/Z | expressive contours, deliberate curves and compound shapes |
| g transform | local subject/frame, placement/rotation/scale, reusable components |
| defs, use/symbol | local reusable geometry and paint; ensure IDs unique across embed |
| clipPath | geometric crop, clipped shading or texture; userSpaceOnUse unless intentionally normalized |
| mask | graded opacity, not a geometric hole; inspect compatibility |
| linearGradient/radialGradient | meaningful material/light/colour progression |
| pattern | repeated vector motifs; check tile continuity and units |
| stroke | uniform outline/ink guides; cap/join/miter and scale matter |

Open paths default fill as if closed; specify fill="none" for linework. Close fills with Z intentionally. M moves, L line, C cubic, Q quadratic, A elliptical arc, Z closes; S/T shorthand has specific reflected-control rules; lower case relative. Use absolute commands for reviewable coordinate plans. Prefer true circles and arc primitives, not excessive points. Corners may be sharp; smooth joins require meaningful tangent continuity. Use evenodd compound path or real geometry for holes. Never rely on background-painted holes. Recreate surfaces with shared boundary IDs or clip shapes. Choose clipPathUnits/gradientUnits explicitly; objectBoundingBox scales to per-object bounds. Opacity on group vs per element differs in overlaps. Avoid heavy filters, remote links, DTDs, script, foreignObject, base64 bitmaps, external styles or font downloads. Strict vector output has no raster content. Static gradients are SVG paint servers and remain editable.

## JSON plan schema (optional)

See [leaf](../assets/leaf-stage-plan.json) and [geometry lab](../assets/geometry-lab-plan.json). Top-level width, height (positive logical units), optional title, palette name-to-colour, optional defs list, stages mapping stage key to object list. Each item requires unique name per stage; optional id (otherwise derived with stage prefix); type defaults to path. Path has paths (array of subpaths, each commands arrays), or exactly one recipe. Supported absolute commands M L H V C S Q T A Z with valid arity; each subpath begins M, filled subpaths end Z. For multiple subpaths use fill_rule evenodd/nonzero. Primitive types rect/circle/ellipse/line/polygon/polyline, text, group; group children recursively. Optional fill, stroke, stroke_width, linecap, linejoin, opacity, clip and transform (six-number SVG matrix). Paint is palette key, literal #hex or named simple colour, currentColor, none or local url(#id). Definitions type linearGradient/radialGradient with id, coordinates, stops list [offset,color,opacity?]; clipPath with children. For clipping, use an explicit ID or set a group's clip_to to the ID of its direct, closed filled silhouette child. The compiler clones only the exact geometry, transform and fill rule into a local clipPath. This is preferable to re-entering the same coordinates and accidentally letting shadows spill outside their base. Keep base and overlay geometry in the same group-local coordinate frame. Explicit clipPath definitions require direct unclipped silhouette shapes. All definitions are local; compiler checks paint targets are gradients and clip targets are clipPaths. Use --id-prefix unique-asset-name when compiling files intended for inline embedding together; the compiler prefixes IDs and its supported local URL references. Directly authored SVG with CSS/use requires separate careful reference rewriting. Compiler fails on unknown fields/unsafe URLs and duplicate/unresolved IDs. Text supports x,y,value,font_family,font_size,font_weight,text_anchor. See code and tests for exact allowed fields.

Recipe examples:
- {"kind":"smooth","points":[[10,90],[30,25],[70,15],[95,50]],"closed":true,"corners":[0],"tension":0.85}
- {"kind":"arc","center":[120,80],"radii":[50,30],"start":-30,"sweep":240,"rotation":15}
- {"kind":"ribbon","cubic":[[10,70],[35,10],[65,130],[90,40]],"widths":[0,12,18,0],"samples":24}
- {"kind":"ellipse","center":[40,50],"radii":[28,20],"rotation":15}

Arc recipe is open by default; for filled sectors author explicit path closure. Ribbons approximate offsets and may fail high curvature/intersection checks; use a simpler or manually sculpted path when needed. For an individual shape, calculate it using the math module and paste chosen coordinates in your own SVG, rather than storing excessively complex JSON.

Commands:
    python scripts/compile-stage.py assets/geometry-lab-plan.json geometry work/v001
    python scripts/validate-svg.py work/v001/geometry.svg
    python scripts/render-svg.py work/v001/geometry.svg review/geometry.png --width 960
    python scripts/review-sheet.py work/v001/geometry.svg review/sizes.png --sizes 24 96 384

## Render and revise

Use [render-svg.py](../scripts/render-svg.py) with CairoSVG or Playwright Chromium if installed. Review sheets use the same backend and Pillow: pass --backend browser on systems without CairoSVG. Each size is rendered once at exact pixel dimensions before compositing on the selected backgrounds. No install automatically. Use the actual target renderer when browser differences matter. Renderer accepts trusted local static SVG only; linter is not a security sanitizer. For desktop browser or CLI tool, inspect actual screenshot; use a separate clean profile and do not send keystrokes to unrelated apps. Render full scene, cropped joints, silhouette, target sizes, dark/light and same-scale references. Avoid screenshot artifacts in SVG source. For images with text, ensure target fonts and glyph widths are correct. No renderer or image-inspection capability means no professional acceptance. The optional [review-pack.py](../scripts/review-pack.py) prepares blind comparison images and a separate private mapping for a fresh reviewer. Do not show the key to reviewer. Keep all private sources and review material in authorized job folders.
