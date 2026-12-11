# Professional vector research audit

Completed December 11, 2026. Research supports specific instruction changes; the separate usability study tests whether those changes help agents produce viable art.

## Executed study

Exactly **1,000 eligible SVG works** received an actual visual survey and an individual written observation. Three research agents split the corpus into 300,300 and 400 counted works. Each surveyed work was viewed as a 256px overview, an independently rendered small-size view, and a 4x detail from a 1024px SVG render. This was visual examination of rendered artwork, not merely indexing filenames or downloading assets. It was not exhaustive node-by-node reverse engineering of every SVG.

An additional **42 manually selected regions** received a second, more focused inspection with exact coordinates and a written finding:12 in each ManyPixels group and 18 in the object/icon group. These focus on grips, support, occlusion, axes, diagnostic contours, repeated geometry and material cues. Automatic initial crops are not described as comprehensive surgical reviews. The targeted reviews demonstrate why a semantic choice of region matters.

The parent agent spot-checked source images and observations, reviewed the prior user artwork and actual revisions, and independently inspected 12 authored editorial/poster previews. Those 12 are raster portfolio previews and are **not included in the 1,000 SVG total**. Native vector construction was not inferred from their raster previews.

| Source | Counted works | Asset class | Small-size check |
| --- | ---: | --- | --- |
| ManyPixels |600| Commercial illustrations, scenes and objects in five house styles |64px research stress reduction; intended author destination undocumented |
| Vijay Verma, legacy illlustrations repository |100| Authored illustrations, predominantly objects with some scenes |96px research stress reduction; not asserted to be the intended destination |
| Microsoft Fluent |150| Color vector emoji |32px source design size |
| Lucide |100| Interface icons |24px source design size |
| IBM Carbon |50| Pictograms |64px display, above the official 48px minimum;32px construction grid |
| **Total** |**1,000**| **700 illustrations,150 emoji,100 icons,50 pictograms** | Scale roles retained per record |

The ManyPixels style distribution is Playstroke 123, Colossalflat 117, Chromablue 108, Azureline 135 and Birdview 117. The 600 drawings span 368 source titles. Subjects recur through distinct redraws across styles. Do not report these as 600 unrelated concepts or 600 artists. Do not report the whole corpus as 1,000 complex editorial illustrations.

## Acquisition, distinctness and integrity

Sources came from official galleries, asset CDNs and author/design-system repositories. The 1000 counted records have 1000 distinct source SHA-256 hashes, observed visual features, transferable lessons and caveats. All source hashes were checked against the downloaded bytes. Every cited evidence-sheet path exists and its final hash is recorded. Sheet captions explicitly distinguish stress reductions from intended use.

Exact byte identity alone was not used to establish distinctness. The 600 ManyPixels assets have 600 paint-omitted geometry fingerprints and no exact rendered-pixel duplicate groups. A conservative perceptual-hash screen flagged no close pairs; the 12 closest pairs were nevertheless visually compared and judged to be separate compositions. This does not prove uniqueness against all internet artwork.

The object/icon group inspected 404 originals and excluded four shared-base variants from its count:

- FE084 Orange Cat repeats FE049 Black Cat with color and marking changes.
- FE101 Classical Building repeats FE031 Bank with surface changes.
- FE140 Evergreen Tree repeats FE095 Christmas Tree without ornaments.
- CB047 Scientific Research repeats CB022 Erlenmeyer Flask with added bubbles.

The replacements, also actually viewed, are FE151 Guitar, FE152 Microscope, FE153 Violin and CB051 Satellite Dish. Counting excludes all four superficial variants.

The complete derived records are delivered as `professional-vector-study-1000.csv`, `professional-vector-study-1000.jsonl`, and `targeted-vector-studies-42.jsonl`. They contain individual observations, source URLs, creator, source class, scale role and integrity data. Source artworks and their research sheets are not repackaged into this public skill repository. The SHA-256 of `professional-vector-study-1000.jsonl` is:

`6e04b049c8eac29a46be7586d1a84c9fed7381af13bacf17f6357f1d00688174`

## Pinned source repositories and official guidance

| Source | Pinned revision or gallery |
| --- | --- |
| ManyPixels | https://www.manypixels.co/gallery ; individual CDN URLs in ledger |
| Vijay Verma | https://github.com/realvjy/illlustrations/tree/b6d6f3286995e6efbbf397eff21b572245c336fd |
| Microsoft Fluent | https://github.com/microsoft/fluentui-emoji/tree/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc |
| Lucide | https://github.com/lucide-icons/lucide/tree/a0a9aa6f81ba6d9edce3d93eef9ca1326d24b3a0 |
| IBM Carbon | https://github.com/carbon-design-system/carbon/tree/328884befac2ebba6fda2ad43084b1a4c104deb9 |

Use the source's own rules in context: [Lucide design language](https://lucide.dev/contribute/icons/design-principles), [Carbon pictogram usage](https://www.carbondesignsystem.com/building-blocks/foundations/pictograms/guidelines), [IBM pictogram construction](https://www.ibm.com/design/language/iconography/pictograms/design/), [GOV.UK illustration](https://brand.design-system.service.gov.uk/illustration/), and [Adobe distinct vector submissions](https://helpx.adobe.com/stock/contributor/submit-your-content/submit-distinct-content/distinct-vector-and-illustration-submission-best-practices.html). Source licenses and export restrictions are not interchangeable. The study does not grant reuse rights.

## Findings translated into changes

| Observed pattern | Actual examples | Change to production behavior |
| --- | --- | --- |
| Useful crop lies away from the center | Piano keyboard, crossbill beak, scooter fork, MP0522 face/action | Name the meaningful region after seeing the whole; new inspection helper accepts exact viewBox coordinates |
| Contact and occlusion establish action | MP0001 dumbbell grip, MP0407 linked hands, FE069 suspended load, VJ047 tube/clamp | State which part owns each contact and which is in front before surface detail |
| A physical connection can disappear at scale | MP0052 jump rope, MP0246 balloon strings | Compare actual destination-size proofs separately from enlarged continuity inspection |
| Literal completion may damage a symbol | LU013 open head, LU028 omitted bowstring, CB040 omitted sample stage | Preserve intentional abstraction and judge against the declared asset language |
| Plane relationships precede repeated detail | MP0456 facade bands, constructed object/slide study | Derive coplanar vertices from common plane vectors |
| Detail becomes texture | VJ043 RAM contacts, VJ040 keys, FE023 racket strings | Preserve diagnostic features; simplify repeated units for a smaller optical-size version |
| Material needs a shape-specific explanation | FE060 spoon/bowl, VJ077 casing, VJ088 ribbon folds, MP0435 food contours | Tie highlights, boundaries and contour vocabulary to the surface being depicted |
| Published art can contain crowded junctions | MP0356 fingers, MP0384 scooter grip, MP0468 clasp | Inspect and improve local flaws rather than treating source reputation as automatic approval |
| Metadata can be misleading | MP0165/MP0194 baskets labelled as a girl, MP0167 BUY state labelled confirmation | Inspect actual pixels before using a reference title as evidence |
| Visual polish does not verify information | MP0054 arrow direction, MP0097 ranking mark, MP0098 QR-like pattern | Validate functional content separately; QR resemblance was not counted as decoding |

These lessons live in the concise production card and the on-demand [professional study reference](../references/professional-study.md). The 1000-row corpus is not loaded into ordinary production prompts.

## Supplemental authored work

Six Malika Favre film illustrations and six DKNG poster previews were inspected at whole composition,100px stress reduction and named native-raster crops. Sources: [Favre's film work](https://www.malikafavre.com/pages/movies), [DKNG posters](https://www.dkngstudios.com/work/posters), and [DKNG creative process](https://www.dkngstudios.com/faq).

The useful lessons include narrative negative space, metaphor embedded in a cast shape, a dominant directional composition, material-specific value structures, and shadows or tracks that connect objects into a coherent scene. One initial reading of a gold shape as light/hand was corrected by a close crop that revealed a second face. This demonstrates why detail inspection should test interpretation, not only smoothness. Raster previews do not establish which exact SVG, Illustrator, Photoshop or print-production techniques made every visible effect.

## What the study does and does not establish

This is a purposive corpus with substantial ManyPixels representation and many utility assets. It is not a randomized survey of professional art, a human art-director panel, an audience recognition study, or proof of general commercial competence. Broad visual survey plus 42 deeper inspections is accurately reported;1,000 exhaustive forensic studies would not be.

The research has produced concrete guidance and tooling changes, plus actual microscope revisions addressing objective/stage clearance and inconsistent glass/plane construction. Whether these changes help independent agents is assessed in [USABILITY.md](USABILITY.md), with actual artifact quality separated from successful XML, renderer operation, evidence bookkeeping and source counts. Client acceptance remains a distinct decision.
