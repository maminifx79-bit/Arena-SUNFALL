# SUNFALL canonical execution state

- Schema: `sunfall.execution-state.v1`
- Branch: `arena/9538811e-arena-sunfall`
- PRD: `docs/PRD.md` (registered and recovery-verified; do not repeat).
- Current: **W1 CLOSED; W2 OPEN; R3 selected; A1 not passed. Assigned branch reconciled at `c3566c9bee46745dcf174641f9e2915658df4ecc`; bounded rig-fit/deformation diagnostic prepared but not yet run. No heroine qualification or P1 Gate A completion.**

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

Dispatch the registered `Feasibility probes` workflow on `arena/9538811e-arena-sunfall` with `mode=rig-diagnostic`. That mode skips feasibility rendering/source probes and the reusable A1 production job; it runs `.github/workflows/melika_diagnostic.yml` only. The bounded script regenerates the MPFB base, performs A1's body normalization, records mesh/armature world transforms, exact same-name hand/digit groups and rest-bone correspondences, modifier settings, and evaluates per-group skinned displacement under a 20-degree pose test. It writes fsynced JSONL stage measurements, is externally capped at seven minutes, and has a fifteen-minute job cap with same-branch preservation in an `always()` step. Verify the diagnostic commit and inspect measurements before any full A1 run. Do not claim P0, Gate A, or owner approval without their validators.

## Measurement follow-up and delivery-storage risk

Re-measure `.git` growth from the real Melika master at A5. The eventual FULL delivery is 71,303,168 bytes and cannot coexist as a normal Git blob in the active checkout alongside all masters under the 120,000,000-byte guard. At P9, decide storage by measured tests among: GitHub Release attachment with retry/backoff and chunked upload; lossless xz-chunked delivery plus verified deterministic rebuild recipe; or external durable storage only if the owner authorizes it. No route is pre-approved. Recompute the active-set plan before retaining large outputs; keep at least 10,000,000 bytes headroom where feasible.
