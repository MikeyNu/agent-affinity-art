# Artist fundamentals: think in forms, not paths

Use this as a drawing decision system. The values below are working heuristics, not universal aesthetic rules.

## Observation and concept

Extract 5-10 identity features from references: overall aspect, mass distribution, distinctive contour breaks, internal landmarks, material, hue, light and mood. Separate what must remain accurate from what can be stylized. Compare relationships (head vs torso, wheel vs body, angle vs horizon) rather than isolated coordinates. For a new design, choose a visual metaphor and a focal hierarchy. Assemble only relevant licensed or user-provided references. Study real structures, not only stylized art, to avoid repeating another artist's errors.

Create thumbnails using two to four gray masses. Test diagonal movement, central/offset compositions, asymmetry, negative space and crop. Establish a dominant mass, a secondary mass, and accents; unequal sizes and intervals usually feel more designed than evenly spaced clutter. Use leading curves and edges to guide the eye. Strongest contrast and densest detail go near the intended focus; make supporting elements quieter. Treat figure-ground separation as a design problem, not a background colour choice. Do not use gradients, effects or text at thumbnail stage.

## Gesture and flow

Find the dominant directional axis, then subordinate axes. Use a few confident C, S and straight lines for organic movement. A flow line should connect the masses along their longest axes and reveal rhythm. Counter-tilt shoulder and hip axes where plausible; place the support foot/contact point under the centre of mass for stable poses. For cloth, water, hair, ribbons and botanical forms, plan the underlying tension, origin, direction and branching before adding contours. Use straight-against-curve opposition; avoid uniformly symmetrical sausage shapes unless intentionally stylized. Gesture is not contour tracing.

## Primitive blockout

Think three-dimensionally even for flat output. Use spheres/ellipses for round masses, tapered cylinders for limbs or stems, boxes/wedges for rigid forms, ribbons for flat twisting shapes. Mark central axes and cross-sections to orient each volume. Draw through overlaps on a hidden guide group. Align attachment points and foreshortening; compress visible lengths rather than randomly scaling a limb. For objects, use a bounding box and consistent ratios, align axes, then carve bevels/holes. Observe perspective: choose orthographic, 1-, 2-, or 3-point; preserve coherent vanishing directions. Isometric uses a consistent parallel projection, not mixed vanishing points. Use occlusion, scale, overlap and cast shadows to signal depth.

Before proceeding, compare landmark positions against canvas normalized coordinates (0 to 1). Identify major silhouette points and negative spaces. If a part cannot be understood without linework, fix the mass.

## Silhouette and shape language

Use round forms for softness/approachability when suitable, angular forms for directional energy, square forms for stability; context can invert these associations. Design variations in big/medium/small forms and short/long edges. Distinguish shape from its details. Temporarily render as a solid monochrome shape. Look for awkward tangents: two edges that almost touch should intentionally overlap or separate; contour junctions should describe believable attachment. Test both positive and negative space. In a complex group, check each significant subject independently and in context.

For precise contours, start with extrema and changes in direction. Place nodes at deliberate landmarks, with long smooth handles aligned along the tangent. A smooth join generally has collinear handles; equal lengths are not required. Add nodes only when a shape truly needs another degree of freedom. At cusps use independent or zero-length handles. Don't straighten a curve by adding tiny segments. Inspect at enlarged size for kinks, self-crossings, unwanted flat spots, asymmetrical handles and accidental corners. Preserve intentional corners; a circle is not the default solution for every curve.

## Stroke or fill?

Use strokes for construction guides, directional motion, schematic edges, line illustration, and UI line icons. For variable-width ink, construct a closed outline around a centerline; see [SVG mathematics](svg-math.md). Use closed filled paths for silhouettes, surfaces, cast shadows, colour areas, and brush shapes requiring precisely sculpted edges. For flat illustration, avoid outlining every object; separate surfaces through values or hue. For ink, a useful initial width ratio is outer or overlap edge 1.0, interior structure 0.55-0.8, fine accents 0.25-0.45. Modify based on size and subject. Thicker at contact/overlap and nearer forms, thinner where form turns into light or recedes. Omit a line when a fill edge already communicates it; avoid doubled borders. Taper the beginning/end, use short strokes for local detail and long coherent curves for flow. In a monoline UI family, override variable width with consistency except optical corrections. Inspect stroke joins, caps, miter spikes and alignment. Expand complex variable-width strokes only on a duplicate if export needs filled outlines.

## Colour, value and lighting

Start with neutral value groups: dark, middle, light. Read the silhouette and hierarchy in grayscale. Establish a focal accent and restrained supporting hues. Choose palette by role: background, dominant, secondary, accent, dark ink, light, shadow; a single subject may need fewer. Value contrast usually matters more for readability than hue contrast. Choose complementary colours for emphasis or related hues for harmony; avoid automatically saturating everything. Vary hue, value and chroma intentionally, not by random hex codes. For UI, adopt existing tokens. For screen work use sRGB unless specified; for print ask for the output profile.

If representational, choose a single principal light direction and an ambient fill assumption. On a sphere the light faces source, a curved terminator marks the transition, and a cast shadow follows the receiving surface. Cubes have plane-dependent values; cylinders have longitudinal turning values. Shadow family should normally remain distinct from lit family; reflected light is subordinate to direct light. Contact/occlusion shadows belong at intersections, not as uniformly offset drop shadows. Specular highlights depend on surface and viewer, not a generic white stripe. For cel shade use clean clipped shadow shapes; for realistic vector, use layered gradients along curvature or mesh-like constructions if supported and exportable. Keep cast-shadow direction consistent. Soft edges for gradual turns, hard edges for sharp plane changes or cast shadows near contact. Use purposeful material cues: matte broad transitions, polished metal narrow contrast/reflection bands, glass controlled edge highlights and transmitted/refracted forms. Avoid meaningless gloss.

## Detail and stylistic integrity

Build large to small. Design repeated motifs as families, not identical stamps except when repetition is intended. Use restraint: fewer stronger detail clusters beat a uniform sprinkling. For hand-made styles use pressure/taper, variable intervals, selective hatching that follows the surface, modest curvature variation and intentional edge irregularity. Random jitter is not hand-drawn quality. Preserve negative space around the focal point. Mirror for fresh proportion judgement, inspect zoomed and at delivery size; check grayscale and transparency. See [research index](sources.md) for the basis of these principles.
