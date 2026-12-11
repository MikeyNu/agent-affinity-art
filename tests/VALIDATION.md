# Validation record: v2.0.0

This is an SVG-first refactor. Earlier 1.2.0 results and original rejected studies are preserved in repository history at commit 4a898f5085229c61825478f83a7fcfae45a6598c. The previous 65 automated tests and five read-only behavioral trials did not demonstrate professional visual competence. Owner rejection of the bird/runner studies remains binding. The educational dashboard was created by direct editable SVG geometry, rendered and revised, but was not independently artistically approved. See [artistic audit](ARTISTIC-AUDIT.md) and [scenario testing](../references/scenario-testing.md).

Current release: executed SVG-only geometry, compiler, route, visual-review evidence, review sizing and structural lint regression suites. See the actual runs below. The lab and previous studies are not professional artwork examples. Independent blinded visual calibration and live original artwork acceptance remain outstanding until observed. No proprietary editor or desktop connector requirement.

## Executed v2.0.0 regressions, December 11, 2026

Environment: fresh Windows Git clone on the authorized desktop, Python 3, installed Playwright Chromium and Pillow 12.2.0. All new construction and rendering ran from SVG/JSON and Python; the previous graphics editor was not used. Desktop Commander served only as the transport to the authorized workstation for these particular tests, not as a skill dependency. No additional software was installed.

| Test suite | Last run |
|---|---:|
| Geometry and mathematics | 30/30 |
| Stage compiler | 18/18 |
| Acceptance record and bundle integrity | 32/32 |
| Review sizing and input validation | 8/8 |
| Route loading | 5/5 |
| SVG structural and path grammar checks | 19/19 |
| Total | **112/112** |

Final tested implementation commit: `c508cbd2ab06b1adb9b83be221018eb820071d36`. The test runner completed successfully. The earlier refactor commit `4d19e8a45f029ef04b1b8e7135409c6239d5ba5a` passed 94 tests, compiled all three leaf stages and the geometry lab, linted all four SVGs, and rendered the lab at 960 x 480 via Chromium.

## Actual visual/functional observations and revisions

1. The initial lab render showed the lower-middle shadow extending outside its rounded base, and the leaf vein exceeded the intended contour at its ends. SVG structural lint alone did not catch this. Replaced manually repeated clip coordinates with a compiler group `clip_to` operation derived from its actual base shape; shortened the vein. Added exact geometric-boundary, fill-rule/transform, wrong-target and ID namespace regressions. Fixed integer serialization at precision zero, signed curvature continuity, and closed-run fitting behavior. At commit `1d099f9f3091db3937fc1904b8f9c42b27add98a`, all 104 tests passed. Compiled and linted the namespaced lab; inspected a new 960 x 480 browser render, confirming rounded clipping without the visible spill and a contained leaf vein.
2. CairoSVG was not installed. Updated review-sheet.py to use the common browser or Cairo backend, rendering each requested pixel size once and compositing with Pillow. The final test run produced and visually inspected the lab review sheet on white/dark backgrounds at long edges 96, 240 and 480 px (2:1 source, exact render sizes 96 x 48, 240 x 120, 480 x 240). A local two-image randomized blind-pack smoke test also generated neutral review cards and a private mapping; one card was inspected. This tested pack generation, not an independent reviewer.
3. Revalidated and rendered the previously created educational dashboard SVG from the authorized user workspace at 1560 x 960 using the browser-only pipeline. No structural errors; one expected live-text compatibility review warning. Inspected the rendered result and confirmed the earlier composition was preserved. The file was not modified or uploaded to this repository. Its character modelling and typography limitations remain; this is a compatibility regression, not an artistic acceptance or a new illustration trial.

## Limitations and next validation

- No CairoSVG second-engine comparison was run because the dependency was unavailable; the browser path and browser-backed review sheets were exercised successfully. Renderer parity is a job-specific check.
- Geometry fixtures demonstrate mathematical operations, clipping and actual rendering, not a professional art standard. The old rejected bird and runner remain negative controls. Independent blinded calibration using actual professional examples, and fresh-agent original illustration creation trials with the new SVG-first skill, have not yet been executed. No claim of improved artistic quality or full battle testing is made based on test counts.
- Pure SVG is the default; explicit target fonts and renderer behavior still need verification. Offset ribbons and fitted curves are approximations and require visual judgment. The evidence checker verifies recorded state and bytes, not the authenticity or aesthetics of reviews.


## v2.1.0 usability release

Final tested implementation `0fbc8a990a37bb779cb8ec5209530f3b93de9fc3`. All 125 tests passed on the Windows clone: compiler 18, geometry 30, job acceptance 32, review 8, route 7, SVG validation 19, workbench 11. Actual workbench job creation, candidate/peer comparison, themed-icon proofs and illustration revisions were exercised. Two fresh-agent production attempts were blocked by account usage limits before work began. Detailed measured route burden, render timings, same-author visual findings and remaining artistic-validation limitations are in [USABILITY.md](USABILITY.md). No commercial approval or independent-agent outcome is claimed.
