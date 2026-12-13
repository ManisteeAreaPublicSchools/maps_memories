# Practice Bank Level Persistence — REBASED after LG 4a.1

## Original installer failure and diagnosis
The prior UI transfer expected banks/bank_v2.js SHA-256 5b108f180c251cc5e7201a930b48fe3469fbf30013cb9e36f4ea2fdc609ec58c, from the previous Chapter 3 viewer. The teacher's installed file was 85f9c4bb690de676fb4af3904899c4fa621f267bffe74691fdc9b6b6ca8f2d67, matching the binary bank_v2.js PAYLOAD from the completed LG 4a.1 MathGPT Practice transfer. The mismatch was expected safety behavior. Nothing from the failed transfer was installed.

## Correction
Rather than changing the expected hash alone, this replacement JS was reconstructed from the exact 85f9c4bb… source (recovered from the LG 4a.1 transfer) and merges the level-persistence patch. The newer LG 4a.1 answer_graph_src SVG key regex remains intact. The five tiers are now directly in the Practice review page, and their expanded/collapsed states survive a direct-save approval and a view-filter redraw. Old nested Learning Goal accordion and explanatory paragraphs removed. Existing 4a.1/Chapter 3 Practice questions, variants and approvals, Assessment material, graphs and evidence are unchanged.

## Validation
- Verified both destination-source hashes before packaging.
- Chromium approval interaction tested for LG 3.1 Level 2 and LG 4a.1 Level 3 with Explore open; zero JS errors and zero horizontal overflow at 1350px and 390px.
- QA confirms the installed LG4A1 graph key rendering regex survives in the new viewer.
- Seven regression tests, Node JS syntax verification, and curriculum_transfer/3 virtual install completed.
- Does not change bank JSON, student data, grading, M&E, server code or assessment files.

## Installation
Use the NEW REBASED ZIP in _curriculum_transfers/downloads. Do not re-run the failed original ZIP. Apply via Curriculum Transfer - Local Only, then refresh the Practice Bank browser tab. Only two existing UI files are replaced; all other payload entries are test/QA records under new unique paths.
