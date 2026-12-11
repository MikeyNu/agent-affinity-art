# Inspect existing SVGs without starting a drawing job

Use this card for rendering and comparison only. Preserve the source files. No concept thumbnails, new professional-reference search, author scores or acceptance record are required unless the request also asks for creation or a readiness judgment.

1. Confirm the source viewBox, intended output size and whether two versions share the same coordinate frame. Root width/height must be absolute and match the viewBox proportions, or both absent. The helper rejects unresolved or letterboxed mappings; preserve the original and register a separate proof source if needed.
2. Render or view the whole image. Choose a meaningful region around the actual contact, silhouette transition or gap under examination. Coordinates use SVG viewBox units, not PNG pixels.
3. Run the inspection helper into a new directory:

       python scripts/inspect-svg.py after.svg review/inspection-v001 --compare before.svg --sizes 240 640 --zoom 4 --region optical-contact 168 202 196 130

   Replace the region for this artwork. Zoom accepts integers 2 through 8. Omit `--compare` for a single source. The installed renderer is probed automatically; diagnose with `workbench.py doctor` only if needed.
4. Read the returned JSON paths. Open the native-size proofs and relevant detail files. A single source uses candidate roles; comparison uses before/after. Do not guess filenames. The fitted sheet is a navigation aid.
5. Record the exact files actually viewed and the observed difference. The generated manifest stays not-reviewed; put your subsequent observations in a separate concise record. Reconfirm source hashes if preservation matters.

Stop after the requested inspection. State the renderer and limits. Do not infer professional acceptance, browser compatibility or user approval from successful rendering.
