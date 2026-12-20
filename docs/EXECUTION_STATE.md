# SUNFALL canonical execution state

- Schema: `sunfall.execution-state.v1`
- Updated at source revision: `77c4331`
- Current gate: **P0 OPEN**; P1 Gate A not started (source screening is preflight only).
- Branch: `arena/9538811e-arena-sunfall`
- PRD: `docs/PRD.md` (registered and recovery-verified; do not repeat).

## Completed / verified

- Blender 4.5.18 author/export/reopen and offline file-based WebGL2 rendering: prior evidence at `reports/feasibility/c92d84db615d8b643a70f11dda2d2978a105a15c/`.
- Fresh GitHub retrieval of a real editable 2,029,878-byte `.blend`: `reports/feasibility/storage/blend-roundtrip.json` and `blend-roundtrip-transcript.txt`; SHA-256 verified, isolated clone 0.481 s, `.git` 5,289,573 bytes, active checkout 22,005,508 bytes.
- W1 scale transport completed: expected Melika editable-master envelope is 48.0 decimal MB by explicit planning derivation (32 MB .blend + 3×4 MB packed atlas maps + 2×2 MB weapon GLBs). An incompressible deterministic 48,000,000-byte `TRANSPORT_FIXTURE` was freshly recovered from the assigned-branch Git commit with exact bytes/SHA-256. Evidence: `reports/feasibility/storage/scale-transport.json`. Release route upload failed with `uploads.github.com ... EOF`; temporary release and tag were removed. Normal-Git fallback succeeded; permanent history growth is ~48 MB. Re-measure `.git` growth from the real Melika master when W4 completes.
- The test object has been removed from the active checkout in a follow-up commit; its object remains in branch history. Compact active checkout is required: full checkout measured 118,073,123 bytes (<120,000,000 guard, but below desired 10 MB headroom). Re-plan active set before adding deliverables.
- Preflight source-screen evidence: `reports/authoring/source-screening.json` and `source-comparison.md`. Score Tera and MPFB with legitimate rig-extension joints per PRD §7.3; earlier rejection based only on source joint count is superseded. No winner recorded yet.

## Open hard gates

1. P0 master-scale archive proof: repeat/extend with a meaningful representative master in the tens-of-MB range, fresh isolated retrieval, exact bytes/hash, measured clone/`.git`/active-set impact. Revisit when a genuinely useful master of that scale exists; do not synthesize filler bytes.
2. P0 complete-character payload budget: requires an actually authored complete character pack; no synthetic-only acceptance. Record raw/compressed/embedded/base64 framing, FULL/LITE and uncertainty against PRD §8.1–8.3.
3. Source qualification: no candidate has ≥40-joint compatible rig and required quality/material floors. MPFB2 base-only route requires owner-delegated source-free amendment pending under PRD §7.3 and verified source-triangle contribution ≥50% under §7.4 before it can qualify.

## Exact next action

Continue bounded screening, maximum four source/rig/clip/material routes, seeking a legally clear complete adult heroine-quality source with ≥40 joints and compatible clips. For each, preserve exact bytes/hash/license/revision and measured hard-floor checks. In parallel, assess whether MPFB2 can generate a correctly proportioned, rigged, textured CC0 base with source-triangle contribution ≥50%; keep amendment status explicitly `OWNER_DELEGATED_AMENDMENT_PENDING`. Do not call P0 passed or P1 Gate A started until source qualification and the two remaining P0 demonstrations are complete.

## Non-negotiable

Melika is the first heroine; preserve editable masters and full provenance. No proxy or male technical fixture as art, no aliases for semantic actions, no owner visual approval implied. Gate B (room, exterior, matched builds, owner visual approval) remains open by design. No second sister until Gate B approval.
