# SUNFALL canonical execution state

- Schema: `sunfall.execution-state.v1`
- Branch: `arena/9538811e-arena-sunfall`
- PRD: `docs/PRD.md` (registered and recovery-verified; do not repeat).
- Current: **W1 CLOSED; W2 OPEN; R3 selected; A1 not passed. Branch tip `a8c55b1` includes the latest retrieved bounded diagnostic results. Measured affine rest-bone correction improves tested same-pose digit displacement from 0.266–0.311m to 0.010–0.035m, but this is not whole-rig validation. New decimation probes found no built-in Blender method meeting both quality and LITE triangle limits: COLLAPSE/UNSUBDIV lose hand retention; DISSOLVE at 30° is 7,342 tris/0.6449 hand retention; grouped DISSOLVE is unchanged. Hand-only source region already has 7,354 incident tris before face/body, so this is a severe allocation conflict, not justification to relax floors. No heroine qualification or P1 Gate A completion.**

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

The diagnostic-only run `51896983516` passed the fitted-rest deformation experiment: same-name hand/finger surface groups were around Z=1.07m and rest bones around Z=0.19m; raw max movement under the 20° local-X probe was 0.266–0.311m, reduced after the measured affine rest-bone fit to 0.010–0.035m for digits and 0.055m for hand groups. Blender teardown stalled after useful work; the runner now exits directly after fsync. The decimation probe `51897481712` reproduced the A1 hand-retention failure in ~7 seconds: ring widths 0–4 leave hand retention 0.498–0.519 at 18.5–19.7k tris, despite face retention 0.947–0.956; later finger segments collapse. Inversion test `51898512235` confirms invert=true is less damaging (0.519 hand/0.956 face) than invert=false (0.293 hand/0.860 face), but neither passes; no cap/floor was relaxed. Exact next action: test a materially different, bounded non-destructive route before choosing implementation: create a temporary, separate hands mesh from the existing named hand/digit groups, compare independently decimated hand and body/head components against the 8,000-triangle LITE hero allocation and the 0.90 retention floor, and report component totals without hiding geometry. The source hand region alone has 7,354 incident triangles, so this likely falsifies simple partitioning; use it to determine whether any credible allocation exists, not as a production split proposal. If it fails, inspect remaining PRD-compliant source/authoring routes and document the concrete feasibility conflict. Full A1 remains blocked pending quality and complete edition budgets. Do not claim P0, Gate A, or owner approval without their validators.

## Measurement follow-up and delivery-storage risk

Re-measure `.git` growth from the real Melika master at A5. The eventual FULL delivery is 71,303,168 bytes and cannot coexist as a normal Git blob in the active checkout alongside all masters under the 120,000,000-byte guard. At P9, decide storage by measured tests among: GitHub Release attachment with retry/backoff and chunked upload; lossless xz-chunked delivery plus verified deterministic rebuild recipe; or external durable storage only if the owner authorizes it. No route is pre-approved. Recompute the active-set plan before retaining large outputs; keep at least 10,000,000 bytes headroom where feasible.
