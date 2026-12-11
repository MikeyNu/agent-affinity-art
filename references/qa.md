# Quality assurance, iterative critique and export

## Separate technical checks from artistic judgment

Read [professional visual standards](visual-standard.md) before judging art. Inspect comparable, actually viewed professional works and the candidate as an isolated image at matched scale. The owner's rejection of earlier SVGs is a negative control. Do not use those studies as positive quality examples.

## Observe, diagnose, repair

Inspect actual artwork, not just path text. At each checkpoint export a native rendered PNG or inspect the visible Affinity canvas. Review whole composition, silhouette/gray, target size, and zoomed joints/edges. For a set, render alongside adjacent items. Compare same aspect ratio and backgrounds; for reference match, use an aligned reference toggle/overlay and separately inspect at full opacity. Review both Affinity and independent target rendering. Never allow metrics to replace visual judgement.

Use this rubric with the anchored visual-standard scale: 0 broken, 1 amateur/clip-art, 2 recognizable but not professional, 3 credible commercial craft beside matched references, 4 distinctive and resolved. Justify scores using visible evidence and precise comparisons. Self-scores never establish independent approval.

| Dimension | Concrete questions |
|---|---|
| Brief & fidelity | correct subject, dimensions, style, required objects? reference landmarks/spacing correct? |
| Composition | clear hierarchy, framing, balance, figure-ground, negative space? |
| Construction | plausible anatomy/attachment, form/perspective, stable support, flow? |
| Silhouette & geometry | legible, clean contours, no accidental tangents/kinks, intentional corners? |
| Colour & values | contrast, palette roles, consistent lighting/material, readable grayscale? |
| Line/style | stroke family, joins/caps, detail hierarchy, appropriate stylization? |
| Craft & consistency | correct layering, no halos, overlaps, gaps, clipped details, stray marks or artifacts? |
| Production | native editable source, correct SVG structure, target renders and sizes, export matches? |

For non-applicable criteria note why; do not award points. Default acceptance: no blocker or major defect, every applicable dimension >=3, mean >=3.5, required technical checks passed. For strict fidelity, reference landmarks and proportions must meet brief-specific tolerance (record one before comparison). Exact supplied dimensions must match. User's approval/feedback overrides subjective scores. Do not call work client-approved without client approval.

## Defect triage

P0 blocker: wrong content, unusable/corrupt file, missing editable vectors, wrong dimensions, failed export/major reference contradiction.
P1 major: broken proportions, impossible joins, unreadable silhouette at target size, inconsistent light, meaningful collision or severe style mismatch.
P2 minor: locally awkward spacing, overly dense detail, slight handle kink, imperfect accent.
P3 optional preference: alternative style with no defect. Preserve approved work rather than chasing subjective novelty indefinitely.

Fix P0/P1 first at the earliest affected stage. Log precise region, observed flaw, hypothesis, one or more targeted changes. Save version and view before/after at same scale. If worse, revert that change, not accepted unrelated work. Repeat until gates pass or explicitly report the blocking condition.

## SVG preflight and independent renders

Run:
    python scripts/validate-svg.py path/to/final.svg --profile pure
    python scripts/validate-svg.py path/to/icon.svg --profile icon --viewbox 0 0 24 24
    python scripts/test-validate.py

The linter checks XML, root, positive viewBox, duplicate IDs, local link resolution, embedded images and external references, unsafe constructs, basic path presence, and profile restrictions. It cannot prove visual quality, path topology, clipping extent, actual contrast, renderer parity or native editability. Treat warnings as review items, not automatic failures. For multiple files run once per export. Strict vector profile forbids raster images/feImage and warns about filters/masks; inspect effects visually and enforce target compatibility. Verify stroke/shape bounds and transparency in real renderer. For web, verify responsive scaling, CSS inherited colours, SVG IDs do not collide when inlined, and accessibility. Optimize only an exported copy and compare rendered output before/after; do not strip IDs that clips/gradients use.

For an independent local preview, optional:
    python -m pip install cairosvg pillow
    python scripts/review-sheet.py final.svg review.png --sizes 16 24 48 256 --backgrounds white dark
Installation only if user/environment permits. CairoSVG requires Cairo native runtime on some platforms and does not support all SVG features. Use already-installed browser/approved renderer when unavailable or incompatible. Compare in the actual deployment renderer too. Run validator before rendering untrusted SVG; do not load remote references. A native Affinity preview and target renderer are mandatory for claims of production parity.

## Final evidence

Record exact native and export paths, format/dimensions, version, screenshot or PNG proof, validator result, independent render check, score and unresolved defects. Reopen the native file and verify several named editable objects via Nodes/Layers. Reopen export and compare. Pure vector: no image elements/embedded bitmap and no rasterized brush/effect. Verify transparency over dark/light. For icon sets verify stroke/optical weight, consistent viewBox and semantic file names. For print verify profile, bleed, dimensions and requested PDF/EPS requirements. Deliver only clean final outputs, with checkpoint work separate. If any test not run, mark not run and why.

## Additional acceptance evidence

For new art, the visual_review record must identify actually viewed professional examples, the creative premise and observed quality gap comparisons; preserve a clean isolated preview and side-by-side evidence. Bind the review to the final exported SVG (or native output for non-SVG tasks) using SHA-256, and the isolated preview's digest. An unresolved visual gap, generic amateur appearance, or explicit owner rejection is a hard fail regardless of scores. Review-ready requires all gates except independent approval; accepted requires a fresh independent reviewer who has actually seen the art and references, or explicit user approval of the exact candidate. A vision-agent reviewer must be calibrated using the old rejected examples and comparable professional examples. Do not imply the checker can judge the pixels or authenticate reviewer claims. For exact conversion only, compare to the approved source without inventing a new design.


Use [scenario protocol](scenario-testing.md) and scripts/check-job.py to gate acceptance. Verify rights and an aligned overlay for reference-assisted construction, required stages in order, actual-size preview, before/after comparison, native source reopening, vector editability and target render parity. A missing visual proof cannot be replaced by a high self-score. This structural checker is not a visual reviewer or proof of authentic tool actions.
