# Agent SVG Vector Art

**Version 2.2.0 | SVG-first, editor-independent**

A practical Agent Skill for creating original professional-quality editable vector artwork directly as SVG: icons, identity marks, illustrations, mascots, organic contours, illustrated interfaces, diagrams and patterns. No proprietary graphics editor, special desktop connector or image-generation service is required. The original repository URL is retained for compatibility.

## Start

Give the agent this repository and a brief. Read [SKILL.md](SKILL.md), then [START-HERE.md](START-HERE.md). Clone or fetch a pinned revision into the supported skill directory if your client supports Agent Skills. A URL is a set of instructions, not automatic installation or execution permissions.

Example:

> Use https://github.com/MikeyNu/agent-affinity-art. Create six cohesive 24px outline icons for a school application. Build the SVGs directly, inspect professional peers and rendered drafts, revise geometry and deliver the editable SVGs plus preview and review evidence.

## What makes this different

Start with references and art direction, then thumbnails, gesture and masses, silhouettes, major shape relationships, colour and controlled detail. Use mathematical construction to improve observed geometry, not replace drawing judgment. Compare the final isolated artwork to professionally made examples of the same kind. A valid file or attractive mockup is not artistic acceptance. Preserve rejected studies as negative controls; never use them as positive quality examples.

## Navigation

- [SKILL.md](SKILL.md): compact operating contract.
- [START-HERE.md](START-HERE.md): routing and quick commands.
- [Workflow](references/workflow.md), [drawing fundamentals](references/fundamentals.md), [selective tracing](references/tracing.md).
- [SVG mathematics](references/svg-math.md), [SVG construction and interoperability](references/svg-construction.md), [style-specific recipes](references/styles.md).
- [Professional visual standards](references/visual-standard.md), [QA](references/qa.md), [failure cases and trial protocol](references/scenario-testing.md).
- [Research sources](references/sources.md), [negative calibration audit](tests/ARTISTIC-AUDIT.md), [validation record](tests/VALIDATION.md).
- [Job template](assets/job-template.json), [starter SVG](assets/starter.svg), [stage plan](assets/leaf-stage-plan.json), [geometry lab plan](assets/geometry-lab-plan.json).
- [Production card](references/production-card.md): concise execution loop; deep references on demand.
- [Workbench](scripts/workbench.py): diagnose installed renderers, create jobs and batch actual previews, family proof sheets and candidate manifests.
- [Inspection-only card](references/inspection-card.md): a short path for viewing existing sources without a full drawing workflow.
- [Named detail inspection](scripts/inspect-svg.py): independent size proofs and aligned before/after vector crops, preserving source bytes.
- [Professional study](references/professional-study.md): evidence-led drawing decisions, scale limits and stylistic exceptions.
- [Research audit](tests/RESEARCH-1000.md): source counts, inspection method, duplicate exclusions and limits.
- [Geometry helpers](scripts/svg_geometry.py), [stage compiler](scripts/compile-stage.py), [route loader](scripts/load-route.py), [renderer](scripts/render-svg.py), [review sheet](scripts/review-sheet.py), [blind review pack](scripts/review-pack.py), [SVG linter](scripts/validate-svg.py), [evidence checker](scripts/check-job.py), [test runner](scripts/run-tests.py).

## Quick start (Python 3.9+)

    python scripts/load-route.py --route B D J
    python scripts/workbench.py init path/to/job --route A --brief "Create a school icon family"
    python scripts/compile-stage.py assets/leaf-stage-plan.json gesture work/v001
    python scripts/compile-stage.py assets/geometry-lab-plan.json geometry work/lab
    python scripts/validate-svg.py work/lab/geometry.svg --profile pure
    python scripts/render-svg.py work/lab/geometry.svg work/lab/geometry.png --width 960
    python scripts/run-tests.py

Geometry, compilation, linter and evidence checks use the Python standard library. Optional renderer dependencies: installed Inkscape, CairoSVG (Cairo native runtime may be needed), or Playwright with an already installed Chromium browser. The shared renderer probes actual output and falls back only among installed engines. Run `python scripts/workbench.py doctor` to diagnose availability. Review sheets, named inspection crops and blind comparison packs need Pillow. Renderer fallback does not establish compatibility with the destination browser. Use an authorized installed renderer or target browser if these are unavailable. Never install packages, browser binaries or paid services without authorization. Rendering and review are required; a script is optional. View actual PNGs using the host's image inspection capability.

## Release and quality boundary

The old editor-centric workflow remains in Git history. Owner-rejected bird and runner studies remain negative calibration controls. Version 2.2.0 adds findings from 1,000 actually surveyed vector works, 42 further targeted inspections, named source-coordinate crops, installed-renderer fallback and continuous usability engineering. All 143 technical regressions passed, and the inspection helper completed a fresh operator task with 11 images opened in 88.082 seconds without command or image-opening failures.

Three fresh production agents made real artwork under pinned snapshots. Both initial seedling illustrations required drawing revision; the revised-skill producer took 47 seconds longer than the baseline. The icon family required one localized contact repair. This does not establish a first-pass quality or overall speed advantage. A stricter independent review judged the corrected microscope, both repaired figure illustrations and the repaired icon family ready for their exact briefs; findings and rework are recorded in [USABILITY.md](tests/USABILITY.md). A failed first reviewer calibration is preserved alongside the later held-out calibration check.

These results support an executable, critically reviewed production workflow. They do not establish reliable unattended professional artistry across all categories, human satisfaction, browser CSS compatibility or client approval. Keep the review and iteration steps. See the [research audit](tests/RESEARCH-1000.md), [usability evaluation](tests/USABILITY.md) and [validation record](tests/VALIDATION.md) for exact scope, observed failures and limitations. Historical v2.0/v2.1 test counts and blocked attempts remain explicitly labelled in those records.

MIT license. The repository contains original code/instructions and original negative fixtures; professional reference works are linked for study, not bundled or licensed for copying.
