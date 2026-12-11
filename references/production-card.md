# Production card: get to visible art quickly

Use this compact operating guide with your selected style sections. The full reference library is available when a specific problem requires it. This card does not relax the visual bar.

## 1. Make the task executable

Identify purpose, exact deliverable(s), size and target renderer, fidelity vs invention, style, authorized sources and minimum display size. Choose the shortest viable path:
- Small constrained asset or family: combine thumbnail/gesture/silhouette/geometry/value checkpoints into one or two contact sheets with clearly labeled stages and observed decisions. For a fixed outline icon, test actual outline and mass/negative space, not a mechanically filled black copy. Use one source/build script and one family proof, not separate reports for each icon.
- Original substantial illustration: three genuine concept/composition thumbnails, then visible gesture/mass, silhouette, large geometry, values/colour, details and actual-size proof. For a multi-asset scene develop the highest-risk character/object or one exemplar card first; resolve it before multiplying complexity.
- Scoped repair/exact conversion: use existing approved source and a matched before/after or overlay, preserve unrelated geometry, only relevant stages.
In every route review actual images, document defects and corrections, preserve versions and user feedback. Do not invent a required stage just to complete a form.

Use the authorized workspace. The optional workbench creates the folder structure in one call:
    python scripts/workbench.py init path/to/job --route A --brief "Requested asset and constraints"
Read SKILL.md first, then this route packet. No need to open the same full references again. If unavailable use normal filesystem and renderer tools.

## 2. Build a visual contract before coordinates

For original art inspect at least three comparable professional images or approved peer assets from the target system (not generic stock art or old rejected examples). Record source/creator, what you actually see, and a transferable rule. Subject photo is for anatomy, quality reference for craft; rights matter for traced derivatives. Decide creative premise, key landmarks and silhouette, large/medium/small shape hierarchy, line/colour rules, light, target scale and what makes it distinct. Use supplied style/layout when fidelity is required. Compare alternate thumbnails before selecting. Do not write an essay when a few specific visual rules suffice.

## 3. Draw in short visual feedback cycles

Use local coordinate frames for objects/characters, shared anchor coordinates, editable semantic groups and unique IDs. Build large shapes before small. Draw closed fills for masses; open strokes with fill=none for ink/guides. Select meaningful corners, extrema, attachment points and negative spaces; align incoming/outgoing handle directions at smooth joins, preserve genuine cusps, inspect signed curvature if a smooth join still looks lumpy. Use mathematically defined arcs, transforms, shared vertices and clipping when they make the shape easier to control. Do not generate thousands of points, trace compression noise, mirror anatomy blindly, or use repeated circles as a substitute for hair and organic contour design. Direct SVG is often quickest; use geometry helpers/JSON compiler for repetitive or precise geometry, not as a mandatory intermediate. See targeted reference table below. Review real draft early before committing to complex detail.

For precise reference mapping: use crop-to-destination uniform meet/slice transforms and named landmarks; draw reference overlays separately, not inside pure final SVG. For shading clone the base silhouette to clip, or use compiler clip_to. For text use actual font/render metrics and explicit safe areas. For icon family use consistent viewBox, stroke/joins, optical weight and negative space; keep semantic labels in integration.

## 4. Review actual work, then revise

Generate a family/scene proof with the optional workbench, e.g. from repository root:
    python scripts/workbench.py proof path/to/job --svg exports/a.svg exports/b.svg --peer references/peer.svg --sizes 16 24 48 --profile icon --viewbox 0 0 24 24 --label v001
It batches candidate/peer renders in one browser process where available, produces separate previews, size-comparison sheet and output hashes; it does NOT mark anything visually inspected or approved. Use --backend cairo only if installed. For currentColor icons add --theme-current-color with white/dark backgrounds to simulate light inherited color in dark cells. This does not modify source bytes or replace actual target CSS testing. Reviewers must actually view clean art, isolated high-risk parts, full and intended small sizes, relevant backgrounds, and matched professional examples. Keep one evidence sheet for a related family, rather than opening each tiny icon in a separate process. At 100% zoom inspect target size.

Critique exact visible regions, not adjectives: state what's wrong, observed professional comparison, root cause, concrete fix and before/after outcome. Repair structural issues first; redraw weak concept if two repairs fail. Do not accept generic clip art, disconnected anatomy, weak silhouette, random gradients, bad optical weight, clipping/collision or unconvincing expression because XML is valid. At least one deliberate compared revision for new art. Save before/after, not merely promises. A single contact sheet can evidence multiple real stage decisions; every applicable gate still needs an observation.

## 5. Delivery gate (do not guess)

Run actual SVG linter and render final bytes. Preserve source, deliver SVGs + preview(s), optionally build script. One local job.json may reference shared stage proofs; copy outputs from the generated manifest only after confirming requested dimensions and actual target rendering, then set target_render_verified only for observed outputs. Use checker when claiming review-ready/accepted. Do not spend production time manufacturing paperwork or scores. Use explicit partial/blocked/rejected when actual evidence or artistic quality is missing.
- Review-ready: actual images, three matched benchmark comparisons for new art, precise critique/revision, no P0/P1 or unresolved quality gap, no generic clip-art appearance, grounded rubric (each applicable dimension at least 3, mean at least 3.5).
- Accepted: additionally independent calibrated visual review of exact output bundle or explicit user approval of that version. Hashes bind review to actual bytes; user rejection vetoes. No self-certification, fabricated reference viewing, or claiming professional acceptance from tests. Actual work and honest report outrank forms.

## Targeted deep references (load only for relevant decision)
- Mathematical handles, fitting, offset ribbons, transforms, projection: [svg-math.md](svg-math.md)
- Markup, clipping, gradients, compiler schema, rendering: [svg-construction.md](svg-construction.md)
- Gesture, anatomy, shape/line/lighting decisions: [fundamentals.md](fundamentals.md)
- Full stage protocol and evidence: [workflow.md](workflow.md)
- Real professional visual references and defect-to-repair comparisons: [visual-standard.md](visual-standard.md)
- Full acceptance rubric and job record: [qa.md](qa.md)
- Photo-guided construction: [tracing.md](tracing.md)
- Test protocol and failure cases: [scenario-testing.md](scenario-testing.md)
