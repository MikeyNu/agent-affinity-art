# Reference-guided vector construction

Trace for structure, not surface noise. This technique is useful for logos, people, animals, poses, products and likeness reconstruction. It is not automatic image vectorization and not permission to copy another artist's finished composition.

## 1. Choose the reference
Use user-supplied art if fidelity is requested. For unfamiliar real-world subjects search several photographs: profile/full body/clear lighting/pose. Inspect actual image and original source rights. Prefer a clear negative space and readable attachment points. Select primary pose and compatible secondary anatomy views. Do not splice incompatible perspectives or guess occluded limbs; choose better reference. Record source, creator, licence, permission and rationale. Public image search does not grant derivative rights; prefer authorized/public-domain/CC0, check attribution and derivative restrictions, trademark/likeness concerns. Do not use another logo as tracing template. Professional artwork is a separate study-only visual benchmark.

## 2. Register geometry
Keep photo in references/, not final SVG. Establish source crop (x,y,w,h), destination bounds and map via [SVG math](svg-math.md). Use uniform fit or deliberate crop, never stretch without reason. Place landmarks in normalized coordinates. Store a separate overlay proof (raster is permitted only in review, not in deliverable). For SVG work, make a translucent reference overlay in a separate trusted local HTML or PNG comparison using image tools, or inspect aligned side-by-side. Record mapping and compare landmark distances in intended output units. Avoid confusing original photo, viewport screenshot and local coordinates.

## 3. Draw masses and silhouette
Mark action line and major axes. Bird: skull, bill axis and wedge, torso, wing root, tail direction, feet if needed. Human: head and feature axis, shoulder/pelvis counter-tilt, ribcage, elbows, wrists, knees, ankles and contact. Product: perspective/orthographic planes and joining edges. Draw primitive masses and hidden structure in work file, then identify essential silhouette events. Classify:
- KEEP: characteristic landmarks, actual corners, extremal points, occlusion and negative gaps.
- SIMPLIFY: long smooth surface, fabric, hair mass, feathers; use deliberate lines or cubic runs, meaningful straight-vs-curved rhythm.
- OMIT: tiny wrinkles, feather serrations, compression noise, blur, surface speckles, incidental background artifacts.
- REDESIGN: weak tangencies, awkward gaps and too-small detail only when stylization allowed.

Build outer filled path with purposeful anchors and tangent controls. Use a cusp at genuine corners. Use smooth_points or fit_cubic from selected landmarks as initial math, then inspect and adjust. Use few enough curves to express shape, not a fixed point target. A smooth but generic outline is not sufficient. Compare black silhouettes at matched scale and overlay to reference. Join part shapes by shared contours, actual compound geometry or overlap with no visible seam; don't paint fake holes. Preserve anatomy and negative spaces. For photo exact recreation use agreed landmark tolerances instead of removing meaningful traits. For expressive likeness adjust silhouette rhythm without copying every pixel. Never trace or publish third-party art with unknown rights.

## 4. Internal anatomy, style and colour
Establish face/torso/limb axes and visible masses before features. For faces mark eye/eyebrow spacing, nose, jaw, cheek, ear, hairline; align eyes with head tilt and gaze. For hair build overall silhouette then medium clumps and selective accents, vary size/direction by growth; no random circles. For hands use wrist, palm, thumb, finger grouping, grip/contact and foreshortening. For books/devices/blocks map corners, shared edge projections and actual contact. Separate layers by subject. Design purposeful colour regions and shadow planes; use gradients where appropriate. Simplification means preserving identity, hierarchy and energy, not removing everything. Test shape readability and fidelity in silhouette and colour. Add meaningful detail only after structural passes.

## 5. Evidence
Record provenance, registered landmark plan, contour decisions, silhouette with reference hidden, isolated colour art, matched-scale overlay/toggle, actual-size view, before/after revision and professional comparisons. No claim of a visual review without actual viewed images. Use [negative calibration audit](../tests/ARTISTIC-AUDIT.md) to avoid repeating earlier failed shapes. Use original/reference images only as permitted, never embed reference bitmap in final pure SVG.
