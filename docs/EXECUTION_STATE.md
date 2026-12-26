# SUNFALL canonical execution state

- Schema: `sunfall.execution-state.v1`
- Branch: `arena/9538811e-arena-sunfall`
- PRD: `docs/PRD.md` (registered and recovery-verified; do not repeat).
- Current: **W1 CLOSED; W2 OPEN; R3 selected; A1 not passed. Assigned branch at `ef9cd6a` with preserved diagnostic run `51896014947`: measured genuine ~0.9m rig rest-frame vertical offset and skin response; affine correction experiment prepared, pending run. No heroine qualification or P1 Gate A completion.**

## Verified

- Blender 4.5.18 author/export/reopen and offline WebGL2 feasibility probes: `reports/feasibility/c92d84db615d8b643a70f11dda2d2978a105a15c/`.
- W1 actual editable `.blend` Git roundtrip: `reports/feasibility/storage/blend-roundtrip.json` (2,029,878 bytes exact).
- W1 scale route: `reports/feasibility/storage/scale-transport.json`; 48,000,000-byte deterministic `TRANSPORT_FIXTURE` recovered from a fresh isolated assigned-branch clone, exact SHA-256/bytes; release upload failed with `uploads.github.com ... EOF`, temporary release/tag removed. Normal Git fallback measured 49,959,065-byte clone `.git` and ~48 MB permanent history growth. Full active checkout briefly 118,073,123 bytes under the 120,000,000-byte guard; transport fixture was removed from active tree in a follow-up commit. Re-measure `.git` growth from the real Melika master when W4 completes.
- Candidate slate and selection: `reports/authoring/source-comparison.md`, `reports/authoring/source-screening.json`. R3 selected for authoring, not qualified. MPFB2 CC0 base, KayKit CC0 candidate, UAL CC0 FBX, and Tera CC BY-SA sources/evidence are preserved under `assets/sources/`.

## Current gates

- W2: complete character FULL/LITE payload model still requires an actual complete authored pack; no synthetic-only acceptance.
- W3: four-route slate scored and R3 selected; see source comparison. Amendment status is `OWNER_DELEGATED_AMENDMENT_PENDING`, not ratified.
- W4 started with hosted run `50644978290` PASS on source commit `1c5df4b6d654160718f82e4564ba6872fe4508fd`. Preserved editable imported MPFB base master: `reports/feasibility/1c5df4b6d654160718f82e4564ba6872fe4508fd/mpfb/mpfb-base-import.blend` (897,955 bytes, SHA-256 `0b8f456d9eeb04c943afed306dc6387ae84f72abc41475ccad67d03a5418aaa9`). Measurements: 19,158 vertices, 18,486 polygons, 36,972 fan-estimate tris, 73,944 UV loop entries, 0 materials, 0 joints; imported height 16.9455 source units implies 0.1003229 scale and +0.8478 m ground offset to reach 1.70 m. This is an editable base-only checkpoint, not authored Melika or a qualified/approved hero.
- W5–W8: actual 23-clip heroine, FULL/LITE exports/budgets, keyboard inspection harness, real captures and clean rebuild recovery are open.
- Gate B (composed room/exterior, matched builds, owner visual approval) remains open by design.

## Exact next action

The diagnostic-only run `51896014947` demonstrated a true rig-frame mismatch: same-name hand/finger surface groups are around Z=1.07m while the corresponding rest bones are around Z=0.19m; exact group/bone affine correspondences have 3–6mm RMS residual and raw 20° pose tests displace geometry up to 0.311m. The experiment now fits/apply an affine to MPFB rest bones only, before any authoring chains, then repeats the same deformation checks; `os._exit(0)` follows fsynced outputs to avoid the measured native-teardown stall after completion. Exact next action: commit/push this measurement/correction-test change (if not already present), dispatch `Feasibility probes` on the assigned branch with `mode=rig-diagnostic`, then inspect the preserved `deformation_check_fitted_rest` result. Full A1 remains blocked. Do not claim P0, Gate A, or owner approval without their validators.

## Measurement follow-up and delivery-storage risk

Re-measure `.git` growth from the real Melika master at A5. The eventual FULL delivery is 71,303,168 bytes and cannot coexist as a normal Git blob in the active checkout alongside all masters under the 120,000,000-byte guard. At P9, decide storage by measured tests among: GitHub Release attachment with retry/backoff and chunked upload; lossless xz-chunked delivery plus verified deterministic rebuild recipe; or external durable storage only if the owner authorizes it. No route is pre-approved. Recompute the active-set plan before retaining large outputs; keep at least 10,000,000 bytes headroom where feasible.
