# SVG-first art production loop

The author makes design decisions; math implements those decisions. Draw in local coordinate frames and compose them into the final canvas. Work in a new job folder, with sequential checkpoints. Use actual images at each gate.

## 0. Brief and calibration
Record intended use, target renderer (browser, print pipeline, design system), viewBox and output dimensions, minimum size, style, rights, colour roles, must-keep/forbidden features. Three professional quality references that match task and scale, actually viewed, separate from the subject photo. If user has an approved layout or exact art, fidelity outranks stylistic novelty. Write a one-sentence creative premise plus visible shape/line/colour/detail rules. Select references with visible poses and topology; avoid over-abstract examples when likeness matters.

## 1. Design hypotheses
Create 3 thumbnails for substantial original work, using only big masses, 2+ for an original tiny icon. Vary concept, framing, negative space, direction, proportion, not merely colour. If exact recreation or scoped repair, use original composition as the anchor. Render and choose using side-by-side comparison; do not advance weak concepts. Keep original draft references separate from final SVG. For UI define columns, rows, gaps, text boxes and crop boundaries with actual coordinates.

## 2. Gesture, blockout and proportion
Set a common local frame per subject (e.g. 0..1000); choose anchor positions using fractions or measured landmarks. Use line of action, torso/skull/pelvis masses, contact points, and opposing axes. For objects choose projection and shared edge endpoints. Use bounding rectangles, circles, ellipses, wedges and guides; their job is construction not final style. Use normalized crop mapping when studying supplied images. Draw through overlaps in separate guide files. Record expected bounding rectangles, axes and crucial landmarks; check visually against brief or registered reference.

## 3. Silhouette
Mark actual contour events: extrema, cusp, inflection, attachment, occlusion, negative spaces. Use a closed filled path, with line segments where straight and deliberate curves where smooth. Convert an ellipse only if silhouette needs change. Use local coordinate math and tangent continuity; smooth only surfaces meant to be smooth. A silhouette should read at intended scale, with believable proportions and deliberate shape design. A recognizable generic teardrop, awkward joint or repeated circle hair mass is a fail. Render monochrome and reference overlay. Revise actual control geometry, not just colours.

## 4. Internal geometry
Build named groups far-to-near: background, large surfaces, articulated components, shadow and light zones, ink, details. Use shared boundary coordinates or clip shapes to avoid seams and overflow. Keep closed paths for shapes, open strokes for linework. For holes use compound paths with explicit fill-rule and test fill. Reuse components via namespaced local IDs and local transforms; vary authored geometry where repeated motifs would look mechanical. Keep reusable mathematical functions or a structured plan. Use direct authored cubic data when nuanced contours need artist control; use computed arcs, transforms, ribbons or fitted curves for precise tasks. Never use random bumps as style.

## 5. Value, colour and finish
Make a three-value study before saturated accents. Choose a common light direction; create local shadow families that describe volume and material. Use gradients with meaningful coordinates; align gradients in user space when light should continue over parts. Use fewer, purposeful details at the focus. Inspect gesture/face/hand-object contact, line pressure, natural taper, shared edge transitions, overlaps and optical weight. For UI measure real text bounds in destination browser; use spacing grid and explicit clip. Test card label readability, typeface and font fallback. Build character as coherent art, not a pile of primitives.

## 6. Feedback and revision
Render actual SVG at clean background/target size, inspect zoomed regions, grayscale or silhouette where relevant. Compare to benchmark artwork at matched scale. Log specific observed flaw, root cause, earliest stage to change, proposed repair and actual before/after. Do not advance if structural weakness remains. Minimum one deliberate comparison revision for new art. Rebuild concept or contour when local edits do not improve two revisions. Preserve accepted areas and do not overwrite sources. If user rejects it, that version is rejected. No self-score overrides a visual gap.

## 7. Delivery
Run structural linter and target renderer. Check viewport mapping, font substitution, clipping, local references, duplicate IDs and scaled appearance. Retain editable SVG and its build program/plan; optional outline copy only with licensed font tooling. For sets use unique file names and per-file viewBox; test embedding together with unique prefix. For exact repair compare unchanged regions via aligned renders and landmarks; document intended differences. Save actual-size proof, isolated render, reference comparison, critique log and job record with SHA-256. Accepted requires independent visual review or explicit user approval; never infer approval from pass counts. Deliver partial with unresolved defects if required.
