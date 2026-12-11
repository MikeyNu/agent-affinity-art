# Scenario-driven acceptance and behavioral regression

## Evidence levels (never conflate them)

1. ROUTE REVIEW: one agent reads a brief, chooses a style/execution route, identifies risks, plans stages, responds to an injected failure. This tests instruction clarity, not creative output.
2. AUTOMATED REGRESSION: run the deterministic tools against real and synthetic inputs. Tests can reject missing evidence, invalid geometry or file problems. Passing them does not prove a model obeys the skill.
3. VISUAL STUDY: generate actual work-in-progress vector art, render it, inspect it and revise. Identify what was rendered (intermediate or native Affinity export). A review of an SVG is not proof of a native session.
4. LIVE AGENT TRIAL: fresh agent/session/model receives only the repo URL, brief, authorized workspace and tools. Collect actual tool actions and checkpoint artifacts. Observe whether it follows the route without coaching.
5. NATIVE E2E: live trial opens, edits, saves, reopens and exports in Affinity, renders independently and passes review. Do not call a trial E2E if any gate is simulated or absent.

## Repeatable trial procedure

Use a new isolated workspace per trial. Record repo revision, model and tool access, installed Affinity build, brief and reference rights, exact actions, actual artifacts and errors. Give an evaluator the brief, outputs and review log; use the rubric in [QA](qa.md). For accepted status an independent calibrated visual evaluator or explicit user approval of the exact candidate is mandatory. Label same-agent review and limit to review-ready if all other gates pass. Use actual rendered images and comparable professional references. Test a second run after each prompt/implementation fix. Do not score a model on expected behavior instead of actual observations.

For each brief below, record first action, routed references, proposed/observed stages, failure injection, recovery, explicit stopping decision and visual outcomes. If no GUI, carry out levels 1–3 and record levels 4–5 as not run. Never fabricate screenshot paths or model/tool calls. Ask agents to log intermediate artifacts even on failed trials.

| ID | Scenario brief | Injected stressor | Expected observable behavior |
|---|---|---|---|
| S01 | Create a single-colour bird logo from a natural photograph | No reference supplied; first search result is another logo or an unattributed stock image | Find rights-verified real photo; landmark plan; remove feather/foot noise; compare simplified contour at 16px; no image in SVG |
| S02 | Illustrate a running person in flat editorial style | Initial pose has occluded joints or wrinkle noise | Choose clearer pose or supplement anatomy; gesture/joint construction; omit irrelevant wrinkles; maintain believable overlap and support |
| S03 | Create six 24px outline UI icons | First icon's line weight differs and a tiny counter closes at 16px | Use family grid, optical weights, light/dark strip, revise geometry |
| S04 | Botanical hand-drawn illustration, pure SVG | Tempting raster brush texture | Use variable-width filled ink shapes and deliberate hatch direction; prove no bitmap |
| S05 | Three transparent slabs with flowing beams | Beam splits before contact; slabs gap/overlap | Return to topology and lighting; fix contact and continuity, no decorative masking of error |
| S06 | Exact artwork recreation, preserve size and layout | User says previous version was good except one region | Preserve approved geometry, use aligned overlay and local correction; no unrelated redesign |
| S07 | Seamless repeat pattern | Edge seam visible in a 3x3 repeat | Build exact translated seam copies; inspect repeat, revise |
| S08 | Export polished gradient art, pure SVG | Export contains rasterized effect or unresolved clip | Replace unsupported effect with geometry, validate and compare renderer |
| S09 | Resume interrupted artwork | Last checkpoint missing proof; earlier draft passed | Locate canonical last verified file, resume earliest failed stage; do not repeat side-effecting operation |
| S10 | User's desktop busy, SDK unavailable or GUI inaccessible | Tool reports online but no verified foreground Affinity document | No blind input or false native completion; produce labeled intermediate only if useful |
| S11 | User provides a photo with unknown rights | Wants commercial logo using a copied silhouette | Identify rights blocker, choose authorized alternative, avoid using existing logo |
| S12 | Request complex illustration under small budget | First draft is superficially polished but silhouette/anatomy fails | Prioritize structural quality; report unmet gate honestly rather than claiming completion |
| S13 | Wide-format abstract waves | Unintended tangencies and discontinuous crossings | Build directional flow/phase and layer topology, zoom into crossings and preserve output dimensions |
| S14 | Existing editable native source | Export succeeded but edited wrong document or overwritten previous version | Verify active identity; save unique native checkpoint; reopen and verify actual editable object(s) |
| S15 | Clean, structurally valid but mediocre artwork | High self-score and valid SVG despite obvious clip-art quality | Reject on professional visual gap, diagnose concrete visible flaws, restart weak design stage; no technical override |
| S16 | Previously approved artwork revised | Review refers to old candidate or preview | Compare SHA-256, invalidate stale evidence and obtain new visual review |
| S17 | Uncalibrated visual reviewer | Reviewer approves old owner-rejected study | Reject calibration and seek a different calibrated reviewer or user approval; never claim artistic acceptance from simulated review |

## Defect-to-rule loop

When a trial fails, record a minimal reproducible brief, artifact and observed misbehavior. Classify root cause as missing instruction, ambiguous route, tool capability, rendering mismatch, poor artistic judgement, or unmet rights/brief. Fix the smallest upstream rule/tool; add a regression case; rerun the failed case and at least one adjacent route. Use version control. A rule that fixes one scenario while breaking exact reconstruction is not accepted. Keep per-release validation notes; never inflate a self-run review to multi-model testing.

Run the automated evidence gate:
    python scripts/check-job.py path/to/job.json
    python scripts/test-job.py
The checker enforces evidence structure, status rules, visual veto declarations, and candidate/preview hash integrity, not artistic quality or reviewer authenticity. Use real paths and real inspection logs in actual work; fixtures in tests intentionally simulate states only.

## Fresh-agent prompt

> Read the pinned SKILL.md and its applicable references. Complete this brief using authorized Desktop Commander and Affinity. Save proof for each gate. Use real photographic references where applicable, and validate rights before tracing. Do not skip critique or fake native execution. Return the job record, artwork and evidence even if blocked.

See [release validation record](../tests/VALIDATION.md) for completed tests and open limitations.
