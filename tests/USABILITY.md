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


## v2.2.0 study setup and executed tool checks

December 11, 2026. The research corpus and source limits are recorded in [RESEARCH-1000.md](RESEARCH-1000.md). Research is input to usability engineering, not its outcome measure.

The revised workflow adds a real installed-renderer probe and Inkscape fallback, named vector-region inspection with independently rendered size proofs, and benchmark-relative defect verdicts in place of an average-score gate. Actual microscope v003/v004 comparison proofs were generated and viewed. The current environment has Python, Pillow and Inkscape 1.4; Playwright's required browser executable and CairoSVG were unavailable. The fallback performed actual SVG renders without dependency installation.

The S2 production snapshot added 245 words to the previous compact packet: A 1270 to 1515, C/F/G 1371 to 1616, and C/D/K 1484 to 1729. Subsequent fixes bring the final release packets to A 1584, C/F/G 1685 and C/D/K 1798, each 314 words above the baseline. These are measured emitted words, not model tokens. A new 267-word inspection-only card avoids the creation packet for render/compare tasks; that last document shortcut has not been independently timed. Common entry instructions still apply. Do not claim the v2.1 reading reduction again as a new v2.2 improvement.

### Fresh production comparison

Two fresh agents receive the same original seedling-discovery illustration brief, three same professional SVG/PNG peers, the same tool environment and a 20-minute limit. The agents do not see each other's work, root analysis or expected failure diagnoses. Each produces an original 640x480 SVG, a 640x480 preview and a 240x180 minimum-size proof. Output folders and skill snapshots are isolated. Root provides no coaching during the initial production runs.

The baseline is the v2.1 main commit 579be3e31ca78d140aa44b12d0e81ff926d8b1da. Snapshot file-manifest digests:
- S1 baseline: 6497a5357dfa50366c5b14e444ede9334e01c92f36144b375afc42a22305cd71.
- S2 revised: 0fb071c147e4d71ecc77aefb469da9eb97ed678f37ddb4ef8cccd8cb2dd3377f.

These identify the exact files given to the producers. Later report completion does not retroactively change the tested instructions. Agents may create bytecode caches while importing Python; only the recorded source files define the snapshot.

A fresh visual reviewer receives neutral labels, task briefs and peer images, without version histories or author arguments. A separate microscope pair assesses the author's actual repair. An owner-rejected historical runner is used as a negative calibration control. Review is based on actual whole, small and meaningful detail images. A high average score cannot cancel an unresolved visible defect.

Results are added below only after the actual runs and reviews complete. This is one matched brief with one producer per condition, not a statistical demonstration of causality, model independence or general professional competence. No-skill controls, multiple model families, human art-director ratings and audience recognition outcomes are not measured here.

### First blind review and calibration failure

The first reviewer saw neutral microscope cases and a neutral crop of the historical runner, plus actual published peers. It identified the older microscope's objective-stage merger at 240x180, judged the corrected microscope suitable for the stated educational card, and also judged the owner-rejected runner commercially ready for a generic 240px editorial spot.

That last outcome is a failed calibration against the owner's stated quality bar. The review design had narrowed the runner brief and used relatively simple library peers, making recognizability and limb continuity too easy to treat as sufficient. The defect diagnosis remains useful formative evidence, but this reviewer's approval cannot certify the microscope or the runner. The old runner stays rejected. The original report is preserved, not rewritten into a passing result.

The resulting change makes communication adequacy, drawing craft and commissioned usefulness explicit separate judgments. Calibration must retain the original artistic ambition and use matched peers, with both positive and negative controls. A second fresh reviewer receives a held-out kingfisher control and new authored bird references under a purpose-specific craft contract, without the expected verdicts or the first review. This is new evidence, not a coached rerun of the same control.

A documentation consistency check also found one remaining old average 3.5 instruction in visual-standard.md. It was removed to agree with the new production card, QA guide and checker. S2's frozen snapshot remains unchanged, so its trial is not retrospectively described as testing that later documentation correction. A third fresh forward trial uses the final policy snapshot on a different task: four coherent 24px field-science icons with 16/24/48px light and dark proofs.

### Executed fresh-agent results

All production agents used the same available model family, with no requested model override, separate task contexts and the same environment. This is not a cross-model test. Clock records start at each agent's first action; source snapshots remained byte-identical after the trials. S3 used the post-calibration-policy snapshot with manifest digest `303cf182f5e9f9b16ccb7ca40039ccde097d9e9f750ca7606efb2a6e6cd9dc5e`, with all 49 recorded source files unchanged.

| Trial | Initial elapsed time | Completed initial artifact | Calibrated independent review |
| --- | ---: | --- | --- |
| S1, baseline seedling | 717 seconds, 11:57 | Original SVG, 640/240 proofs, four authored versions | Needs revision: skin-colored shirt bands obscure torso/arm masses; unresolved sleeve/arm contour junction |
| S2, revised seedling | 764 seconds, 12:44 | Original SVG, 640/240 proofs, three authored versions | Needs revision: inactive hand lacks a convincing arm route; folded legs and shoes need coordinated construction |
| S3, new-task icon family | 531 seconds, 8:51 | Four original 24px SVGs, 16/24/48 light/dark proofs, preserved revisions | Needs one localized Share contact revision; other three icons professionally ready |

The initial seedling outcome is 0/1 professionally ready in each condition. The revised producer was 47 seconds slower on this matched task. This does not demonstrate a speed or accepted-task-rate improvement. Both completed technically valid editable files within the 20-minute budget, but that is a different outcome. No root coaching occurred during the initial runs; subsequent diagnosed revisions are recorded separately below.

S1 had two failed browser attempts and recovered with Inkscape. S2 had a failed comparison script plus five image-open attempts using guessed candidate filenames, two failed browser attempts, an unused image-format probe failure and a refused export overwrite. It preserved prior files and recovered. S3 encountered duplicate IDs in its contact sheet, an out-of-job peer path, an unavailable Rsvg Python namespace and an unsupported zoom value. Duplicate-ID and path guards correctly caught mistakes; the operator recovered with prefixed IDs and authorized local peer copies. Native librsvg through its installed C API supplied the second actual renderer. No packages were installed. These are observed errors and recovery, not hypothetical usability risks.

### Fresh forward test of the filename repair

The inspection CLI now emits authoritative JSON paths for native proofs, detail crops, manifest and overview sheet. Single-source and comparison roles differ explicitly. A fourth fresh agent used the fixed helper on unchanged microscope sources and completed both requested modes in 88.082 seconds. It actually opened all 11 relevant outputs: six native proofs, three named details and two navigation sheets. Source hashes were unchanged. There were zero top-level command or image-opening failures. Automatic probes observed unavailable browser/Cairo backends and selected Inkscape without manual recovery.

The operator still read creation/acceptance material unrelated to the narrow inspection task and unnecessarily inspected helper source. The resulting 267-word inspection-only card is a document change, not a separately measured speedup. S3's unsupported zoom also led to explicit 2..8 choices in CLI help, while workbench help now states that SVG and peer paths are job-relative. The existing zoom boundary and path guards remain in force. Help output was checked; no claim that these final help edits were themselves tested in a new production run.

### Recalibrated review and actual iteration

A new independent reviewer rejected the held-out kingfisher and accepted the two authored professional bird examples from Owen Davey and Pentagram. This is a successful three-item calibration check, not a measurement of general reviewer accuracy. No expected verdicts, first-review explanation or version key were supplied. The reviewer then assessed neutral source files, their exact briefs and actual matched peers, inspecting whole images, minimum-size proofs and fresh four-times SVG detail crops.

The corrected microscope v004 was judged professionally ready for its stated stylized educational spot brief. The reviewed SVG SHA-256 is `0fa2e87259e111fa9fa1908a0a1b40d0509657fdb5af9a78c9a5bc372abe90b1`. The review specifically found coherent support, objective/specimen alignment, stage planes, material cues and primary/secondary hierarchy. This does not validate a named instrument's engineering or constitute client approval.

Both initial seedling illustrations failed this stricter review. Their clear held-lens action did not compensate for less resolved inactive limbs or clothing/body boundaries. The production card now requires every visible extremity to have a deliberate limb or occlusion route, including the inactive side, and checks that adjacent skin/garment values preserve body masses at the actual destination size. These changes respond to real missed defects. They have not yet been tested as a new uncoached full production condition.

After the initial trials closed, the producers received the independent defect diagnoses and revised separate copies. S1 removed the cream pattern that erased the torso and coordinated both cuff/arm boundaries with shared endpoints. Its assisted revision took 224 seconds (3:44), after the original 717-second run. S2 removed the unexplained visible hand and rebuilt the lower body as a supported half-kneel with a grounded knee, raised knee and planted foot. Its assisted work took 319 seconds (5:19), after the original 764-second run. Both independently reviewed revisions were judged professionally ready for the original briefs, with no mandatory correction remaining. Optional shoe/forearm refinements were recorded separately.

All 43 S1 and 71 S2 original trial files remained byte-identical, including their timing records. The two accepted SVG hashes are `2bccafca59698b2418747ab35929632d31a25e86b19770cb6bfbb97f4793c556` (baseline producer after repair) and `9947cb7af93e7d8189ca4b892e087bc8ca2190fb49544935029cfb1ab0551cdf` (revised-skill producer after repair). These are assisted outcomes, not successful uncoached reruns of the later instruction changes. Active production plus repair totals are 15:41 and 18:03; they exclude review and queue time and are not end-to-end accepted-task latency.

The original icon family needed one localized Share contact correction; its other three icons passed. Assisted repair added 184 seconds (3:04) to the original 531-second trial, without changing the other three SVGs or any of the 128 original trial files. The finding card was shortened and its mark recentered, while the symmetric arrow moved down one unit, giving the painted shapes 2px of positive clearance. The independent reviewer inspected fresh source detail and actual 24px and 16px proofs, found the gap readable and no regression, and judged all four icons professionally ready for the stated 24px application brief. The repaired Share SVG hash is `d00f735505042becb74c4f1d1cab51fa91b08026d3bde143de70c6ee03cafcba`. Combined active production was 11:55, excluding review and waiting. A dedicated 16px optical variant and actual audience recognition remain untested.

The final artwork handoff also rebuilt all seven final SVG assets from the included editable recipes into a new directory. Every rebuilt SVG matched the reviewed source hash. This verifies edit/rebuild handoff integrity, not an additional artistic verdict.

### Interpretation and release limits

The 1,000-work study, 42 targeted examinations, actual art revisions and fresh operator tests establish a completed formative usability cycle. They support the named inspection workflow, installed-renderer fallback and specific defect-directed guidance. They do not establish reliable unattended professional performance across illustration categories. The initial figure tasks both required external critique. Human satisfaction, actual audience recognition, cross-model generalization, browser CSS integration and client approval were not measured. Numerical test passes and research counts remain separate from those outcomes.
