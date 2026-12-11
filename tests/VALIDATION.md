# Validation record

Release candidate 1.1.0. Distinguish executed tool tests from behavioral walkthroughs and independent agent trials.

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
- Independent fresh-model sessions and native Affinity end-to-end illustration trials: not run. Run the suite in scenario-testing.md with real workspace/screenshots and an independent reviewer.
- The compiler generates SDK code following official examples, but native runtime invocation and editable output are not verified until the smoke and stage examples run inside the installed Affinity.
- Evidence checker validates record structure and local file existence, not the authenticity or artistic quality of the contents.
