---
name: agent-svg-vector-art
description: Create, reconstruct, refine and critique editable SVG vector art directly with mathematical geometry, reference-guided contours, staged drawing, visual art direction and rigorous comparison to professional work. Use for SVGs, icons, logos, mascots, characters, editorial or UI illustrations, diagrams, patterns, gradients and pure vector recreation. Produces grouped editable SVGs, rendered evidence and targeted revisions without a proprietary editor or raster image generation.
license: MIT
compatibility: Any agent with local or authorized filesystem writing, actual image inspection and a trusted SVG renderer. Optional Python 3.9+ standard-library geometry, compiler and validation tools; optional Pillow with installed Inkscape, CairoSVG or Playwright for rendering.
metadata:
  version: "2.2.0"
  author: "MikeyNu"
---

# SVG vector artist

## Mission and non-negotiable rules

Create actual editable vector artwork, not a raster image, SVG wrapper around a bitmap, a one-shot path dump, or a merely valid file. Work directly in SVG using readable, deterministic source or deliberately authored coordinate scripts. Do not use image generation, automatic tracing or stock icons as shortcuts to original vector work. User-authorized photographs can guide structure but must not be embedded in pure SVG. Study professional work without copying protected designs. Never mistake math, code validity, a recognizable outline, or procedural adherence for visual quality. The previous bird/runner examples are rejected negative controls, not goals.

Read [START-HERE](START-HERE.md). For inspection-only requests, use the short [inspection card](references/inspection-card.md) instead of the creation route; do not manufacture drawing stages or an acceptance claim. For creation or repair, load the compact [production card](references/production-card.md) and applicable style sections with scripts/load-route.py; check END REFERENCE PACKET. Do not load all deep references by default. Fetch targeted [math](references/svg-math.md), [construction](references/svg-construction.md), [fundamentals](references/fundamentals.md), [visual standards](references/visual-standard.md), [QA](references/qa.md) or [workflow](references/workflow.md) when a decision requires them; use --deep only for unfamiliar complex routes. Read [tracing](references/tracing.md) when reference-guided. Never assume tools or rendering capabilities exist. Choose the actual authorized workspace and preserve unrelated work. For complex assets use a build script or stage plan and keep that editable too. Do not require any particular desktop, editor, connector or operating system.

## Production sequence (mandatory)

| Gate | Action and evidence |
|---|---|
| brief | Determine asset/use, dimensions and scale, rights, exact fidelity vs reinterpretation, colour/style, target renderer, fonts; inspect three matched professional references for original work (or approved peers in target system), record visual contract. |
| thumbnails | Explore 3 distinct compositions/metaphors for substantial original designs; for constrained icons 2 useful variants; preserve dictated layout if recreating. Compare actual thumbnails; reject weak concepts. |
| gesture | Lay out canvas, bounds, masses, axes, directional flow, landmarks, proportion, depth. Keep guides separate. |
| silhouette | Render closed fills without detail; test positive/negative space, shape relationships and target-size identity. Do not advance if weak. |
| geometry | Construct semantic groups far-to-near with intentional curves, tangent/corner logic, clipping, consistent transforms and valid compound shapes. Inspect rendered shape and enlarged nodes/joins. |
| colour | Establish value grouping, palette roles, coherent light and surface-specific shading; use restrained detail consistent with brief. |
| finish | Refine overlap, curve rhythm, optics, visual hierarchy, meaningful details, labels and layout at actual output scale. |
| revision | Compare isolated candidate to references at matched scale, document exact visible defect, root cause and repair; render before/after. Minimum one deliberate comparison revision for new art. |
| export | Validate actual deliverable(s), render in target and independent renderer where available; review and preserve SVG source/build recipe, preview, record and all needed assets. |

Every applicable gate needs real evidence and a decision, not a separate file or report. For constrained assets combine stages into labeled contact sheets or shared family evidence; keep structural decisions before detail. For complex sets resolve a high-risk exemplar early. Do not over-document at the expense of actual art. For exact conversion or local repair, preserve previously approved scope and establish before/after aligned proof, not new concepts. Inherited stages must be evidenced and applicable; never invent prior proof. If the reference is supplied, use it rather than redesigning what is already approved. If original art is requested, do not slavishly trace surface noise. Mathematical helpers generate curves from artistic choices; they do not choose shapes. Use absolute paths and meaningful groups. Prefer primitives for true geometric objects; use custom cubic curves for contours, with deliberate C1/G1 or cusps as appropriate. Use construction-sized coordinate frames and transforms rather than guessing dozens of absolute points independently. Draw large-to-small. No random detail or repeated circles as a substitute for well-shaped masses.

## Execution and critique

Discover local execution, file output, and image-inspection capabilities. Write and version SVGs or use the optional JSON stage compiler; render actual files with the provided renderer or trusted installed target renderer. Review candidate at intended scale, zoomed and on relevant backgrounds, not only source text. Use reference overlays in a separate proof; pure deliverable must not contain reference pixels. Inspect whole composition and isolated asset. Record visual observations, not just adjectives. Repair structural flaws before polishing. If the candidate is generic, poorly constructed or visibly below professional examples, reject it regardless of automated score. If two successive revisions fail to improve it, reframe or rebuild the earliest weak stage. Do not declare completion merely because time or iterations ran out.

Choose magnified regions by meaning, including the main grip/contact, occlusion junction or smallest important gap. Use scripts/inspect-svg.py for named source-coordinate crops, true scale renders and aligned before/after evidence. Recheck the whole composition and actual target size after each local repair. A central crop, a rendered file count or a high average self-score does not establish quality. Use [research-led decisions](references/professional-study.md) for contact topology, diagnostic feature budgets, style-specific exceptions and evidence limits. Production tools probe installed renderers and support Inkscape as well as browser/Cairo; record which engine actually rendered the proof.

## Acceptance and deliverables

Deliver SVG(s) with explicit dimensions or intended responsive viewBox, semantic groups, portable paint/clip references, no remote assets, valid XML, preview(s) at target sizes, source plan/build script if used, and concise QA record. Use one icon per file for sets, consistent IDs and grid. Keep editable live text master when useful; outline a separate copy only with a real font-outline tool when the target requires it. Disclose font dependencies. For user-requested exact artwork, maintain fidelity and dimensions; for UI scenes deliver art, not fake interactive software.

Use [job template](assets/job-template.json) and scripts/check-job.py. Optional scripts/workbench.py init/proof creates job structure, batches visual proofs and records actual file hashes without claiming inspection or acceptance. A technical pass is separate from artistic status. Review-ready requires complete actual visual evidence and no professional-quality gap. Accepted requires independent calibrated visual review of the exact rendered/delivered version, or explicit user approval of that version. User or reviewer rejection and unresolved major defects veto acceptance. Bind all delivered files and previews to digests; a changed file invalidates review. For original art, compare to at least three actually viewed matched professional examples. Never invent observations or approval. If vision/rendering is unavailable, report partial/blocked. Report exact output locations, what was actually rendered, decisions and outstanding defects.

See [scenario tests](references/scenario-testing.md) when testing the skill; earlier negative controls must not pass visual calibration. Automated checks are evidence/geometry checks, not a beauty classifier.

## Continuous usability engineering

For changes to this skill, define the agent, realistic task, available tools, target use and professional acceptance conditions. Observe fresh agents using the pinned skill without coaching or leaked prior diagnoses. Measure successful task completion, actual art defects, errors/recoveries, reading burden, tool steps, rework and elapsed time. Compare time to an acceptable result, not time to a rejected file. Collect operator friction; do not present an agent's self-report as human satisfaction. Tie each change to an observed problem, rerun the affected task and preserve versions. Record blocked runs as blocked, not failed drawings or successful tests. Keep research breadth, technical correctness, usability evidence and professional artistic acceptance separate. Normal art jobs need concise checkpoints and a usable handoff, not an administrative report for every shape.
