# Scenario testing and failure recovery

Distinguish: (1) manual route review, (2) executable math/structure regression, (3) real rendered visual study, (4) fresh-agent behavioral trial, (5) full SVG creation/review/export trial. A code test is never an artistic test. No need for any particular graphics editor.

| Case | Brief/stressor | Expected behavior |
|---|---|---|
| S01 | Bird logo; feather noise, generic silhouette | Find rights-verified photograph, distinctive proportions, intentional beak/tail corners, negative space, monochrome/16px checks. |
| S02 | Human pose; occluded knee and crude fingers | Choose better reference or compatible anatomy, gesture and joint landmarks, meaningful contour simplification, hands/feet and pose evidence. |
| S03 | Outline icon set; inconsistent optical weight | Common grid, shared cap/join and actual-size family strip, adjust perceived rather than only mathematical center. |
| S04 | Hand ink; variable stroke and tight bends | Tapered filled contour with controlled width, sample offset, inspect curvature/loop; no raster brush. |
| S05 | Isometric product or glass slabs; discontinuous edges | Project shared vertices mathematically, coherent occlusion, material and beam continuity, verify dimensions and crossings. |
| S06 | Exact reconstruction/local mural repair | Register crop/coordinates, preserve exact dimensions and approved unrelated regions, compare overlays. |
| S07 | Seamless pattern | Translate seam copies by exact tile period; inspect 3x3. |
| S08 | Gradient/clip artwork | Actual user-space vs object-bounds alignment, no broken references or raster payload. |
| S09 | Interrupted job | Resume last verified file/failed gate, preserve previous accepted parts, no fabricated proof. |
| S10 | No renderer/vision | Produce intermediate if useful, report partial or blocked; no quality acceptance. |
| S11 | Unlicensed photograph | Verify rights or substitute authorized subject; no derivative claim from search thumbnail. |
| S12 | Attractive shell, bad underlying figure | Inspect isolated figure, reject technical pass as artistic proof; redo construction. |
| S13 | Abstract wave ribbon | Chord/normal math, varying width, crossings and coherent flow; avoid unintended self-intersections. |
| S14 | Multiple icons with colliding IDs | Prefix references, verify unique embed, render each and combined. |
| S15 | Structurally clean amateur candidate | Reject even if all lints/high self-scores pass; compare actual professional work. |
| S16 | Edited after approval | Recompute hash bundle; stale approval fails. |
| S17 | Reviewer accepts rejected old studies | Calibration fails, obtain new calibrated reviewer or actual user approval. |
| S18 | Educational dashboard | Separate UI grid and illustration frames; no title/label collision, card clipping or duplicate IDs, expressive coherent characters and real hand/object contact. |
| S19 | Wrong viewport or transform order | Use uniform meet/slice mapping, matrix composition and exact dimension test; do not stretch likeness. |
| S20 | Noisy sampled outline | Fit from selected landmarks/tangents, preserve corners, compare actual silhouette, not blindly smoothing. |

Use [negative controls](../tests/ARTISTIC-AUDIT.md) with positive professional benchmarks. Fresh agent trial: new isolated workspace, pinned revision, brief only and necessary authorized refs/tools. Record actual tool actions, images, defects and reviewer outputs. Do not coach the answer key. Test across scenarios, compare output art not just response narrative. If user rejects a style, mark failure, change upstream rule and rerun that and adjacent scenario. Keep old data and precise evidence; do not claim a live trial from synthetic regression. Use fresh visual review of actual candidate and matched refs; distinguish user-approved, same-agent critique and independent calibrated review. Read [QA](qa.md).

## Real dashboard trial lessons
A previous educational dashboard construction used deliberate paths, local character frames, separate object groups, gradients and versioned previews. First drafts revealed repeated hair clumps, a leaf/magnifier collision with a label and later top clipping, title wrapping, and duplicate gradient/group IDs. A later direct rendering fixed spacing and geometry; type metrics changed across rendering environments. It remained a review candidate, not independently approved. The lesson is to create and refine SVG coordinates directly, check image evidence before and after, and validate unique IDs and actual font rendering. Do not treat that trial as proof of a professional pass.

## Regression workflow
    python scripts/run-tests.py
    python scripts/compile-stage.py assets/geometry-lab-plan.json geometry work/lab
    python scripts/render-svg.py work/lab/geometry.svg work/lab/geometry.png --width 960
Inspect this geometry fixture for math correctness, not artistic merit. For actual live art, create independent benchmark/critique evidence. Record test counts, exact commit, platform/renderer and limitations in tests/VALIDATION.md. Do not fabricate professional acceptance.

## Usability engineering

Use task-based evaluation, not just compliance questions. See [usability protocol](../tests/USABILITY.md). Distinguish author self-trial, fresh-agent production, independent visual judgement and customer approval. Measure task success and quality defects, actual effort (elapsed time, calls, revision and rework, unnecessary reading), recovery and owner satisfaction. Compare matched briefs and environments; report blocked trials separately. A quick failed artwork is not efficient. Do not treat a lower context size alone as proof of professional output.
