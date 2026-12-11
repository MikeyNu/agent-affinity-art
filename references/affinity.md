# Affinity operations: native vector production

Target: Affinity by Canva, Vector Studio. The current product unifies vector/pixel/layout; older Designer V2 uses personas and .afdesign rather than .af. Discover installed version and actual controls. Official shortcuts are defaults, not guaranteed on a customized workstation. The observed installed build during development was 3.3.3.5004; do not hardcode this into future tasks.

## Tool recipes (Windows defaults; verify tooltips)

| Need | Tool/operation | How to use effectively |
|---|---|---|
| Placement, align, scale | Move (V), Transform, alignment/snapping | Enter known bounds/rotation numerically; group meaningful parts; verify origin and scale stroke setting. |
| Primitives | Shape tools (U cycles) | Start rectangles, ellipses, rounded shapes, triangles/wedges. Keep live geometry until custom outline is needed. |
| Custom closed shapes | Pen (P) | Click corner, drag tangent for smooth anchors. Use preview/rubber band if present. Close at first anchor for fills; leave intended stroke open. |
| Edit curves | Node (A) | Select curve, drag nodes/handles or segments; convert corner/smooth deliberately; remove redundant nodes only after comparing. Convert primitive to curves on a duplicate when needed. |
| Hand-drawn paths | Pencil (N), Sculpt | Draw intentional long curves. Rope/window stabilization for smoothness; adjust geometry with Node, then stroke width. |
| Stroke hierarchy | Stroke panel, Stroke Width (L) | Set width, cap, join, alignment and taper/width profile if supported. Use filled outline copies when variable strokes fail export. |
| Combine/split | Geometry boolean or Shape Builder (S) | Add/union for masses, subtract holes (check stacking), intersect for clipping regions; preserve source duplicates. Inspect holes and joins. |
| Corners/offsets | Corner (C), Contour (O) | Apply meaningful radius or offset; verify self-intersections at tight corners. |
| Fill/light | Fill (G), colour/swatch panels | Apply solid or gradient to correct fill vs stroke target; set exact palette values and gradient endpoints. |
| Region fills | Vector Flood Fill (R) | Useful for bounded linework; inspect gaps and whether shapes remain editable. |
| Clipping/masking | Layers panel | Drag a child into parent name drop zone for clipping, not mask thumbnail; check resulting hierarchy and edges. |
| Brush/texture | Path Brush (B), Pixel Studio if allowed | Confirm whether brush embeds raster. Strict vector uses filled tapered curves/hatching, not bitmap brush or effects. |
| View / zoom | H / Z | Inspect whole art, target size and high zoom; deselect and hide guides before proofs. |

Layers panel: Window > General > Layers on current desktop product. Use semantic groups; nest shade shapes inside parent. When building compound paths, confirm winding/fill rule; when holes disappear check direction or boolean result rather than painting fake background-coloured holes. Use alignment/distribution for mechanical structures; turn off snapping when sculpting organic curves if needed, then restore original state. Keep construction and reference groups hidden for export. Pixel grid can help tiny icons but should not distort curves.

## Native scripting: beta, version-aware

Official documentation: https://sdk.affinity.studio/ (select matching version), https://www.affinity.studio/help/scripting-in-affinity/, https://www.affinity.studio/help/scripting-examples/, https://www.affinity.studio/help/running-scripts/.

Affinity's JavaScript runs inside the application (not Node.js, Python, or PowerShell). CommonJS is default. Document.current refers to the live active document. Use a disposable document first. Structural edits use the documented command builders and executeCommand, so changes are undoable. Validate current doc and selection; compose small semantic edits, inspect results, then save. API spelling is often British. Consult the SDK for exact constructors, arguments, coordinate spaces and version support. Do not invent methods like createPathFromSVG, headless export flags or private endpoints. Use the documented crop marks tutorial for node creation; divide length/path effects tutorials for curve manipulation; strokes weight tutorial for stroke attributes. Only use methods actually found in matching docs.

Run [smoke script](../scripts/affinity-smoke.js) via the visible Script Editor in a blank RGB 256 x 256 px scratch document, no selection. It should add a named layer with an ellipse and line; verify their editability and single Undo, then discard. It is a documented-API example, not proof that your build can run it. If disabled, request authorization or choose the GUI route; do not enable networking, dynamic evaluation, unrestricted file access, or AI credits. The script uses no filesystem, network or Canva AI features. On failure inspect Log Console and actual SDK. Affinity's officially documented AI connector currently supports Claude; do not claim it is a ChatGPT integration. If another native Affinity connector is genuinely discoverable and authorized, use its returned schema. No guessing localhost ports or private RPC.

## Intermediate vector exchange, when needed

A complex curve may be easier to calculate outside the GUI. Write a stage-specific SVG with explicit viewBox, named groups, deliberate few-node cubic paths, correct colours and documented landmarks. Render and inspect intermediate, then open (not flatten/place as bitmap) in Affinity. Use File > Open for SVG, inspect layer structure and node editability, save as native. Create/modify meaningful geometry, shape edges, hierarchy, palette/linework in Affinity through GUI or script. Use exported preview as feedback. For further exchange, import only new layer/part or create a new version, avoiding replacing approved native edits. Record what was imported and what was edited natively.

## Export and interoperability

Use File > Export or Quick Export in the visible version; use Slice Studio for many independent assets. For SVG set export area precisely (artboard/selection as appropriate), enable viewBox, choose sufficient decimal precision (start 3-4, test tiny shapes and large coordinates), and decide live text vs text curves. For pure vector choose Rasterize: Nothing if offered, then inspect for missing unsupported content. This option may omit unsupported elements, so replace them with exportable geometry instead of accepting mismatch. Unsupported-property rasterization is only allowed in a disclosed hybrid job. Keep editable original prior to expanding variable strokes or flattening transforms on a copy. Test in independent renderer and re-open in Affinity; check clip paths, gradient transforms, fill rules, caps/joins, text, stroke widths and transparency. Do not assume preset names across releases.

## Reference placement and selective contour construction

Read [tracing guide](tracing.md) for the staged approach. Use File > Place, locked reference layer and reduced opacity, separate construction/vector groups; toggle reference visibility before export. Inspect Pen/Node curve energy if available, retain genuine corners and remove only redundant points. Image Trace is version-dependent and not the default for original stylized artwork. For editable scripted curves, see [native workbench](native-construction.md).
