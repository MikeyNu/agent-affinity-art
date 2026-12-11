# Agent SVG Vector Art

**Version 2.1.0 | SVG-first, editor-independent**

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
- [Workbench](scripts/workbench.py): create jobs and batch actual previews, family proof sheets and candidate manifests.
- [Geometry helpers](scripts/svg_geometry.py), [stage compiler](scripts/compile-stage.py), [route loader](scripts/load-route.py), [renderer](scripts/render-svg.py), [review sheet](scripts/review-sheet.py), [blind review pack](scripts/review-pack.py), [SVG linter](scripts/validate-svg.py), [evidence checker](scripts/check-job.py), [test runner](scripts/run-tests.py).

## Quick start (Python 3.9+)

    python scripts/load-route.py --route B D J
    python scripts/workbench.py init path/to/job --route A --brief "Create a school icon family"
    python scripts/compile-stage.py assets/leaf-stage-plan.json gesture work/v001
    python scripts/compile-stage.py assets/geometry-lab-plan.json geometry work/lab
    python scripts/validate-svg.py work/lab/geometry.svg --profile pure
    python scripts/render-svg.py work/lab/geometry.svg work/lab/geometry.png --width 960
    python scripts/run-tests.py

Geometry, compilation, linter and evidence checks use the Python standard library. Optional renderer dependencies: CairoSVG (Cairo native runtime may be needed), or Playwright with an already installed Chromium browser. Review sheets and blind comparison packs need Pillow; review sheets can use either renderer. Use an authorized installed renderer or target browser if these are unavailable. Never install packages, browser binaries or paid services without authorization. Rendering and review are required; a script is optional. View actual PNGs using the host's image inspection capability.

## Release and quality boundary

The old editor-centric workflow has been retired from the current tree; Git history preserves it. The previous owner-rejected artwork is still available only for reviewer calibration. A successful synthetic test does not establish visual taste, true independent review or professional output. This release does not claim the earlier art was accepted. The v2.0.0 baseline passed 112 automated regressions on Windows, plus actual Chromium lab, multi-size review-sheet and prior dashboard compatibility renders. Version 2.1.0 reduces reading burden and batches artwork proof generation; see the [usability evaluation](tests/USABILITY.md) for measured outcomes and limitations. The final implementation passed 125 technical regressions; two same-author artwork trials were rendered and revised. Fresh-agent production trials were blocked by usage limits, so independent commercial-quality effectiveness remains unproven. These results do not establish professional artistic competence. See the validation record for exact test revisions, visual findings and outstanding live art trials.

MIT license. The repository contains original code/instructions and original negative fixtures; professional reference works are linked for study, not bundled or licensed for copying.
