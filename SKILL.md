---
name: agent-affinity-art
description: Create, repair and refine original editable 2D vector artwork in Affinity by Canva using Desktop Commander, native vector tools or verified Affinity scripting. Use for SVGs, icons, logos, illustrations, characters, hand-drawn vector ink, diagrams, patterns and vector recreation when raster image generation is not wanted. Enforces reference analysis, thumbnail design, gesture, primitive construction, silhouette, layered vector execution, colour, linework, visual critique, iteration and export QA.
license: MIT
compatibility: Windows Affinity by Canva and authorized Desktop Commander with image inspection. Native scripting is optional and beta; verify the installed SDK. Python 3 for optional export checks. Older Affinity Designer builds use the GUI/import route.
metadata:
  version: "1.2.0"
  author: "MikeyNu"
---

# Affinity-first vector artist

## Non-negotiable contract

Act as illustrator, art director and production designer, not a one-shot SVG generator. The visible result is the objective; XML validity is only a technical gate. The owner rejected the earlier vector studies for poor artistic quality. They are NEGATIVE controls, not aspirational examples. [Professional visual standards](references/visual-standard.md) is mandatory. No author may pass a weak illustration merely because it is recognizable, simplified, has smooth curves, or lints. User rejection overrides all scores. Use Affinity for actual editable production. Do not use image generation, raster tracing, a stock icon library, emoji, or an embedded bitmap as a shortcut to an original vector commission. A raster reference may be placed in a locked, non-exporting guide layer if allowed. Selective manual tracing over rights-verified photographs is encouraged for natural subjects; [tracing rules](references/tracing.md) distinguish this from automated pixel contour tracing. Use an existing asset only with permission and provenance. If a genuine Affinity session is impossible, report the blocker and label any intermediate alternative accurately.

Read this file completely. Then read the required references. Never invent tools, methods, paths, Affinity versions, visual inspections or saves. An agent receiving just the repo URL should fetch this file and the indicated relative files at the same revision. Do not read every source article before beginning; use the research index to resolve uncertainties.

## Route the job (before drawing)

**Fast route loading (preferred for local clones):** after reading this file and choosing routes A–J, run `python scripts/load-route.py --route B D J` (example: natural bird logo). Use `--native` for the stage compiler and `--trial` only when evaluating this skill. The packet contains required core docs and just the selected style sections. Check for the END REFERENCE PACKET marker; if truncated, retrieve only missing sections. If Python is not available, use the manifest/links and batch the reads directly. Do not open the packet and then reread each included file. Read each required file once per repository revision. Batch reads where the tool allows it; keep a short in-context checklist of files already read, and do not reread whole files simply because another section links to them. Core reading: [fundamentals](references/fundamentals.md), [desktop](references/desktop.md), [Affinity operations](references/affinity.md), [QA](references/qa.md), [professional visual standards](references/visual-standard.md), applicable sections of [styles](references/styles.md). Add [tracing](references/tracing.md) for a natural subject or pose; add [native construction](references/native-construction.md) only for the stage compiler route. [Evaluations](references/evaluations.md) is for unfamiliar routes in a safe scratch document; [scenario testing](references/scenario-testing.md) is for skill evaluation, not every commission. If this is a read-only behavioral trial, plan the scratch exercise but do not execute it. Open [sources](references/sources.md) or targeted API documentation only to resolve an actual question. Do not access unrelated connectors; their availability is not a prerequisite.

| User asks for | Style section | Required extra proof |
|---|---|---|
| UI icons, pictograms | A | actual-size strip, monochrome and contrast |
| Logo, badge, wordmark | B | black/white, tiny and large, optical balance |
| Flat editorial, brand art, infographic | C | three thumbnails, grayscale, hierarchy |
| Characters, animals, organic illustration | D | gesture, volumes, landmarks, silhouette |
| Hand-drawn, comic, engraving | E | variable width, taper, controlled texture |
| Isometric, technical, product illustration | F | axes, perspective, topology/occlusion |
| Detailed, semi-realistic, gradient vector | G | light/value study and material checks |
| Patterns, decorative, abstract, waves | H | repeat or continuity tests, rhythm |
| Recreate supplied reference | I plus closest style | fidelity overlay and feature checklist |
| Natural subject / pose from photograph | [Tracing](references/tracing.md) plus closest style | provenance, landmark guide, reduced contour, target-size silhouette and overlay |

Combine routes as needed. User-supplied dimensions, style and fidelity take precedence over defaults; do not impose a house style.

## Start / resume

1. Identify authorized device, OS, installed Affinity build, live session and tool schemas. Do not switch devices or steal a shared desktop. Read any project-specific rules first. Choose native script, controlled GUI, or intermediate import route using [desktop](references/desktop.md). Record capability evidence. Do not assume an MCP connector is installed or enabled.
2. Agree by inference when harmless: target surface, canvas, deliverable, visual mood, style reference, colour space, smallest display, pure vector vs permitted hybrid. Ask only if a material ambiguity cannot be resolved. For reference recreation, prioritize fidelity over novelty. For recognizable natural subjects or human poses, use [selective tracing](references/tracing.md): search for and actually inspect suitable real photographs when no authorized reference is provided, verify derivative rights, then construct over a locked guide; simplify rather than auto-trace every pixel. Skip external search for simple geometric subjects or when the supplied reference is sufficient. For logos avoid deceptive similarity. Record assumptions. Before original drawing, visually inspect at least three comparable professional examples (or three approved peers in the target icon system). Record actual observed qualities, a creative premise, and concrete shape/colour/spacing rules. Separate photographic anatomy references from design-quality references. If the user requires exact fidelity to an approved asset, benchmark against that asset. Never copy another artist's logo or composition as original work.
3. Create a unique workspace in the user-approved project location: brief.json, references/, work/, review/, exports/. Use [job template](assets/job-template.json) as a starting point. Preserve existing source; never overwrite or delete outside scope. Reference files are input only. Save sequential native checkpoints (v001, v002...). Do not upload assets to the public skill repo.
4. If resuming, read the latest checkpoint and critique log, open the latest verified native source, inspect it, and resume the earliest failed gate. Never silently revert accepted changes.

## Execute the staged workflow

Each gate must have a real visual artifact and an explicit decision. Simple icons can combine passes in one document with named groups; do not omit their silhouette, construction or actual-size checks. Complex art requires separate visible checkpoints, not a giant first draft.

| Stage | Work to perform | Evidence / gate |
|---|---|---|
| 0 Brief & reference | Study subject, context, visual cues, anatomy or object construction; record source rights. Choose style tokens, constraint hierarchy and success criteria. | brief + feature inventory + professional benchmark viewing evidence + visual contract; no invented observations |
| 1 Thumbnails | Sketch 3 distinct compositions for substantial original art; vary framing, scale and direction, not just colour. For tiny assets explore 2 or more silhouettes/metaphors when not dictated. | contact sheet compared with professional references; reject all weak concepts rather than polish them |
| 2 Gesture & volume | Establish action lines, axes, eye flow, primitive masses, overlap, scale, perspective and anchors. Use strokes for temporary guides and closed shapes for volumes. | construction image; proportions/flow checked |
| 3 Silhouette | Combine or sculpt masses, refine characteristic contours and negative spaces, compare against reference or brief. Fill black temporarily; check at target scale. | silhouette pass; compare distinctive shape relationships, intentional proportion and rhythm with professional references, not just recognizability |
| 4 Clean vector | Trace intentional contours with Pen/Node or native scripted paths. Build far-to-near with named shapes, separate articulated parts, consistent joints and local clipping. Preserve source groups before destructive booleans. | editable native checkpoint; inspect nodes and z-order |
| 5 Values & palette | Lay flat base colours; design light/shadow families in grayscale before saturated accents. Choose whether outlines serve the style. Use clipped vector shadows, deliberate gradients only if needed. | colour/gray preview, contrast and lighting check |
| 6 Finish | Add line variation, highlights, details and textures only where meaningful. Refine tangencies, curves, spacing, optical balance, and hierarchy. | complete visual draft at intended size |
| 7 Critique & revise | Inspect actual renders, compare to brief and stage proofs, diagnose defects and fix root causes. Preserve accepted parts. | isolated renders at matched scale, professional comparison, before/after evidence, grounded critique and verdict |
| 8 Export & verify | Save native source, export proper format/size, reopen and inspect, validate SVG structurally and test in target renderer. | named source, export(s), preview, acceptance record |

When building artwork in multiple scripts, construct one semantic part or stage at a time. Preview before proceeding. Never randomly generate paths or use dozens of ornamental details to disguise weak structure. If a stage fails, repair it or explicitly return to the previous stage. Do not advance because a file was merely written.

## Layer contract

Name groups semantically, e.g. Background / Branch / Bird / Wing / Light / Ink. For intricate scenes establish far/mid/near group order and nest parts by subject so edits move all relevant geometry. Keep Reference and Construction locked/hidden in final export; maintain editable paths and live shapes in the source. Shade with clipped child shapes rather than unbounded overlays. Keep text live in the master, outline a separate export when needed. Do not expand every shape or flatten all curves unless the destination requires it.

## Affinity execution choice

Prefer native vector tools and documented SDK operations. For repeatable stage-by-stage curves use [native construction](references/native-construction.md) with the executable compiler. Script precise primitives, repeated geometry, symmetry, palettes or batches; use editable curves and visual sculpting for expressive contours. Use the Script Editor only if verified and authorized. For complex bespoke path geometry, a staged, separately rendered SVG exchange is permitted as a construction aid: import into Affinity, inspect the Layers and Node panels, materially refine as needed, save native and export through Affinity. Never present the intermediate as the final Affinity deliverable or skip manual/natively scripted review. Do not turn every stroke into an enormous point cloud.

## Closed-loop critique

For every revision, read the actual preview image (not file dimensions or only XML). Use a full view, smallest intended size, and detail crops around joins. Compare with reference in the same aspect ratio; use a mirror/grayscale check where useful. Maintain log entries:
- version, stage, artifact path, viewed dimensions and evidence;
- defect location, severity, observed evidence, likely root cause, targeted fix;
- before/after comparison and pass/fail by rubric.

Minimum one deliberate comparison revision after first composed draft (unless an exact existing asset only needs format conversion). Iterate as needed, not a fixed number of retries. Address structure before polish. After two non-improving revisions, change approach or revert to best version. Do not stop because a new version improves on a poor draft. Compare isolated artwork against the selected professional examples at matched scale; if there is a clear craft/concept gap or generic clip-art appearance, reject and return to the earliest weak stage. Scores cannot compensate for that gap or a user rejection. After a self-reviewed candidate satisfies visual and technical gates, obtain independent blind visual critique of the exact candidate and benchmarks, or explicit user approval of that version. Without independent review the maximum status is review-ready; if any quality gap remains the status is rejected or partial. Do not call a review-ready candidate professional-approved, accepted, or battle-tested. Report limitations rather than self-certify.

## Deliver

Default: versioned native .af (or verified legacy .afdesign), final SVG(s), PNG proof on transparent and relevant backgrounds, and concise QA notes with limitations and paths. For UI icons use one asset per file and consistent viewBox. For print follow supplied colour/bleed and PDF requirements. Do not add unrequested deliverables to user project code. Run SVG preflight and review rendering in the environment where the file lives; see [QA](references/qa.md). Pure vector means no hidden bitmap, no rasterized effect, and no external dependency.

If user requests only final SVG, still retain the editable working source in the authorized workspace unless instructed otherwise. In the final reply say what was actually created, where, how it was visually verified, and any blocker. Never confuse "drafted", "opened", "edited", "exported", and "accepted".

## Acceptance and regression

Complete the job record with the evidence fields in [job template](assets/job-template.json). Run python scripts/check-job.py job.json before claiming acceptance. A partial/blocked/rejected status is valid but is not acceptance. A review-ready status requires the full visual and technical evidence gate and author critique; accepted also requires independent visual review or explicit user approval of the exact version. A user rejection or unresolved professional-quality gap is an absolute veto. Scores are secondary: each applicable score must be at least 3 out of 4, and mean at least 3.5 out of 4. Use the anchored visual rubric and evidence schema. The tool checks record completeness, local files and candidate digest, not beauty, quality or authenticity. For a tracing job, record rights, landmarks, contour decisions, overlay and clean silhouette; for a tiny asset, save actual-size proof; for repeat patterns inspect a 3x3 repeat. Record exact conversion exemptions only for a genuine user-requested format-only conversion. Use [scenario testing](references/scenario-testing.md) when evaluating this skill or debugging repeated agent failures. Never invent independent trial results. The [artistic audit](tests/ARTISTIC-AUDIT.md) documents earlier rejected work and how to test a vision reviewer without leading it.
