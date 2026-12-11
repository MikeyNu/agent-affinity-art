# Native construction workbench

For the documented Affinity SDK 3.3.x CurveBuilder API. You are the artist: choose every meaningful contour; this compiler does not draw from text.

1. Create a stage plan using [leaf example](../assets/leaf-stage-plan.json) as a structure. Coordinates are spread-space pixels, x right/y down, single-page origin (0,0). Verify canvas size and mapping. Objects are named, back-to-front, with fill/stroke names from the compiler palette, width and absolute subpath commands M x y, L x y, C c1x c1y c2x c2y x y, Z. Filled paths must close. For holes check fill rule/winding. Exact brand colours can be applied natively after creation.
2. Compile one stage at a time:
       python scripts/compile-stage.py assets/leaf-stage-plan.json gesture work/v001
       python scripts/compile-stage.py assets/leaf-stage-plan.json silhouette work/v002
       python scripts/compile-stage.py assets/leaf-stage-plan.json colour work/v003
   Each emits native JS and an independent SVG geometry proof. Render the proof, inspect and revise the plan before proceeding.
3. Run [smoke script](../scripts/affinity-smoke.js) first, then generated script via Affinity's verified Script Editor in a matching disposable document. It creates one named layer of editable curves, via documented Crop Marks/Divide Length patterns. Separate versioned docs or hide previous stage group; do not stack full stages blindly. Inspect actual z-order, default caps/joins, coordinates and holes. No script opens/saves files or changes settings.
4. Refine actual Affinity artwork using Node, Move, Fill, Stroke and layers; save and export natively, compare to independent renderer. If SDK unavailable, import staged SVG into Affinity and edit, or label intermediate honestly. Don't claim runtime success from Node syntax check.
5. Native gradients, clips, Booleans, variable pressure, typography and live primitives are outside the limited compiler grammar. Use real native tools or separately verified documented SDK methods.

Curve planning: use tangent handles at extrema, about 0.5523 times radius for a circular quadrant; sculpt handle lengths and directions for actual contour. A long straight portion needs no tiny nodes. For taper, build a closed ink shape around the intended centerline. For a genuine corner use a cusp, not an over-smoothed spline. Inspect the contour at large and tiny size. Build meaningful subparts, not pixel contour noise.

API: [Crop Marks](https://www.affinity.studio/help/scripting-tutorial-crop-marks/), [Divide Length](https://www.affinity.studio/help/scripting-tutorial-divide-length/). Both document the specific geometry and command patterns. SDK runtime is beta and must be smoke-tested on the installed version.
