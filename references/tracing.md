# Reference-assisted construction and selective tracing

This route is a drawing technique, not automatic pixel tracing. Use it when a recognizable natural subject, person, pose, animal, product or physical object must be convincing, especially when working from an unfamiliar subject. For abstract geometry or simple system icons a reference search may be unnecessary. For an exact user-supplied reference, use that source rather than replacing its composition.

## 1. Find a usable reference, not an existing finished design

Search for real photographs (species + profile/full body/flight, subject + pose + viewpoint). Prefer 3–6 candidates where time permits; evaluate silhouette, pose, visibility of attachment points, lighting, perspective, source quality and intended use. Choose a primary image for geometry and optional supporting anatomical references, never splice incompatible camera views. Avoid reference art that already solves the logo or illustration. For a bird logo, use a photo showing beak, crown, torso, wing and tail in a strong shape. For a person, find a readable full pose, visible joints and a clear gap between major limbs. A confusing or foreshortened pose is a poor source for a tiny logo. Do not guess invisible geometry: use a supporting reference or choose a better view.

Open and actually inspect the image at sufficient resolution. Verify rights on the original source page, not the image search thumbnail. User-owned/authorized, verified CC0 or public domain are preferred for commercial derivative work; CC BY requires appropriate attribution, CC BY-SA may impose share-alike, NC/ND are not default commercial adaptation sources. Stock terms may restrict logos/trademarks. A photographic model may have separate likeness rights. Do not promise trademark clearance. For a logo, use multiple natural references as appropriate and develop distinct shape language; do not simply copy an existing logo. Record URL, creator, licence, permitted use, viewpoint and why selected. If rights are unknown, do not trace the image for a delivered derivative. Use it only as permitted for study or substitute an authorized source. Keep private references in the user workspace, not the public skill repository.

## 2. Establish a registered reference layer

In Affinity Vector Studio:
- Set final artboard aspect ratio and units first. Use File > Place, preserve aspect ratio, fit the photograph to the intended working area. If cropping, record crop and coordinate mapping. Never stretch the subject to fit.
- Rename group REFERENCE / source, place it behind the art; lock it in Layers and reduce opacity to approximately 30–50% when drawing. This is a starting point; toggle full opacity for inspection.
- Create a separate CONSTRUCTION layer. Mark origin, outer bounds, primary axis, large masses, joints/attachments, characteristic contour extrema and meaningful negative spaces.
- Map coordinates consistently. Use actual canvas coordinates or normalized positions in a known crop; don't confuse screenshot pixels, desktop coordinates, artboard units and original photograph pixels. Verify origin and scale before native commands.
- Export a clean native source without visible reference imagery. For strict vector deliverables use a separate clean export document/copy if necessary; hidden images must not be embedded in the final SVG.

## 3. Draw through the subject

Use gesture and primitive volume rather than tracing the perimeter all at once. For a bird: skull ellipse, torso mass, wing axis and wedge, beak wedge, tail direction, feet if essential. For a person: head, shoulder/hip axes, ribcage, pelvis, elbows/knees, hands/feet, gesture and support. Mark foreground/back parts. Separate masses at real joints and overlaps. Avoid a flat collection of disconnected shapes.

## 4. Classify the contour before placing nodes

Read the silhouette as a sequence of large shape events. Label landmarks:
- KEEP: identity-defining landmarks, genuine corners (beak tip, heel, angular joint, wingtip), extrema and occlusion breaks.
- SIMPLIFY: long continuous anatomical surfaces or clothing contours; use a single coherent curve or meaningful straight segment between essential landmarks.
- OMIT: feather serrations, tiny fabric wrinkles, hair strands, shadows mistaken for edges, blur, compression noise, incidental bumps.
- REDESIGN: accidental near-tangents, tiny negative spaces, weak posture cues, details that disappear at target size; only stylize beyond reference when the brief permits.

Make the first perimeter with few anchors. Click at genuine corners, drag tangents for smooth segments (Pen P). Place anchors at extrema, inflection/curvature changes and attachment landmarks; fewer nodes is a consequence of purposeful shape design, not an arbitrary target. A beak tip can stay sharp; its crown, breast and shoulders should be continuous where physically appropriate. Do not round every corner. Select Node A, adjust handles and remove redundant anchors one at a time; compare shape after each edit. Collinear handles often provide tangent continuity, but handle lengths and curvature still need visual evaluation. Where supported, use Show Curve Energy to identify unintended curvature spikes. Do not smooth away an elbow/knee or erase the negative gap that makes a pose readable.

Build closed fills for masses, join adjacent shapes with Boolean Add/Shape Builder when they form one silhouette; preserve original part groups for editing. Subtract genuine holes rather than painting background-colored shapes. Inspect crossing order and boundary joins; repair slivers, self-crossings, gaps and unwanted cusps. Keep a separate clean silhouette checkpoint.

## 5. Simplify at delivery size

Hide reference and construction. Fill silhouette black, view at actual target size (e.g. 16/24/48 px logo and 256 px proof). Compare with full reference, using aligned toggle or an overlay with actual matched aspect ratio. Check identity, proportions, gesture, negative spaces, corner necessity and optical balance. If a photo-faithful detail hurts small-scale legibility, remove it deliberately; record the design reason. For logo silhouette, favor strong closed masses, an intentional neck/wing transition, readable beak/tail and few meaningful cutouts. Avoid feet or twigs as tiny incidental protrusions unless the perch is integral. For people retain believable shoulder, elbow, wrist, knee, ankle connections and a recognizable action; don't convert articulated limbs into generic disconnected capsules.

## 6. Stylize and shade after silhouette approval

Use a style contract (flat, monoline, geometric, editorial, ink, etc.). Build intentional colour regions inside the mass, not a photorealistic mosaic of tiny patches. Align shadows with form; draw simplified wing/cloth edges, add selective eyes/face/hand cues at appropriate scale. Use clipped child fills for shading. Preserve a clean negative-space version, reverse version where appropriate and transparent export. Human figures: trace pose and proportions, then design face, clothing and character as the brief allows; do not infer identity or invent anatomical features from shadows.

## 7. Required tracing evidence

A reference provenance record; selected photo and rationale; registered guide/landmark proof; contour decision notes (KEEP/SIMPLIFY/OMIT/REDESIGN); silhouette without reference; colour or final style; same-scale overlay/toggle proof and tiny-size check. At least one documented visual revision unless exact conversion only. Reviewers should compare recognizable features, not demand pixel-identical overlap for a stylized logo. For exact recreation use the agreed landmark tolerance instead. A valid SVG with photographic jaggies is a failed tracing result.

## Auto-trace is not the default

Affinity has Image Trace in supported versions. Its threshold and fitting tolerance may be useful for authorized exact conversion, but it can faithfully reproduce noisy or over-detailed contours. Do not use it as the final-art shortcut for stylized illustration. Use deliberate Pen/Node reconstruction; if an auto-trace seed is specifically allowed, simplify/rebuild it, inspect editable curves, and remove hidden raster/stray shapes. Verify the installed feature before assuming it exists.

## Study references

- [Affinity vector drawing](https://www.affinity.studio/features/vector-drawing)
- [Placing content](https://www.affinity.studio/help/media-place-images/)
- [Layers panel](https://www.affinity.studio/help/panels-layers-panel/)
- [Vector Studio shortcuts](https://www.affinity.studio/help/workspace-shortcuts-vector-studio/)
- [Image Trace](https://www.affinity.studio/help/object-control-imagetrace/)
- [Creative Commons FAQ](https://creativecommons.org/faq/)
- [CC0 kingfisher photograph](https://commons.wikimedia.org/wiki/File:00A17_common_kingfisher_Adatt_Kole.jpg) by Drsssuresh1961.
- [Running pose sequence](https://commons.wikimedia.org/wiki/File:Athletes._Running_LCCN2009630519.jpg) by Eadweard Muybridge, 1881, Library of Congress, public domain.
