# SUNFALL canonical execution state

- Schema: `sunfall.execution-state.v1`
- Branch: `arena/9538811e-arena-sunfall`
- PR: #1 open; do not merge/close without explicit authorization.
- Canonical criteria: `docs/PRD.md`; source-route amendment PRD-7.3-MPB-01 is narrow and does not waive quality, provenance, contribution, budgets, recovery, or approval.

## Verified baseline and active character production

- Preserved A1 master: `reports/authoring/melika/A1/45d9fb06a934149ab2879b60609885a995b70d53/melika-base-rigged.blend`, SHA-256 `9f25f249687658cf9f2e5ed1421119174d75b2abf8481d1816a123c440aa96e6`; use this exact baseline for A2 until a deliberate qualified A1 revision exists. The exact generated start and recipe remain beside it.
- Registered Melika workflow `461508942` now has explicit `A2` mode on the assigned branch; dispatch against that branch works. Most recent observed A2 run `51950092154` succeeded on authoring revision `e90f5b5ae0b2a26d9bfdeb7338658c62797d6962`, using the pinned A1 SHA above. Outputs are branch-preserved at `reports/authoring/melika/A2-provisional/e90f5b5ae0b2a26d9bfdeb7338658c62797d6962/` (editable `.blend`, `.glb`, render, maps, logs, report, readback, hashes). Later preservation commit: `bbf56ea`.
- Scene reopen and GLB structural readback succeeded: 73 joints, 7 materials, 21 GLB meshes, one skin, zero animations/actions. Weapon parent bones are `hand_l`/`hand_r`; a hand-articulation local-origin probe stayed within ~1.3e-7 m. This checks transform following, not visual fit or combat motion. Pauldrons occupy opposite X sides (`-0.202m`, `+0.202m`).
- A2 remains visibly provisional and unqualified. Latest reviewed image shows authored hair clumps but still a rough, looped crown; armor remains uneven, bare limbs remain, and falchions read as oversized narrow blades without proper guards. Do not present this render as final heroine approval evidence.
- Explicit budget diagnostic: 40,854 evaluated character triangles vs hero FULL 6,000–25,000; 73 joints and 7 materials; preliminary aggregate blended ratio 0.972 and unweighted 0.00945 (not yet a class-valid audited skin metric). Numeric hero budget check is FAIL due triangle overage. The 16,052 evaluated body triangles and any tag/proximity ratios do not prove ≥50% registered source-triangle contribution. No contribution claim/pass.
- Zero actions are intentional in this composition-only A2 stage; the actual 23 semantic clips are still absent. UAL candidates are not semantic acceptance and prior rest-frame/retarget tests remain invalid for production. No deformation sweep, runtime playback/input, FULL/LITE pair, owner visual approval, or recovery verification exists for this heroine.

## Remaining gates and active work

A1 is only an editable base checkpoint, not a qualified heroine. Resolve source contribution faithfully without altering denominator/identity; establish the whole-body rest/deformation fit; author a production-quality coherent heroine with fitted hair, armor, scarf and guarded weapons; then generate and validate all 23 real semantic actions, socket motion, budgets and FULL/LITE exports. Use the existing registered workflow and reuse the pinned A1 source. Do not rerun A1 generation or archive recovery just to refresh evidence.

After the heroine’s prerequisites, continue the actual PRD dependency graph through offline gameplay, connected room/exterior review and required owner approval, combat/save/load/Cinder Vault, qualified content/regions, optimization, release and fresh-retrieval recovery. Keep each result provisional until its named gates pass.
