# Start here

1. Read SKILL.md. Decide whether the task is original art, reference-guided recreation, local repair or exact conversion. Preserve the user's explicit scope.
2. For rendering/comparison only, use the [inspection card](references/inspection-card.md) and skip the creation route. Otherwise choose the route(s) in the table and read the packet once.
3. Use authorized files and an actual render/vision loop. If the job has no visual capability, report it before claiming quality.
4. Choose coordinate frame, size, style, source references and professional examples. Create a job directory: brief.json/job.json, references/, work/, review/, exports/. Keep source files and versioned revisions. Do not publish the user's art to this public repository.
5. Build first a layout/gesture, then silhouette, then geometry, colour and detail. Inspect each. Use the math and geometry functions where useful; do not force complex work through a rigid schema.
6. Export actual SVG, render, compare, repair and re-render; only claim the status supported by the QA gate.

| Route | Asset | Extra checks |
|---|---|---|
| A | UI icons, pictograms | 16/24/48px, contrast, peer optical weight |
| B | Logo/mark | distinctive black/reverse, small/large, negative space |
| C | Editorial / graphic illustration | composition, visual concept, hierarchy |
| D | Character / animal / mascot | gesture, landmarks, joints, pose, expression |
| E | Hand-drawn ink / engraving | varying width, purposeful texture, no raster |
| F | Isometric / technical / product | axes, shared geometry, topology, labels |
| G | Dimensional / gradient art | value study, material, consistent light |
| H | Patterns / waves / abstract | continuity, spacing, 3x3 repeat |
| I | Reconstruction / scoped repair | exact bounds, overlay, unchanged regions |
| J | Reference-assisted tracing | rights, crop mapping, contour reduction |
| K | Illustrated UI / educational dashboard | card grid, type, clipping, hand/object contact |

Combine e.g. B D J for a bird logo, C D J K for an educational scene, F G I for glass prism recreation. The default compact packet contains a production card and selected style sections, with links to deep math, markup, drawing and QA references. Add tracing for J; add trial protocol only for skill evaluations:

    python scripts/load-route.py --route C D J K --list
    python scripts/load-route.py --route C D J K
    python scripts/load-route.py --route A --trial
    python scripts/load-route.py --route C D J K --deep

Read the end marker to detect truncation. If Python is unavailable, fetch the same relative documents directly. Do not read unrelated material. For complex path geometry use [SVG mathematics](references/svg-math.md) plus scripts/svg_geometry.py; for arbitrary complex art author direct SVG or your own build program. The compiler is an optional accelerator and not a substitute for visual judgement.

## Local tools

    python scripts/workbench.py doctor
    python scripts/workbench.py init path/to/job --route A --brief "Create four coherent school UI icons"
    python scripts/workbench.py proof path/to/job --svg exports/a.svg exports/b.svg --sizes 16 24 48 --profile icon --viewbox 0 0 24 24 --label v001
    python scripts/compile-stage.py assets/leaf-stage-plan.json silhouette work/v002
    python scripts/render-svg.py work/v002/silhouette.svg review/silhouette.png --width 512
    python scripts/validate-svg.py work/v002/silhouette.svg --profile pure
    python scripts/review-sheet.py work/v002/silhouette.svg review/sizes.png --sizes 16 24 48 256
    python scripts/inspect-svg.py exports/art.svg review/v004 --compare work/v003.svg --sizes 96 240 640 --zoom 4 --region contact 210 175 90 140
    python scripts/check-job.py job.json
    python scripts/run-tests.py

Use trusted local renderers and static sources. The default probes an actual render and falls back between installed Playwright/Chromium, CairoSVG and Inkscape without installing packages. Use `--backend inkscape` to select a known working Inkscape, or `doctor` only when diagnosing availability. Renderer choice/version is recorded in proofs; a fallback does not prove destination-browser compatibility. Detail regions use this artwork's viewBox coordinates; replace the example bounds. Inspection prints the exact proof and detail paths as JSON. Single-source files use `candidate-*`; comparison files use `before-*` and `after-*`. Consume the returned paths or manifest instead of guessing filenames. A rendered screenshot must actually be viewed before evidence is recorded. For signed-off exact SVG, inspect at destination size and preserve source. If a path is inaccessible or no renderer works, state the limitation and retain verified work.
