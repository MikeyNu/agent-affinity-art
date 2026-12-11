# Usability engineering protocol

Adapt ISO 9241-11's effectiveness, efficiency and satisfaction in context to agent-operated tools; see https://www.iso.org/obp/ui/#iso:std:iso:9241:-11:ed-2:v1:en . Agent satisfaction is not measured by asking the model whether it likes the docs. Measure owner/reviewer acceptance, interventions, and rework; proxy indicators of friction must be labeled as such.

## Study design
- Use a fresh agent, pinned skill revision, isolated workspace, equivalent actual brief/refs and renderer/tool access. No answer-key coaching. Record environment, model, time/resource limits and task outputs. Compare baseline vs changed skill on matched briefs where possible. For stronger evidence compare no-skill controls and repeat across models and task types.
- Primary outcome: deliverable meets actual brief and professional benchmark, assessed on isolated rendered images by calibrated independent visual reviewer/owner. Technical pass is required, but not sufficient. Count unacceptable geometry, likeness, readability, style and polish defects as task failures. Owner approval remains separate.
- Efficiency: measure total elapsed time and model/tool actions to accepted output, document reads and repeated reads, renders, revisions, manual corrections, unavailable dependency errors, and user interventions. Report token counts only when observable. Count incomplete/blocked runs separately; don't rank faster rejected art as better.
- Inspect representative scenarios: 4 related outline icons, editorial object illustration, bird/animal logo, expressive human figure, illustrated dashboard, exact local repair. Include a known mediocre negative control and professional peers. Review images at appropriate scale and context. Do not score narrative plans as finished art.
- Collect actual screenshots and candidate bytes, compare at matched scale. Use neutral labels in blind review. Do not lead reviewer with answer key. Never infer user satisfaction from silence.
- Diagnose observed failures, revise smallest upstream guidance/tool and rerun affected briefs; protect exact-fidelity/repair scope. Publish observed data, limitations and version. No claim of professional viability until accepted outputs are observed repeatedly.

## v2.1.0 formative audit

The v2.0.0 default route loader reads a broad reference library even for routine assets. On the authorized Windows clone, before revisions, A packet 46,863 chars / 6,318 words; C/F/G packet 47,725 chars / 6,419 words; C/D/J/K packet 53,806 chars / 7,250 words (route output only). This is measurable navigation burden, not measured model-token savings. The earlier 1.1.x agent trials also observed repeated reads; that history is a formative signal, not a current baseline.
  
Two fresh Codex v0.154.0 production sessions were attempted with real peer SVG and PNG references, one for an icon family and one for a science spot illustration. Both failed before any completed tool action with account usage-limit errors. No art or behavior data were obtained. No extra credits purchased; no comparison of fresh-agent quality or time is claimed. The current improvement targets document loading, repetitive proof construction and hash/evidence friction identified in the audit. Review compact and deep modes and test actual proof utility; record real author trial outcomes separately.

## Executed formative evaluation, v2.1.0

Implementation revision `0fbc8a990a37bb779cb8ec5209530f3b93de9fc3`, December 11, 2026, on the authorized Windows desktop with Python 3, Chromium/Playwright and Pillow. The two fresh Codex production sessions failed before any artwork or tool action due to usage limits; they are blocked trials, not task failures caused by the skill. No credits were purchased. Do not infer independent model effectiveness, intervention rates, or end-to-end task speed from the following same-author tests.

### Measured reading burden

The same route loader command, comparing the v2.0.0 baseline and final v2.1.0 implementation:

| Route | Baseline words | Compact words | Reduction |
|---|---:|---:|---:|
| A: UI icons | 6318 | 1270 | 79.9% |
| C/F/G: object illustration | 6419 | 1371 | 78.6% |
| C/D/J/K: illustrated dashboard | 7250 | 2202 | 69.6% |

These are counts of the emitted route packet, not model input tokens or evidence of lower total agent cost. Full references remain available via --deep or targeted links. The compact mode preserves quality gates, but permits shared real stage proofs for related work.

### Measured rendering operation

Same four 24px icon files at 16/24/48px, same Chromium backend and machine:
- Separate render-svg.py invocations: 22.6249728 seconds for 12 PNG renders.
- One workbench proof invocation: 2.3530166 seconds for 12 renders plus a family sheet and SHA-256 manifest.
- Approximately 9.6x speedup for this specific rendering operation (89.6% elapsed-time reduction). One timed comparison, not a statistically controlled measurement or overall productivity claim.
- Additional proof: four candidates plus three peers, four sizes, white and simulated dark currentColor, produced in 3.5615225 seconds. The proof labels theme simulation, preserves the actual SVG bytes, and records output digests without claiming visual approval. Actual target CSS integration still needs a job-specific check.

### Actual same-author art trials

Both trials created real editable SVG artwork, rendered drafts, and compared visual output with professional peer images. Neither is a fresh-agent completion or independent artistic approval.

| Task | Output | Observed corrections | Remaining limitations |
|---|---|---|---|
| Classroom icons | Four original 24px outline SVGs (audio reading, quantity comparison, classroom feedback, discovery), compared with rendered Lucide camera, graduation-cap and leaf | Improved small dot weight, regularized feedback bubble/tail, contained leaf within magnifier, eliminated audio wave collision by redesigning book-page glyph; final 16/24/48/96px light and simulated-dark proofs viewed | Audio glyph semantics at 16px and the sparse maths icon need actual app/user recognition testing. No independent review. |
| Science discovery spot | 640x480 transparent vector microscope, specimen slide and botanical sprig, compared with Vijay Verma's color-tool, abacus and experiment-lab illustrations | Corrected disconnected optical head, added stand mounting bracket, reduced knob clutter, aligned cylindrical illumination source under optical axis, inspected successive renders | Mechanical fidelity would benefit from an actual instrument reference. Gradient/outline treatment differs from flatter benchmarks; independent art-direction acceptance missing. |

Peer sources were actually rendered and viewed, for visual study only: https://github.com/lucide-icons/lucide/tree/main/icons and https://github.com/realvjy/illlustrations. No peer paths were copied as original artwork. The author trials remain partial, with no fabricated score or review. Actual user-workspace evidence is stored locally in the authorized art folder, not published in this repository.

### Release gate

125/125 automated regressions passed. The new workbench successfully initialized the two jobs, rendered actual candidate/peer proofs, generated manifests and demonstrated explicit review-only dark simulation. The evidence records report partial, not accepted. These results support improved workflow ergonomics and technical execution, not consistent commercial artistic viability. Independent fresh-agent original-art trials remain mandatory to demonstrate that viability. Repeat the two blocked trials when legitimate authorized usage is available; compare against the v2.0.0 baseline and no-skill control, then add character/mascot, identity mark, complex UI illustration and exact repair cases. Judge outputs blind against matched professional examples, measure accepted-task rate and time to accepted output, and obtain actual owner feedback. Do not claim these future tests have run.
