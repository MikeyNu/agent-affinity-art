# Agent Affinity Art

An Affinity-first, critique-driven vector illustration skill for AI agents. Version 1.2.0.

## Start here

Give your agent this repository URL and an art brief. Tell it to read [SKILL.md](SKILL.md) in full, follow the route table and work on the authorized desktop using Desktop Commander. A GitHub link supplies instructions, not an automatically installed plugin or permissions.

For a client supporting Agent Skills, clone this repository into a folder named agent-affinity-art in that client's supported skill directory. The root SKILL.md follows the Agent Skills format. For any other client, read it directly. Pin a revision for reproducible runs.

Example invocation:

> Use https://github.com/MikeyNu/agent-affinity-art. Create a cohesive set of eight 24 px outline icons for a finance app. Work in Affinity through Desktop Commander. Iterate from sketches and deliver editable native source, SVGs, previews and QA evidence.

## Why this exists

A syntactically correct SVG is not necessarily good art. The skill treats visual design as a sequence of observable decisions and requires a human-style construction process, not a single vector-generation prompt. The agent must actually view, critique and revise the work.

## Contents

- [SKILL.md](SKILL.md): executable agent playbook and routing rules.
- [Artist fundamentals](references/fundamentals.md): construction, gesture, composition, colour, lighting, shape design.
- [Style routes](references/styles.md): recipes by visual language and asset category.
- [Affinity operations](references/affinity.md): native tools, scripting and export decisions.
- [Desktop execution](references/desktop.md): Desktop Commander, safe UI control, visual feedback, recovery.
- [Professional visual standards](references/visual-standard.md): professional portfolio studies, creative direction, matched-scale critique, visual vetoes and independent review.
- [Artistic audit](tests/ARTISTIC-AUDIT.md): owner-rejected studies preserved as negative calibration controls, not positive examples.
- [Production QA](references/qa.md): scored critique, export checks and stopping rules.
- [Practice and evaluations](references/evaluations.md): calibration tasks and failure cases.
- [Research index](references/sources.md): source links and what they informed.
- [Job template](assets/job-template.json): portable brief, constraints and review state.
- [Construction fixture](assets/kingfisher-stages.svg): unapproved early study; not a quality exemplar.
- [Native smoke script](scripts/affinity-smoke.js): small editable native-geometry test; run only in a scratch document.
- [Windows helper](scripts/affinity-ui.ps1): probe, screenshot and guarded single UI actions.
- [SVG preflight](scripts/validate-svg.py): dependency-free structural checks.
- [Review sheet](scripts/review-sheet.py): optional local multi-size render with CairoSVG and Pillow.
- [Tests](scripts/test-validate.py): automated SVG validator regression cases.

## Status

Designed against Affinity 3.3.3 SDK documentation and Affinity by Canva desktop workflows. Desktop Commander exposes filesystem and terminal tools; it is not itself an Affinity graphics API. Native scripting is beta and requires a verified connection or visible editor. No hardcoded device IDs, credentials, undocumented Affinity CLI, or UI coordinates. Read the desktop guide before touching a user document.

This is a reusable method and toolset, not a guarantee that an agent has vision, GUI access, or professional artistic judgement. Treat the evaluations as acceptance tests, not claimed benchmark results. Keep the user's private references and project outputs outside this public repository.

Licence: MIT; third-party resources are linked, not redistributed.

## Reference tracing, native workbench and scenario QA

- [Selective photographic tracing](references/tracing.md): reference selection, rights, anatomical landmark construction, contour reduction, smoothing and optical refinement.
- [Rejected photo-assisted studies](assets/trace-studies.svg) and [reference provenance](assets/trace-studies.md). Retained for negative-control testing, not as professionally acceptable examples.
- [Native construction workbench](references/native-construction.md), [stage compiler](scripts/compile-stage.py) and [leaf plan](assets/leaf-stage-plan.json).
- [Scenario test protocol](references/scenario-testing.md), [validation record](tests/VALIDATION.md), [acceptance evidence checker](scripts/check-job.py) and regression tests.
- Run python scripts/test-validate.py, python scripts/test-compile.py and python scripts/test-job.py. Use python scripts/check-job.py job.json to verify recorded acceptance evidence. A structure check is not visual approval. Version 1.2.0 requires three actually viewed professional benchmarks for new art, location-specific visual comparison, no unresolved artistic gap, exact-file hashes and independent visual approval or explicit user approval for accepted status. Review-ready is distinct from accepted. On a fresh Windows clone all 65 automated regressions passed, including 21 added visual evidence and artistic veto cases. Five previous read-only behavioral trials did not validate professional visual output. Independent blinded artistic calibration and native end-to-end art trials remain unverified. See the validation record.

## One-call route packet

After reading SKILL.md, for a local clone run `python scripts/load-route.py --route B D J` (bird logo example), `--native` for native curve planning, or `--trial` for evaluation. The packet includes only applicable style sections and required guides. Use `--list` for its manifest; check the end marker if the terminal truncates output. Run `python scripts/test-route.py` for loader regressions. Python 3.9+ is recommended for the complete toolset.
