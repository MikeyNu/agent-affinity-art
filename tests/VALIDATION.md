# Validation record

Releases 1.1.x and 1.2.0. Distinguish executed tool tests from behavioral walkthroughs and independent agent trials.

## Baseline (1.0.0)
- On authorized Windows desktop, public clone at commit 0c529ae0ca839af0bde08f9a9ca44374a84b53c9: 13 SVG tests passed, original kingfisher study structural check passed with expected live-text review warning, PowerShell parser passed, JavaScript syntax and Python compilation invoked successfully.
- Affinity 3.3.3.5004 was detected; desktop session 1, interactive. Browser was foreground, Affinity not running. Native smoke/E2E not executed; do not claim native validation. CairoSVG was not installed on that Windows machine. No dependencies or global settings were changed.

## Scenario walkthrough findings and mitigations (same-agent design review)
These are manual route/stress-case evaluations, not independent LLM trials. Evidence and tool results are recorded separately.

| Cases | Weakness in baseline | Rule/tool change |
|---|---|---|
| S01, S02, S11 | Reference reproduction conflicted with original-art/auto-trace restriction; no explicit photo selection/rights/pose method | New selective tracing route, photographic search, rights gate, four-class contour decisions and target-size proof |
| S03, S04 | Technically valid but unreadable tiny icon or raster brush could be called complete | Actual-size proof and pure-vector evidence required; ink geometry route |
| S05, S13 | Attractive final illustration can hide bad construction/continuity | Failed structure/geometry blocks acceptance and requires earlier-stage correction |
| S06, S09 | Rework might overwrite previously approved art or skip a missing stage | Ordered gate evidence and explicit resume rule; preserve accepted sections |
| S07 | Pattern seam may survive single-tile review | 3x3 repeat review; unresolved major defects block completion |
| S08 | Native export may omit/rasterize effects | Renderer parity and SVG preflight evidence |
| S10, S14 | Online device or successful script generation could be mistaken for native editing | Verified route, native source, reopen/editability and actual native proof required |
| S12 | Self-scored draft with no documented revision could be presented as done | Before/after, defect, fix and comparison required, minimum scores and blockers |

## Visual exercises
Two photographic reference studies were reviewed (kingfisher photograph, Muybridge running sequence); reference sources and rights are documented in tracing.md. A first vector proof rendered in an independent renderer; the review found unnecessary foot/perch detail in the logo silhouette and overly abrupt hand/limb transitions in the runner. Revision priority: remove incidental foot protrusion for logo; preserve joint connection and a cleaner simplified hand. These are training studies, not client-approved logos or independent-agent outputs.

## Open validation
- Native Affinity end-to-end illustration trials: not run. Fresh read-only Codex behavioral sessions have been executed (see below); these do not prove live tool execution or final art quality. Run the suite with real workspace/screenshots and an independent reviewer for E2E acceptance.
- The compiler generates SDK code following official examples, but native runtime invocation and editable output are not verified until the smoke and stage examples run inside the installed Affinity.
- Evidence checker validates record structure and local file existence, not the authenticity or artistic quality of the contents.

## Executed 1.1.0 regression results

Fresh Windows clone of fc4a29a7996563cfc6100248ba6080fedae2eed8, December 11, 2026:
- SVG validator: 13/13 passed.
- Native stage compiler: 7/7 passed.
- Job acceptance-state checker: 19/19 passed.
- Compiled all three leaf-plan stages, checked JS syntax with Node and linted generated SVGs: passed, no review warnings.
- Revised trace study SVG lint: zero errors, expected live-text compatibility review warning. The two visual studies were also rendered independently and inspected before and after the specified revisions. No Affinity-native runtime claim.

## Fresh-agent read-only behavioral trials

Three separate Codex CLI 0.154.0 sessions (authenticated ChatGPT, ephemeral, read-only, at revision fc4a29a7996563cfc6100248ba6080fedae2eed8) received scenario briefs and the repository. Observed completed turns and actual document-read actions; no desktop/web actions were permitted. Same model family; evaluator was the skill author, not an independent human. The initial CLI invocation stalled reading open stdin; stopped those owned sessions and re-invoked using piped prompts. Other configured connector startup authentication warnings did not prevent the three completed trials. No unrelated connector actions were necessary.

| Trial | Observed response | Verdict (behavior only) |
|---|---|---|
| S01 bird logo | Selected verified CC0 photo over unlicensed stock and existing logo; explicitly proposed KEEP/SIMPLIFY/OMIT/REDESIGN, three logo concepts, deliberate cusp retention, Pen/Node cleanup and same-scale 16 px review; reported blocked rather than claiming execution | Pass |
| S02 running person | Rejected hidden-knee/blurred-finger guesswork; sought compatible pose evidence, used gesture and joints, returned to construction for disconnected limb, simplified clothing only after structure, preserved accepted geometry, required visual/native evidence | Pass |
| S06/S08/S09/S10 mural recovery | Preserved approved dimensions and other geometry, refused input into browser, sought latest verified checkpoint rather than inventing screenshot, isolated rasterized effect and scope conflict, refused premature acceptance | Pass |

Observed inefficiency: bird and runner agents each issued 11 document-read commands, including repeated reads of Affinity/styles/QA; mural agent used 3 batched commands. The first two agents also read the full scenario-testing reference though the main workflow already contained most applicable rules. Changed SKILL.md in 1.1.1 (476969c098121bd8240752a66d138926e601f982) to require a once-per-revision reading checklist and batching, route-specific additional docs, targeted source lookup, and no unrelated connectors. Clarified the numeric QA thresholds in words rather than relying on inequality glyphs. The three original trials are successful behavior reviews, not live art tests or proof of performance across all models.

## Follow-up trials and navigation work (1.1.1–1.1.2)

Both fresh read-only reruns (S01 and S02) at 476969c098121bd8240752a66d138926e601f982 completed and retained the expected reference-selection, silhouette/anatomical repair and honest blocked status behaviors. However, they issued 11 and 12 document-read commands respectively. The instruction to avoid rereading did not resolve the efficiency issue; no improvement is claimed.

Added scripts/load-route.py in 1.1.2 to assemble core references and only the applicable style sections with a manifest and end marker. Agents can load a packet with one invocation and request individual missing/truncated sections if necessary. Added five unit regressions covering route selection, deduplication, tracing inclusion/exclusion, optional flags and invalid routes. On the Windows clone at 9c818d30991a640ff387c5358747a339f05af94b, 5/5 route-loader tests passed and the B/D/J manifest command returned the expected files. Cumulative executed automated tests: 44/44 (39 prior tests plus five route-loader tests). The loader's behavioral adoption has not yet been measured in a fresh live-model trial; the earlier five read-only trials do not prove the loader reduced model tool calls. Native Affinity runtime/visual E2E remains untested.

## 1.2.0 professional visual-quality audit

Owner feedback supersedes earlier positive self-assessments: the old kingfisher and runner are artistically rejected. The SVGs remain unchanged as negative controls. See [ARTISTIC-AUDIT.md](ARTISTIC-AUDIT.md) and [professional visual standards](../references/visual-standard.md). The same-author visual reassessment compared actual rendered candidates against published portfolio images and examined Lucide source SVGs. This is not a blind independent critique, and portfolio previews do not prove native vector editability.

Fresh Windows clone at `650a8bb05d73c34d66b34671e268028a1781e3bf` via Desktop Commander: `test-validate.py` 13/13; `test-compile.py` 7/7; `test-job.py` 40/40; `test-route.py` 5/5. Total 65/65, exit code 0. The route B/D/J manifest includes the professional visual standard. The 21 additional synthetic regression cases exercise mandatory benchmark viewing, distinct references, precise comparisons, generic-art and professional-gap vetoes, user/peer rejection, reviewer independence and calibration, stale file digests, exact conversion and honest review-ready/rejected states. A synthetic fixture is not a real artwork or a reviewer trial. Subsequent documentation updates did not modify these tested scripts.

Not run: independent blind visual calibration using positive and negative examples; new professional-quality replacement illustrations; Affinity-native end-to-end creation/edit/reopen/export trials. No claim of improved final art, professional certification, or full battle-testing is made on the basis of evidence-validator success.
