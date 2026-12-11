# Professional vector study: turn observation into a drawing decision

Use this reference when choosing what to inspect or why a revision is failing. Do not load an entire research corpus into a production task. Select three relevant peers for the specific brief, then use the smallest applicable lesson below. Research provenance and study results are recorded in tests/RESEARCH-1000.md; the private reference corpus is not a stock asset library.

## 1. Choose a comparable professional standard

Compare purpose, subject complexity, destination size, rendering style and expressive intent. Use an anatomical or mechanical reference for structure and an authored illustration for craft. These references answer different questions. An outline icon can show useful reduction, but cannot establish professional quality for a character scene. A publication cover can teach hierarchy, but its print detail may fail inside a small app card. Learn the relationship, not the artist's signature shapes.

Professional provenance is not a defect exemption. Record what survives, what fails, and the conditions under which an approach works. Do not adopt a source's stray tangent, ambiguous arrow, illegible microdetail or invented physical connection. Reject color/scale variants from distinct-work counts. A different filename or SHA does not establish a different composition.

## 2. Start with meaning and topology

Write the main action as a concrete relationship: hand grips handle; foot carries body; tube feeds flask; engine produces exhaust; light reaches specimen. Draw those relationships before adding surface decoration. Define which shape is in front at each contact. Leave a readable gap where parts must remain separate. Give the viewer a clear overlap where parts must connect. Avoid the accidental third state of almost touching.

The study's MP0001 dumbbell grip and MP0006 camera mount make support paths explicit. VJ047's laboratory tubing and clamps, VJ048's microscope, and VJ064's cyclist make functional relationships useful inspection targets. Their exact contours are not templates to copy. Use a named enlarged crop of the corresponding high-risk contact in your own work, then verify it again at the actual output size.

Do not impose literal mechanics on every symbol. Lucide LU013 deliberately leaves a head contour open and LU028 omits a bowstring; closing or completing these would damage their reduction. Judge whether an omission is intentional and whether the requested meaning remains clear. A pictogram, a plausible product drawing and an expressive editorial metaphor have different contracts.

For planes and constructed objects, share vertices and plane vectors. A top face, glass slide and inset panel intended to be coplanar should agree on direction. Derive points from `origin + u*a + v*b`; do not guess each corner independently. For figures, establish the gesture, head/torso/pelvis relation, joint landmarks and supporting limb. Mechanical symmetry is not a substitute for a convincing pose.

The fresh seedling trials exposed a further limit: a convincing hand-held lens did not make the entire figure convincing. One inactive hand emerged from a shirt hem without a readable arm route; another figure's cream stripes merged with its skin and erased the torso/arm boundaries. Follow every visible extremity through deliberate anatomy or occlusion, including the inactive side. Establish thigh, knee, shin and foot as one supported gesture. Then inspect garment/skin separation at target size before adding pattern. These are observed construction failures, not a rule that all limbs must be visible or that all skin needs an outline.

The fresh icon trial also exposed a zero-clearance document/arrow contact. A 2-unit document stroke centered at y=12 reached y=13; a round arrow cap centered at y=14 also reached y=13. Separate centerlines did not create separate painted shapes. Inspect stroke envelopes and cap radii, then confirm the gap in the actual 24px render. Choose a visible gap or a meaningful connector instead of an accidental endpoint tangency.

## 3. Spend detail where it changes recognition

Large silhouette and diagnostic features must survive the minimum display size. A thin rope, a fingertip, a tiny keyboard grid or a facial crease may disappear first. MP0052's thin jump rope weakens in a 64px stress reduction; VJ043's RAM contacts and VJ040's keyboard keys become texture. This is a limitation of that reduction, not proof the original was designed for 64px.

Decide whether the disappearing feature is essential. If essential, simplify adjacent detail, enlarge the gap or feature, make a separate optical-size version, or state a larger minimum size. If incidental, let it disappear or remove it. Do not add every familiar feature of an object simply because the SVG can contain more paths.

Match families by optical weight and shape grammar, not equal path count. Lucide's 24px outline rules are specific to that system; IBM pictograms and Microsoft colored emoji have different intended weight, scale and surface treatment. A filled accent is not inherently wrong inside an outline family, but it must fit the explicit family contract and remain balanced at the destination size.

## 4. Use value, edges and shading to explain form

Establish a dominant mass, supporting shapes and sparse focal accents before small highlights. Keep the highest contrast near the important action. Use overlap, shape and value separation before adding outlines everywhere. Use gradients only when they help explain a rounded or translucent volume in the chosen style. Broad shape-attached gradients can be coherent; a gradient applied indiscriminately to unrelated parts is not material design.

Keep a limited set of edge conventions. A cut edge, rounded casting, soft fabric fold and glass rim should not all be represented by the same arbitrary highlight. Check highlights against silhouette boundaries with a real clip or shared geometry. Review the unshaded silhouette and the full-value arrangement when polish is hiding poor form.

Intentional graphic lighting may differ from physical lighting. MP0004 uses a repeated architectural rim convention; treat that as a stylistic system rather than a physical light simulation. Decide which contract applies to the requested work.

Supplemental authored poster studies add a higher conceptual bar: Favre's Birdman uses a winged cast shape as the idea, while her Moonlight composes two faces through positive and negative shapes. DKNG's Leon Bridges poster uses a dominant canopy direction and shared planes; its beach poster uses shadows and tracks to establish a scene with very few objects. These were inspected as published raster previews, not native vector paths, and are not counted in the 1,000 SVG works. Their transferable lesson is to make composition, viewpoint and shape relationships carry the concept before adding texture.

## 5. Inspect at three levels and close the loop

1. Whole composition: read the idea, gesture, hierarchy, balance and negative space without enlarging individual details.
2. Actual destination size: inspect a separately rendered native-size PNG. State the pixel size. Label extra stress reductions separately. A fit-to-chat screenshot is not a calibrated pixel-size view.
3. Named detail: inspect the meaningful joint, gap, tangent, silhouette transition, clipping edge or material cue at 2x to 8x. Re-render vector source. Enlarging a small PNG cannot reveal the original path quality.

Use `inspect-svg.py` to apply identical regions to before/after sources with the same viewBox. A central automatic crop can miss the grip, tire or blade entirely; choose the region after viewing the whole image. The tool's fitted inspection sheet is a navigation aid. Open its individual detail PNGs and native-size proofs for the judgement.

Record `location -> visible defect -> likely construction cause -> precise change -> observed result`. Return to the whole image and target size after each repair. Do not retain a microscopic improvement that damages the silhouette, expression or overall hierarchy. If two revisions do not improve the same defect, return to the earlier construction decision rather than accumulating patches.

## 6. Keep aesthetic and functional checks separate

An attractive QR-like pattern has not been decoded. An upward graph with a leftward arrow may communicate the wrong direction. A polished podium whose tallest column carries the wrong ranking may be semantically wrong. MP0098, MP0054 and MP0097 prompted these distinctions in the study. For functional diagrams, symbols, charts or marks, separately validate the information and function. Do not count decorative resemblance as correctness.

## 7. Judge readiness for this brief

Use a specific comparison and defect verdict. Do not average numerical self-ratings into professional acceptance. A major semantic, anatomical, contact, fidelity or scale failure vetoes readiness. Distinguish a straightforward commercial spot illustration from a distinctive editorial commission; each can be well executed, but the latter needs a stronger original concept. Do not claim expert or client approval from the fact that agents agree.

Independent fresh-agent reviews are useful formative evidence. They remain limited by the reviewers' visual judgement and the sampled tasks. Keep technical pass, self-assessed readiness, independent review and user acceptance visibly separate. Save the exact reviewed versions and hashes. Never count a downloaded, rendered or indexed image as visually studied until an agent actually viewed it and recorded an image-specific observation.

## Primary guidance and applicability

- [Lucide design language](https://lucide.dev/contribute/icons/design-principles): system-specific icon spacing, strokes, optical balance and reduction. Apply when matching that family, not to all illustration.
- [GOV.UK illustration](https://brand.design-system.service.gov.uk/illustration/): a concrete brand's construction, gesture and scene guidance. Its style restrictions are local to that brand.
- [Adobe distinct vector submissions](https://helpx.adobe.com/stock/contributor/submit-your-content/submit-distinct-content/distinct-vector-and-illustration-submission-best-practices.html): useful discipline for distinguishing new concepts from trivial variants.
- [Adobe vector creation practices](https://helpx.adobe.com/stock/contributor/submit-your-content/submit-vectors/vector-creation-best-practices.html): destination-specific export requirements. Preserve editable source when a delivery copy must outline strokes.
- [DKNG process](https://www.dkngstudios.com/faq): concept development and shared art direction before finish. Do not infer that greater detail alone creates a stronger concept.
- [Malika Favre's film work](https://www.malikafavre.com/pages/movies): composition, cinematic viewpoint and shadow as storytelling. Study the idea and relationships, not a signature design to reproduce.
