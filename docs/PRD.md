# SUNFALL: THE SHATTERED DAWN
## New-Repository Product Requirements and Production Contract

**Version:** 3.0 — clean restart specification  
**Prepared:** 2026-12-07 UTC (platform session date; observed machine clocks may differ)  
**Language:** English specification, source, UI, and documentation; concise Persian communication with the owner.  
**Purpose:** One standalone document for a NEW repository and NEW Arena session. No previous chat, old repository layout, hidden scratch files, or separately supplied appendix is required to understand this contract.

---

# 1. Mandate and authority

Build **SUNFALL: THE SHATTERED DAWN**, a genuinely three-dimensional, visually accomplished, stylized dark-fantasy action RPG. Deliver real, visible, animated human heroines in a coherent playable world—not an invisible camera proxy moving through decorated boxes.

The restart preserves the original game's story, three sisters, named regions/tombs/bosses, gameplay identity, content counts, character quality floors, two offline editions, and final edition size caps. It deliberately replaces the old repository, checkpoint, storage-residency, milestone-order, and communication architecture that repeatedly obstructed production.

**Success has three inseparable dimensions:**
1. An enjoyable, functional game meeting the complete product requirements.
2. Art and animation that the owner has actually seen and approved at defined visual milestones.
3. The complete meaningful project—source code AND original art masters AND required inputs AND release artifacts—retrievable from this project's GitHub repository without relying on a surviving Arena sandbox or third-party download server.

Priority: platform/safety/permissions/truthfulness → explicit current owner decisions → this PRD → approved design decisions → implementation notes. Conflicting requirements must be surfaced, not silently weakened. This document does not grant infrastructure access, purchases, license exceptions, or unlimited execution time.

## 1.1 Clean-restart boundary

- Work in the new repository selected/connected by the owner. Discover and record its actual identity; no old repository name or branch is a default.
- Use only the platform-assigned branch for that new session. Never create/switch/rename branches to satisfy a historical instruction. Push explicitly to that current branch, not to a default branch or another session's branch.
- Do not delete, rename, reset, or modify the old project's repository, root, `.git`, assets, or protected delivery. This PRD does not authorize any such action.
- Start with a simple root layout. Do not import the old control plane, task graph, evidence archive, sparse rules, `.git` history, or nested `SUNFALL_KEEP` trees wholesale.
- Reuse old code or assets only after explicit inspection, license/dependency checks, and fresh tests; record the origin commit and reason. Inherit no old PASS status.
- If an old uncommitted asset is requested for reuse but unavailable, identify it as unavailable. Do not invent a reconstruction and call it the original.

## 1.2 What was actually reviewed to prepare this specification

The original 1,027-line, 116,964-byte PRD v2.0 / original game specification v7 was read in full. Its SHA-256 is `a4388069172b1b8493d0d1b6b55d7dac1e34c8ab9d2a1b2eaf07c9c9aa956312`.

The locally available repository was inspected at `47de7d0560f5ca434ab9aebc38f145b9e7b2457d`: tracked-file inventory, runtime structure, package/lock/build/checkpoint/acceptance interfaces, content manifest, source/asset storage rules, and the completed independent audit/recovery documents. That snapshot contained 588 tracked files, an M1 camera-oriented prototype, empty mandatory content arrays, and branch-specific operational assumptions. This review is not a claim that every historical branch or later binary was re-executed.

Subsequent owner-supplied agent reports describe room/terrain/encounter work, repeated checkout inconsistencies, missing authoring libraries, and published screenshots. Those later reports are useful process evidence, not independently verified current source in this checkout. The owner's dissatisfaction with the images is a product decision: the old visual direction is NOT an approved benchmark for this restart.

## 1.3 Lessons converted into binding requirements

| Previous failure pattern | Replacement rule |
|---|---|
| Months of apparent task activity without a visible heroine | Real authoring capability and one finished heroine are early go/no-go gates, before world expansion |
| Low-quality/chibi/male sources repeatedly optimized | Select source+rig+materials+motions+budget as one viable production route, not by source triangle count alone |
| Decorated blockout accepted as progress toward finished art | A connected hero-scale room/exterior benchmark receives explicit owner visual approval before replication |
| GitHub held manifests but not all required original bytes | First-party project archival of masters, inputs, derivatives, and delivered artifacts; clean retrieval verification |
| Workspace/Git growth repeatedly blocked preservation | Selective asset working set; GitHub-first asset storage; measured peak budget including `.git`; no mandatory co-residency of all masters and both final HTMLs |
| Exact-hook matching and global dirty-tree approval deadlocks | Native hooks remain enabled; review selected files and dependency closure; unrelated excluded changes do not automatically block safe preservation |
| Old HEAD/checkouts confused with published progress | Current-session branch/ref/working-delta checks; source identities and remote verification, never notes alone |
| Fixtures, aliases, props, and test counts substituted for gameplay | Production readiness requires actual application callers, ordinary input, semantic actions, and visible qualified assets |
| Missing trace or clock difference became permanent blocker | Fresh instrumented reproduction and hash/source-bound evidence; preserve original observed timestamps |
| One repaired doorway exposed another unfinished room forever | Bounded connected-level work packages with explicit end boundaries |
| Hundreds of administrative tasks and repeated reports | Product-outcome tasks, limited WIP, targeted verification, one canonical state, continued execution within real platform limits |

---

# 2. Product definition and fixed scope

**Genre:** third-person, single-player, open-world dark-fantasy action RPG with soulslike stamina combat, deliberate telegraphs, dodge invulnerability, parry/block, lock-on, healing flasks, and loss/recovery of carried currency. Original fictional work; no copying other games' protected assets, characters, maps, dialogue, or cinematics.

**Platform:** desktop browsers using Three.js/WebGL2. Chromium, Chrome/Edge, and Firefox compatibility is required as specified in acceptance. Safari and standard gamepad support are best-effort extras, not substitutes for desktop keyboard/mouse support.

**Final runtime:** TWO self-contained HTML editions launched directly via `file://`, without a server, CDN, service worker, runtime download, login, PWA, engine wrapper, or installation.

| Deliverable | Exact final path within the release export | Maximum actual file bytes |
|---|---|---:|
| FULL | `DELIVERY/FULL/SUNFALL_FULL.html` | 71,303,168 |
| LITE | `DELIVERY/LITE/SUNFALL_LITE.html` | 29,360,128 |
| Instructions and attribution summary | `DELIVERY/DELIVERY_README.txt` | Small supporting text |
| Integrity listing | `DELIVERY/checksums.txt` | SHA-256, bytes, relative path |

The exact four-file DELIVERY export remains mandatory. It is a release-export contract, not a restriction banning HTML source templates or test fixtures elsewhere in the repository. Final exports must be retrievable from GitHub. They do not both have to remain materialized beside all art masters in the small Arena working checkout.

**Identical FULL/LITE gameplay:** same executable gameplay rules, IDs, quests, progression, AI, collisions, encounter logic, items, world topology, and compatible saves. Differences are confined to approved rendering/decorative density and asset tiers. Decorative reduction must not remove gameplay cover, hazards, clues, or interactions.

| Content | Required accepted final count |
|---|---:|
| Distinct playable sisters | 3 |
| Regions | 10 |
| Tombs, five per region | 50 |
| Unique bosses | 50 |
| Sun Fragments, one per boss | 50 |
| Enemy models: 10 normal, 10 elite, 3 wildlife | 23 |
| Named NPCs | 8 |
| Main chapters | 10 |
| Side quests | At least 20, at least 2 per region |
| Lore items | At least 100 |
| Endings | 2 |

The complete named content and gameplay bible is included in **Annex A of this same document**. It is normative. Do not replace it with generic placeholder records. Completion percentages derived from task counts are forbidden as product-completion claims.

---

# 3. Visual product contract — the owner's highest production concern

## 3.1 Required art direction

Stylized, painterly dark fantasy with physically plausible material/light response. Detailed and intentionally composed, not photorealism, chibi toy art, flat low-poly palette figures, random kit scatter, or a near-black scene hiding missing work.

Use PBR `MeshStandardMaterial` / `MeshPhysicalMaterial` for characters; ACES filmic tone mapping and correct sRGB handling. Use warm/cool key-fill contrast, readable silhouettes, restrained fog, regional light identity, and appropriate emissive magic. Darkness must preserve navigation, enemy telegraphs, material distinction, and facial/equipment readability. FULL includes actual bloom, SMAA, subtle vignette, color grade, and a restrained god-ray hint; LITE omits post-processing while preserving palette/readability through lights and fog. Character rim accents support separation. Shared procedural VFX atlas ≤0.1 MB, accounted in UI. Boss silhouette scales retain the original minimums: ≥1.5× hero for A1/A7/A11/A12 and ≥3× for A2/A5/A8/A9/A10.

- **Melika:** ember-red scarf, layered dark leather, short asymmetric dark hair, curved twin falchions with ember edges; agile adult human silhouette.
- **Melina:** dawn-gold/steel half-plate, braided hair, sun-sigil tabard, longsword and engraved round ward shield; grounded guardian silhouette.
- **Arnica:** indigo/teal robes, hooded cloak, runic sleeves, crystal bow-staff and orbiting rune ring; distinct archer-mage silhouette.
- Unique faces, hair, outfits, and equipment. No generic masculine engineering model promoted to heroine. No three recolors counted as the sisters.
- Cloth, leather, metal, stone, skin, and wood must read differently. Noise added to an atlas is not material authoring.
- Distinct region palettes, landmarks, architecture, vegetation, weather, and spatial identity; expand each Annex A palette to a documented five-color working palette without changing its theme.

## 3.2 Visible primitive substitutes are forbidden

Accepted visible characters, enemies, bosses, architecture, terrain presentation, landmarks, shrines, chests, weapons, and props must be high-quality downloaded or genuinely authored 3D assets.

Forbidden substitutes include box/capsule people; stacked primitive shrines; exposed plain-box rooms; a flat placeholder plane called terrain; simple cones called trees; cover strips used to conceal unresolved architecture; and merged/exported primitive assemblies relabeled as finished GLBs.

This is a visual/construction-quality requirement, not a ban on fundamental geometry. Authored architecture may contain planar surfaces. Sophisticated procedural terrain or modeling may qualify when the actual result meets the requirements. Downloaded art is not automatically qualified.

Permitted technical exceptions: invisible collision/navigation/simulation proxies, diagnostic overlays isolated from normal gameplay, proper UI, and legitimate particles/ribbons/VFX surfaces. These never count as visible production characters or environment art. Do not satisfy a zero-proxy metric by hiding required content.

## 3.3 Required human review points

The owner must receive real screenshots and an accessible test artifact, then explicitly approve:
1. The first complete heroine and a coherent reference room/exterior.
2. The named playable vertical slice.
3. The content-complete art direction and final release presentation.

These are deliberate product-approval boundaries, not routine engineering permission requests. Do not infer approval from silence. Continue independent work that does not multiply unapproved art. Do not mass-produce variants before the first benchmark is approved.

At the first gate show: normal gameplay full-body heroine; face/hands/equipment close-up; short run→attack→dodge motion; contextual room and exterior; matched FULL/LITE views. No promotional or AI-generated image may substitute for actual game renders. A motion sequence cannot be approved from one still.

---

# 4. Go/no-go feasibility before production expansion

Implement only a small practical foundation before these checks. Do not spend an entire milestone building orchestration/reporting machinery.

## 4.1 Required capability proof

Record actual tool versions, supported hosts, OS/architecture, runtime dependencies, browser renderer, filesystem identity, free bytes, snapshot exclusions, and repository permissions. Do not assume the new environment has the old environment's restrictions or capabilities.

**Authoring:** a supported Blender LTS runtime must perform: real licensed source import → meaningful armor/cloth/detail authoring → rig/material preservation → export → reopen and inspect. Installing `bpy` without successful import is not proof. The original Tier-3 requirement is retained; Node metadata changes are not equivalent.

The authoring runtime may be local OR a genuinely available, authorized GitHub-hosted workflow in this same project repository. A supported remote Blender execution preserves the required authoring method; it is not a Node-only substitution. If local native dependencies are unavailable, test this route early when Actions permissions, runner capability, reachable output retrieval, and account budget permit it. Pin the workflow/tool distribution, minimize permissions, archive the script/master/export/log identities, and retrieve the actual results. Run jobs explicitly; do not promise that agent reasoning continues unattended. Do not use Actions as a proxy to evade network restrictions, disclose secrets to third-party actions, assume free/unlimited minutes, or enable paid infrastructure without authorization. A workflow definition without a successful real-model author/export/readback job is not capability proof. An explicitly authorized external authoring workstation is another possible dependency, but do not shift routine asset production to the owner without discussing that consequence.

**Rendering:** a browser must launch, initialize the actual WebGL2 application, decode the embedded test asset, animate its skeleton, and produce a readable capture. Distinguish software from hardware rendering. Prove required decoders operate offline.

**Packaging:** build both self-contained editions, move them into a path containing spaces and non-ASCII characters, open offline via `file://`, and start actual input-driven interaction without attempted external requests.

**GitHub:** test source and representative binary write/read on the assigned branch, chosen large-file storage, actual original-byte retrieval, and an isolated scratch recovery. Verify native Git/gh access without printing credentials.

**Budget:** produce one complete heroine payload—not a base-only GLB—and measure equipment, semantic animation allocation, materials, texture maps, authored detail, and final embedding cost. Produce an honest full-game size projection.

## 4.2 Explicit stop of invalid production assumptions

If the required authoring runtime, usable asset acquisition, GitHub archival route, or complete character budget cannot be proved through available permitted methods, mark the relevant feasibility gate BLOCKED before world expansion.

Provide one consolidated enabling request: exact capability missing, attempted supported routes, requirements affected, smallest viable options, costs/risks, and recommendation. Do not ask the owner for secrets or promise that a UI choice installs infrastructure.

A different authoring tool may be proposed with a requirement-by-requirement equivalence demonstration, but literal Blender/Tier-3 replacement requires explicit owner approval. No silent tool-method waiver.

Do not spend further sessions decorating environments while all credible character-production paths are blocked. Limited independently useful implementation is allowed, but do not describe it as validation of the full production plan.

---

# 5. Complete project preservation on GitHub

## 5.1 Meaning of “the entire project”

No valuable project component may exist solely in Arena, a user-visible viewer, a local commit, `/tmp`, an external download URL, or a rendered HTML vault.

Archive the following under the NEW project's GitHub repository:
- All source code, shaders, UI/styles, data, configuration, lockfiles, tests, build/recovery/export tools, and this PRD.
- Original acquired asset bytes actually used or retained as necessary source; exact license notices, source evidence, revisions, and attribution.
- Editable masters: `.blend`, referenced/packed textures, sculpt/retopology/UV/material-mask sources, rig files, animation authoring files, weapons/equipment, original audio and artwork actually needed to maintain the game.
- Selected runtime derivatives and shared animation/material libraries used by a published build, especially non-byte-reproducible outputs.
- Approved reference images where redistribution is allowed; otherwise documented source/permission and a non-infringing project-owned style guide.
- Selected milestone/final HTML artifacts, checksums, readable release instructions, and compact essential evidence.
- Significant failed experiments that explain an expensive abandoned route: preserve necessary source/change/measurements, not every duplicate intermediate render.

Source code alone is insufficient. A flattened GLB is not a replacement for the only editable Blender master. A URL/hash/manifest entry is not storage of the asset. An LFS pointer is not proof that its content uploaded.

**Excluded by design:** secrets/credentials, dependency installations, caches, browser profiles, recoverable package downloads, auto-backup duplicates, temporary logs, and every intermediate render/export. Recreate these from pinned inputs. This exclusion does not permit calling a unique art master “cache.”

## 5.2 Storage mode must be proved, not assumed

At feasibility, test what the actual GitHub connection supports:

**Mode A — verified Git LFS:** use for appropriate large, revision-heavy masters/binaries only if installation, endpoint access, upload, fresh download, permissions, and account quota are verified. Commit `.gitattributes` and verify real bytes after smudge/pull. Quotas and bandwidth are not unlimited.

**Mode B — normal Git:** acceptable for manageable asset objects and histories when exact byte recovery and projected repository growth are feasible. Prefer individual objects below 40,000,000 bytes as project policy. Inspect any larger proposed object explicitly. Respect the provider's actual current per-file/push/repository policies; do not treat a historical numeric limit as guaranteed capacity.

**Mode C — assets attached to GitHub Releases in this same repository:** use for selected immutable source archives and milestone/release artifacts only if actual upload AND download paths are accessible and tested. Keep exact asset/release IDs, bytes, hashes, source revision, and retrieval commands in a tracked manifest. A draft release or successful upload without tested retrieval is not recovery verification.

A supported combination is allowed: code/metadata in Git, masters in verified LFS, immutable exports in verified Releases. This still meets “on GitHub” when all bytes are actually stored and retrievable there. Do not rely on expiring CI artifacts as the only copy.

If LFS/Releases are unavailable, use normal Git only when measured growth is viable. Do not assume they work because Git authentication works. Do not use arbitrary binary chunking to circumvent provider policies. Natural per-asset/source partitions are allowed when technically appropriate and fully reconstructable.

If no permitted GitHub mode can store necessary project bytes, feasibility FAILS until a narrow infrastructure/storage decision is resolved. Do not silently substitute external-only hosting or Arena snapshots.

## 5.3 Canonical preservation ledger

Use one machine-readable ledger, for example `assets/manifest.json`, covering meaningful binary sources, masters, and published derivatives. Include:

`id`, role, source URL/author/license evidence, original SHA-256 and bytes, source revision, derived-from IDs, recipe/tool versions, Git path+commit OR LFS OID OR Release asset ID, FULL/LITE variant, runtime references, editability, and last verified retrieval result.

Distinguish raw SHA-256, compressed-storage SHA-256, Git blob OID, LFS OID, and final HTML hash. Never compare unlike digests or overwrite expected values simply to pass a check.

Readiness dimensions are independent:
- SOURCE_ELIGIBLE
- PIPELINE_PROVEN
- ASSET_QUALIFIED
- APP_INTEGRATED
- RUNTIME_VERIFIED
- OWNER_VISUALLY_APPROVED
- GITHUB_PRESERVED
- RECOVERY_VERIFIED

Candidate records do not all need production qualification. Every referenced production asset does.

## 5.4 Safe checkpoint and publication

Use native Git/gh. Never ask for passwords, PATs, or 2FA codes. If native authentication fails, preserve work and request reconnection through Arena.

Before committing, inspect actual branch/HEAD/index/diff, selected file contents, untracked and relevant ignored inputs, secrets, sizes, dependencies, and unexpected staged work. Stage explicit reviewed paths. Do not blanket-stage the repository.

Review affected files when their hashes change; retain valid reviews for unchanged files. Do not require a new global audit whenever one file changes. Unrelated dirty work must remain untouched and must not automatically prevent a safe dependency-complete selected-file checkpoint.

Keep native hooks enabled. Do not remove hooks, use `--no-verify`, redirect hook paths, or assume a hook is safe solely because it mentions Arena. Avoid brittle acceptance of only one literal trailer string. Investigate meaningful unexpected hook behavior without bypassing platform controls.

Separate:
1. **Preservation checks:** safe branch/paths, no secrets, dependency inventory, storage headroom, native hooks.
2. **Milestone checks:** relevant functional/visual/budget requirements for this stage.
3. **Release acceptance:** complete product gates on final immutable artifacts.

Incomplete gameplay is allowed in a clearly marked preservation checkpoint. A failing release gate must not trap valuable source uncommitted forever. Conversely, a checkpoint never turns that failure into PASS.

Push only the explicit current platform-assigned branch. No force/all/mirror push, reset/rebase/history rewrite, or branch switching as a shortcut. Verify the remote commit AND required binary bytes. Verify LFS/Release content separately. Do not claim that HEAD equality preserves uncommitted changes.

Remote-ahead/divergent state: inspect ancestry and preserve local work first; use fast-forward only when graph and worktree permit, otherwise a reviewed non-rewriting merge on the same assigned branch when authorized. Preserve ambiguous/protected user work and ask only for the indispensable decision. No blind pull or overlays of disconnected remote versions.

## 5.5 Recovery is an executable acceptance test

At feasibility, after first approved art, after the vertical slice, and before final release, recover a pinned checkpoint in a separate scratch directory using GitHub alone:
1. Retrieve code, lockfiles, registry, recipes, masters, and required original inputs.
2. Retrieve and hash actual LFS/Release/Git asset bytes.
3. Open at least one editable authoring master and confirm linked files are present.
4. Install the locked supported toolchain/dependencies where permitted.
5. Build both editions and run relevant offline/functional checks.
6. Compare exact hashes where determinism is promised; otherwise compare approved semantic outputs and preserve the published exact derivative bytes.

Do not delete the live checkout for a recovery drill. A scratch recovery is not a full platform reset. Report its true scope and any unavailable runtime capability.

---

# 6. Local working-set architecture — do not repeat the storage deadlock

GitHub is the durable full project. The Arena checkout is a bounded ACTIVE WORKING SET, not a requirement to materialize every source asset, every past binary, and both maximum-sized releases simultaneously.

Measure separately: apparent worktree bytes, `.git` bytes, allocated bytes where relevant, selected snapshot/diff bytes and file count, filesystem free bytes, peak job requirements, and remote repository/LFS/Release growth. Scratch may share the same filesystem; free gigabytes do not clear the snapshot budget.

Use a conservative initial 120,000,000-byte active-workspace ceiling until the actual platform policy is verified. It is a project guard, not a claim of a filesystem quota. Respect any stricter real constraint. Never infer that the old 128 MB planning figure or a past doctor's scope is the new platform's exact guarantee.

Before a production package, estimate its retained outputs, commit growth, peak promotion/retrieval bytes, and working margin. As a starting planning target, retain at least 10,000,000 bytes of active-workspace headroom where feasible. A few kilobytes below the ceiling is not operational readiness.

- Keep full-resolution intermediates, DCC/browser installations, dependencies, and heavy builds in scratch; save unique outputs to GitHub before they are at risk.
- Keep compact curated images under `image/`; large review videos and immutable milestone builds may use verified GitHub Release storage.
- Selective asset hydration/sparse working copies are permitted only through documented dependency-aware recovery commands. Missing active inputs must produce a clear error, not a silent fallback.
- Do not set fragile index flags manually or delete tracked files and accidentally publish their absence as source removal.
- Do not reconstruct or replace `.git`, perform automatic destructive cleanup, or rewrite history to meet the limit. Ask for exact authorization for nonroutine Git maintenance if genuinely necessary.
- Use one accounting scope across comparable workspace measurements. Report scope changes explicitly.

**Residency change from the old PRD:** both HTMLs at their caps total 100,663,296 bytes, leaving only 19,336,704 bytes under a 120-million active ceiling for Git, source, and everything else. Therefore final artifacts are exported/tested in scratch and preserved on GitHub; both need not reside permanently in the compact workspace. The exact downloadable DELIVERY export is unchanged. If the owner additionally requires local co-residency, prove the peak arithmetic before committing to that architecture.

Suggested new root layout (adapt minimally to the new repository, no nested Git):

```text
README.md
AGENTS.md                       # short operating rules pointing to this PRD
package.json / package-lock.json
.gitattributes / .gitignore
src/                            # application, not a gallery-only demo
data/                           # actual content and edition definitions
assets/
  manifest.json
  licenses/
  sources/                      # verified Git/LFS inputs or explicit hydration entries
  masters/                      # editable originals, Git/LFS or verified Release location
  runtime/                      # selected build variants
art/                            # look bible, project-owned references, review decisions
image/README.md                  # owner's curated actual-game image index
image/*.jpg or *.webp
docs/PRD.md                     # ONE canonical copy of this document
docs/STATE.json                 # ONE current machine-readable execution state
docs/TASKS.md                   # concise outcome-based queue
docs/DECISIONS.md               # meaningful choices, not routine activity
reports/                        # compact artifact-bound evidence
scripts/                        # packaging/tools, not a broadly ignored build/ source folder
.github/workflows/              # only when actually supported and useful
```

No mirrored PRD/STATE/NEXT_ACTION trees. Generated summaries must be one-way derived, not independent editable authorities. Test ignore patterns so maintained templates/scripts cannot disappear under a broad `build/` rule.

---

# 7. Character and asset production pipeline

## 7.1 Source policy

Prefer verified CC0; CC-BY is allowed with correct redistribution and in-game/document credits. Fonts: OFL. Code: compatible MIT/Apache or explicitly reviewed dependency terms. Record commercial-use/modification/redistribution requirements of exact models, textures, rigs, motions, and embedded components—not just the exporter code.

Do not use NC/ND, unclear, paid/login-restricted packs, Mixamo, Sketchfab downloads, or purchases without explicit revised authorization. Source families from Quaternius, KayKit, Kenney, Poly Haven, ambientCG, OpenGameArt, and similarly clear sources are candidates, not blanket approvals. Follow only permitted network routes; a third-party mirror needs exact provenance evidence.

Archive acquired original bytes and applicable notices to the new GitHub project. A private repository does not create redistribution rights.

## 7.2 Source selection is a complete pipeline decision

Screen a bounded set of materially different source+rig+animation+material combinations. Reuse prior failed findings as research, not proof that the new candidate passed. Select by total production work and complete byte feasibility, not file size, number of aliases, or polygon count alone.

Inspect face/hands, adult human proportions, clothing conversion potential, UVs, rig, deformation, native animation compatibility, equipment, available authoring capability, and complete LITE cost. A casual dress, bald-looking figure, or chibi knight is not acceptable final heroine identity.

An unfinished source need not arrive Tier 3. However, a candidate with no credible complete route must be parked rather than repeatedly resized. The old raw-size >6× final-budget rule becomes an early risk flag, not an automatic rejection: measured viable processing is the deciding evidence. This changes only source screening, not final quality or byte caps.

## 7.3 Authoring tiers and required operations

- Tier 1: registered source, direct use/minor variation; not accepted final hero/boss quality.
- Tier 2: meaningful source-based assembly, rig/equipment/material work and adapted animation.
- Tier 3: actual Blender-authored details over Tier 2—armor, cloth, sigils, forms, attachments—with editable master and demonstrated export/readback.
- Tier 4: optional lawful local generation of STATIC props only; not a shortcut for characters or authorship evidence.

Heroes and bosses require Tier 3 minimum. The source-triangle fraction rule below remains mandatory for applicable classes; entirely source-free hero construction needs an explicit amendment, not relabeling.

**Owner amendment PRD-7.3-MPB-01 (2026-12-20; baseline PRD SHA-256 `3f55c0e13ae057da39581f4e650afcae8ef6f338cad5317ed447af604ebcee95`):** The owner ratifies the pinned MPFB2-generated base as the starting source for the first heroine only. This is a narrow source-route authorization; it does not classify the base or finished heroine as accepted, does not grant visual approval, and does not waive Tier 3, any §7.4+ requirement, the ≥50% registered source-triangle contribution floor, or any budget, rig, animation, equipment, runtime, preservation, recovery, or edition requirement. Existing §7.3 text above remains in force for all other characters and source-free routes. Preserve the exact generated starting base, generator inputs/settings, provenance, licenses, and stable source identity before further edits. If the §7.4 source-triangle contribution rule cannot be measured faithfully for this derivative, stop that qualification claim and seek only the necessary metric clarification; do not change its denominator or reset registration after edits.

Normalize scale/orientation/grounding, correct rest pose, unwrap/repair UVs, atlas materials, bake AO/curvature, author meaningful material masks and surface detail, rig/weight details, fit equipment, author/retarget missing semantic clips, and export FULL/LITE with class audits.

Flat-source enrichment must use material-appropriate cloth/leather/metal/skin/bone detail, not random noise to trick color statistics. Preserve face/hand detail and palette cohesion.

Standard humanoid rig: compatible with the Quaternius UAL hierarchy, extended with real cloth/hair chains. A different source rig may be preserved through a validated mapping if all required runtime behaviors and thresholds remain satisfied; do not blindly rename bones. Creatures use their appropriate rigs/libraries.

## 7.4 Quantitative character floors

All classes use real `SkinnedMesh`, meaningful skeleton/weights, textures, and semantic animation.

| Class | FULL triangles / joints / materials / blended ratio | LITE triangles / joints / materials / blended ratio |
|---|---|---|
| hero | 6,000–25,000 / ≥40 / ≥5 / ≥0.10 | 2,500–8,000 / ≥40 / ≥3 / ≥0.10 |
| npc | 2,500–12,000 / ≥30 / ≥3 / ≥0.05 | 1,200–5,000 / ≥30 / ≥2 / ≥0.05 |
| boss | 8,000–40,000 / ≥20 / ≥4 / ≥0.05 | 3,000–12,000 / ≥20 / ≥3 / ≥0.05 |
| elite | 3,500–15,000 / ≥20 / ≥3 / ≥0.05 | 1,500–5,000 / ≥20 / ≥2 / ≥0.05 |
| enemy | 1,800–8,000 / ≥15 / ≥2 / ≥0.05 | 800–3,000 / ≥15 / ≥1 / ≥0.05 |
| wildlife | 600–3,000 / ≥8 / ≥1 / ≥0.05 | 300–1,200 / ≥8 / ≥1 / ≥0.05 |

Blended ratio: fraction of vertices with at least two nonzero influences. Unweighted vertices ≤1%. Do not inflate joints/material slots/triangles to game metrics.

Required semantic actions by class:
- **hero (23):** idle, walk, run, sprint, jump, fall, land, dodge, block, parry, light1, light2, light3, heavy, skill1, skill2, skill3, hit, stagger, death, interact, heal, switch.
- **npc:** idle, walk, talk, react.
- **boss:** idle, move, attack1, attack2, attack3, attack4, hit, death, intro; also the genuine unique signature and all attacks required by its encounter.
- **elite/enemy:** idle, move, attack1, attack2, hit, death.
- **wildlife:** idle, move, attack1, hit, death.

Additional blocking checks:
- Relief ratio = mesh triangle area / convex-hull surface area: initial 1.5 for hero/NPC/boss/elite; 1.35 enemy; wildlife exempt. Calibrate only with a primitive negative fixture and ≥3 genuine real-source positives, within 1.3–1.8; document evidence. It supplements, not replaces, visual review.
- Character base-color maps: per-channel standard deviation ≥12 and ≥64 quantized unique colors; solid-color material surface coverage ≤20%. No noise-only false compliance.
- ≥95% triangles with nondegenerate UV area; every non-glass material has a base-color map. Appropriate normal and packed ORM maps required for finished PBR characters.
- Source-triangle contributions recorded before merge/compression; recomputed total within 2%; verified registered source contributions ≥50% for hero/NPC/boss/elite. Metadata alone does not certify source lineage.
- Each required clip ≥2 keyframes; at least one joint changes ≥3° in idle or ≥15° otherwise. Idle not bind/T-pose. These tests are necessary but not sufficient for semantic actions.
- Hero height 1.55–1.95 m, feet within ±0.05 m of ground, faces +Z, finite vertex/normal/weight/transform data.
- Equipped weapon origin within 0.15 m of designated hand/forearm socket at first idle frame; verify fitted appearance and motion as well.
- Reject misleading primitive actor construction. Name lint is a supporting heuristic, not sole evidence; renaming `Cube` does not qualify geometry.
- Required actions and timing are listed in Annex A. No generic skill clip or duplicate alias substitutes for distinct specified action semantics.
- Walk/run foot sliding <5 cm; crossfades 0.1–0.2 s; movement+block layering; correct movement curves; secondary motion ≤12 chains per hero FULL / ≤6 LITE.

After initial acceptance, lock per-asset measurements: triangles ≥90% of accepted lock, joints ≥lock, materials ≥lock−1, maximum texture dimension ≥75% of lock, while retaining all absolute floors. Any approved improvement can update a lock through review, never silently lower quality.

## 7.5 First heroine must be finished end to end

Choose one named sister for the first complete benchmark. Required result:
- Legally verified source and GitHub-preserved editable master.
- Finished face/hands/hair/outfit/equipment matching her identity.
- All 23 actual actions: idle, walk, run, sprint, jump, fall, land, dodge, block, parry, light1, light2, light3, heavy, skill1, skill2, skill3, hit, stagger, death, interact, heal, switch.
- Verified equipment socket and moving fit.
- Qualified FULL/LITE variants, complete budget, actual offline runtime.
- Ordinary input controls a visible actor; camera follows actor state, not vice versa.
- Owner-visible screenshots/motion and explicit visual approval.

A viewer is useful for inspection, but normal application integration is required before this milestone closes. Do not produce all three deficient sources before proving one complete route.

---

# 8. Size, payload, and performance contract

1 MiB = 1,048,576 bytes. In the following per-asset table, MB = 1,000,000 and KB = 1,000 bytes; category allocations are MiB. Record integer-byte conversions in tooling to prevent unit drift.

## 8.1 Final category allocations

| Category | LITE MiB | FULL MiB |
|---|---:|---:|
| Code, game/data JSON, unmarked bytes | 3.0 | 3.5 |
| Heroes + NPCs, including sister equipment | 2.2 | 5.0 |
| Enemies | 1.8 | 5.0 |
| Bosses | 7.0 | 18.0 |
| Environment: meshes, terrain, tomb data | 4.5 | 12.0 |
| Standalone shared PBR textures | 4.0 | 12.0 |
| Sky | 0.5 | 2.0 |
| Shared animation libraries | 1.3 | 3.0 |
| Audio | 2.2 | 4.5 |
| UI/fonts/icons/VFX atlas | 0.5 | 1.0 |
| Unused reserve | 1.0 | 2.0 |
| **Total including reserve** | **28.0** | **68.0** |

Reserve is unspent capacity, not a payload block. Category reallocation requires a logged measured decision, unchanged total caps, and minimum unused reserve of 1 MiB LITE / 2 MiB FULL in the planned model. No unexplained double-counting or free shared assets.

## 8.2 Per-asset final embedded-byte ceilings

| Asset | FULL | LITE |
|---|---:|---:|
| Hero ×3, including all her equipment variants | 1.2 MB | 0.5 MB |
| NPC ×8 | 0.17 MB | 0.08 MB |
| Normal enemy ×10 | 0.20 MB | 0.06 MB |
| Elite ×10 | 0.25 MB | 0.09 MB |
| Wildlife ×3 | 0.15 MB | 0.07 MB |
| Boss base model, plan 17 | 0.55 MB | 0.20 MB |
| Boss delta ×50 incl. signature clip/attachments | 0.14 MB | 0.065 MB |
| Final boss extra allowance | +0.9 MB | +0.2 MB |
| Environment mesh average / single maximum | 0.04 / 0.15 MB | 0.015 / 0.06 MB |
| All environment meshes combined | 9.0 MB | 3.2 MB |
| Terrain height+splat per region ×10 | 0.20 MB | 0.08 MB |
| PBR material set, at least 40 | 0.28 MB | 0.095 MB |
| Sky per region, LITE may share 3 | 0.19 MB | 0.15 MB |
| Music track, at most 12 | 0.22 MB | 0.10 MB |
| SFX average, at most 150 | 12 KB | 6.5 KB |
| Shared animation libraries total | 2.8 MB | 1.25 MB |

These are final embedded contributions, not raw `.glb` sizes. Assign shared animation/material costs once to explicit categories and test category AND complete-game projections. A nearly 500 KB base-only LITE heroine does not prove a viable complete pack.

Pack framing and base64 overhead count. Sum measured marked payloads plus all unmarked code/framing bytes exactly to final file length. Compressed-storage bytes and raw decoded bytes must be recorded separately. No budget acceptance from synthetic compression fixtures alone.

## 8.3 Optimization ladder and feasibility models

Apply in order where relevant: remove genuinely unused data/deduplicate → share geometry/atlases/materials/clip libraries → meshopt and quantization (starting position 14-bit, normal 8-bit, UV 12-bit) → animation key reduction/resample FULL 24 fps / LITE 15 fps with semantic quality preserved → texture optimization within floors → smaller sky → permitted audio encoding → gzip only when ≥5% final saving and supported offline decoder behavior is verified.

Character atlas target: albedo FULL ≤1024² / LITE ≤512², normal and packed ORM. Hero/boss texture floors FULL ≥512 / LITE ≥256; other classes ≥128. Use WebP albedo q80–85 and normals around q90 subject to inspected artifacts. Multiple meaningful materials may share the atlas.

Sky target FULL 1024×512 LDR; LITE 256×128 plus gradient. Audio target Opus/OGG mono: FULL music 32 kbps 35–45 s loops, LITE 16 kbps at 22 kHz 30–40 s loops; SFX 16–24 kbps mostly <1 s. Verify codec compatibility in actual target browsers.

End of first art/asset feasibility: measured complete-game size model ≤90% of both caps. From factory expansion onward: projected use ≤95% of each cap, with reserves retained. Use representative real assets and uncertainty ranges; do not multiply only the cheapest examples or omit remaining content.

If scope, quality, and caps cannot coexist after supported optimization, raise an explicit feasibility decision. Do not silently reduce content/quality, promise the impossible, or spend weeks optimizing an intrinsically unsuitable source.

## 8.4 Runtime targets

FULL: 60 FPS target, ≤2,500 draw calls; LITE: 30 FPS, ≤1,200 draw calls, on documented representative mid-range hardware. FULL memory target ≤1.5 GB; LITE ≤600 MB where meaningful measurement is available.

Specify hardware, resolution, preset, scenario, warm-up, duration, frame-time distribution, and measurement method before claiming performance qualification. Software rendering proves neither target FPS nor representative GPU memory. JS heap is not total process/GPU memory.

Use fixed-step simulation, pooling, frustum/distance culling, three-level LOD, instancing, skeleton update LOD, chunk streaming, shader warm-up, budgeted uploads, dynamic resolution 0.6–1.0, and tested resource ownership/disposal. Repeated travel/reload/respawn must show stable resource behavior rather than monotonic growth.

---

# 9. Application architecture and correctness

Use exact pinned, available versions of Three.js/WebGL2, meshoptimizer, glTF Transform, image processing, bundler, browser automation, and static BVH tools. Commit the lockfile and runtime/tool version constraints. Do not copy old pins without availability testing.

Bundle one IIFE with embedded CSS/data/assets. Bundle MeshoptDecoder. Parse GLB from `ArrayBuffer`; avoid external loader URLs. Use embedded image decoding with tested browser support. No required Draco/KTX2, service worker, CDN, runtime asset download, or `crypto.subtle` dependency. Use established pure-JS checksums/hashing libraries where appropriate; checksums are not save authenticity/security claims.

## 9.1 Simulation and rendering separation

A controlled actor owns simulation position, collision volume, resources, action timing, equipment state, and life state. The camera follows actor state. A viewer/free camera is diagnostic only.

Explicit fixed-step order: input intent → action/timing/movement → world collision → skeleton/socket pose → temporal contacts → damage/status/events → progression/save effects. Rendering interpolates without applying simulation twice. Pause and focus/UI changes must have defined behavior.

Integrate through small modules: core loop/input/events/RNG; renderer; assets/registry; world/streaming/navigation; actors/animation/spring bones; combat; boss modules; RPG/progression; UI; audio; save; edition config; diagnostic tools. Do not grow a monolithic main.js or make galleries the only working runtime.

## 9.2 Combat correctness

Implement actual source-action timing, startup/active/recovery windows, cancel rules, resource costs, poise, status buildup, damage/resistances, targeting, blocking/parry/riposte, death and skills.

Temporal melee must cover previous/current weapon/socket transforms, translating/rotating weapons, moving targets, active-window boundaries, and exactly-once hit IDs. Use tested continuous/conservative swept contact or bounded adaptive substeps. A capsule distance test at only the current pose is not swept melee.

Damage resolves at contact time, including the original 0.25-second dodge window and parry windows. Test boundary behavior, paused clocks, skipped samples, first active sample, multi-hit windows, teleports, and stale/dead targets. Do not inflate hitboxes or lengthen invulnerability to conceal errors.

## 9.3 World/geometry correctness

Real controller with gravity, ground/ceiling contact, capsule/static BVH collision, step height 0.35 m and slope limit 50°. Test doorway clearance from both sides, off-center/diagonal approaches, equipment/camera clearance separately, and visible mesh versus collider alignment.

Do not freeze a collider count as a product requirement. Preserve intended geometry behavior, not an arbitrary historical number.

## 9.4 Save/progression contract

Use versioned schema/migrations, localStorage keys `sunfall_save_v1` and `sunfall_save_v1_backup`, pure-JS checksum, backup fallback, real file-picker JSON import and file-download export. Cross-edition compatibility is mandatory. Settings may use a separate versioned store.

Persist sisters/stats/resources/equipment/skills, Embers/flasks/relics/fragments, shrines/region/tomb, bosses/quests/chapters/lore, death drop/recovery, chests/puzzles/shortcuts, safe spawn and relevant world/RNG state. Do not serialize render/GPU objects.

Validate imports completely before applying them. Apply world state bidirectionally and idempotently: loading unsolved after solved must restore the gate, collider, lights, and interactions—not just flags. Import/reset/new-game/teardown invalidate stale asynchronous leases/events.

Fragment awards and encounter completion must be idempotent. Repeated victory, retry after interruption, older-save import, or stale callback must not duplicate rewards or mutate a different game.

Test migrations, malformed/truncated/oversized saves, checksum failures, backup recovery, blocked localStorage, restart, actual export/import, solved↔unsolved, FULL↔LITE. Do not assume file-origin localStorage is shared across moved HTML paths; explicit export/import is a required portable handoff.

---

# 10. Environment, terrain, and content production

The full region/enemy/boss/tomb bible is in Annex A. Apply these production rules as well:

- Each region has at least 300×300 m playable surface, 64 m chunks, streamed ownership, navigable routes, ≥4 PBR materials from ≥40 shared sets, weather/light/audio identity, and a readable landmark.
- Terrain baseline: FULL 256² / LITE 192² 16-bit heights with row-delta/DEFLATE storage; splat 128² RGBA WebP; fine detail may be procedural. Store/verify actual decoder parameters, precision, slope/layer rules, edge behavior, and complete payload bytes.
- Deterministic project-authored generation is allowed. Document algorithm, inputs/licenses, seed, authoring constraints, and recipe. “Procedural” alone is neither provenance failure nor art acceptance.
- Terrain support checks and collision must respect the actual controller radius, slopes, step limits, seams, approach corridors, and streaming boundaries. Inspect ordinary actor-follow traversal, not only a test-camera render.
- ≥200 semantically distinct source environment meshes total; raw node count or geometry signatures are supporting data, not automatic proof of distinct designs.
- Density floor: ≥600 FULL / ≥250 LITE props within 80 m of each region spawn; ≥40/20 props per tomb room. Count active appropriate visible placements, not hidden source libraries. Achieve richness through purposeful composition and instancing, not repeated candle clutter or blocked paths.
- Tombs: 6–10 rooms, unique graph topology, signature spatial room, ≥1 puzzle/hazard, elite encounter, shortcut, and boss arena. A changed seed/hash/name does not make the same layout genuinely unique.
- Build a connected tomb as a bounded package. Finish walls/floors/overhead/portals/joins/terminal conditions and sightlines before endlessly exposing the next unfinished room.
- Actual FULL CSM: 3 cascades, 2048 shadow maps; LITE one follow-camera 1024 map. Active room PointLight pools ≤6 FULL / ≤3 LITE. Implement actual features, not configuration labels alone.
- Static BVH collision, appropriate region/tomb navigation, LOD/instancing/culling/unload. Only permitted decorative differences between editions.

**Boss production:** retain the 12 archetypes and exact named mappings. Base reuse ≤4 within compatible archetype. The listed distribution requires 17 planned compatible bases; do not use a global ceil(50/4) shortcut that ignores archetypes. Each boss: ≥3 unique attachments, ≥60 distinct attachment meshes globally, ≥5 attacks with ≥1 genuine unique signature clip, ≥3 mechanics including signature, 2 phases (final 4), ≥6 s intro, ≥2 interactive arena elements, defeat/death/Fragment progression. ≥40 attack modules and ≥25 mechanic modules, actually exercised by runtime content.

Factories produce integrated FULL/LITE assets, data, layout, collision/navigation, encounter behavior, and verification—not disconnected JSON arrays. Validate representative batches before scaling to 50.

---

# 11. Production sequence — art-first, integrated, bounded

Stages below replace the old operational milestone order. Original product obligations remain, including the broader asset-sprint scope. No fixed total duration is promised without measured throughput and actual tool availability.

| Stage | Required product outcome | Exit evidence / scaling restriction |
|---|---|---|
| P0 — Capability and durability | Working authoring/browser/package/GitHub paths; exact source/binary round-trip; measured active-set plan | Actual real-model edit/export/readback and clean retrieval. If blocked, resolve enabling decision before production expansion |
| P1 — Complete visual benchmark | One finished named heroine with all actions/equipment + one composed room + representative exterior, both editions | Qualified source/master/runtime, ordinary input, complete budget, images/motion/test build on GitHub, explicit owner visual approval |
| P2 — Combat encounter | Qualified heroine against one qualified enemy in the real world; movement, camera, melee/ranged/resource/defense/death feedback | Real ordinary-input encounter and targeted correctness tests; no camera combat substitute |
| P3 — Named vertical slice | Ashen Crown hub → Cinder Vault → Ser Vaelor/Ember Mantle/braziers → Fragment → Dawn Shrine → save/export/import | Playable from title through reward/restoration in both editions; owner reviews actual build |
| P4 — Complete foundation and asset sprint | All 3 sisters, 9 skills, ≥6 enemies, ≥3 bosses across 3 archetypes, ≥40 environment pieces, ≥8 PBR sets, sky; RPG/AI/save/factory contracts | Original asset-sprint quality/semantic/budget obligations, quality lock, clean GitHub recovery, no false acceptance of fixtures |
| P5 — Content factories and representative batch | End-to-end region/tomb/enemy/boss factories; 5 real boss outputs; progression/quests/UI/audio | Actual playable products, uniqueness checks, ≤95% projected caps, throughput/risk forecast |
| P6 — Regions 1–5 | 25 named tombs/bosses and required regional enemies/quests/lore | Accepted batches, reachable progression, art review, real encounter coverage |
| P7 — Regions 6–10 | Remaining named content, wildlife, gating, final encounter and endings | Complete counts and playable content graph, not metadata only |
| P8 — Full story/polish | All NPCs/chapters/quests/lore/endings, accessibility, audio, lighting, VFX, art/animation review | No open High visual defect; owner reviews content-complete presentation |
| P9 — Optimization and compatibility | Budget/performance/resource stability and browser matrix without quality erosion | Actual measured artifacts, locked-quality compliance, honest hardware scope |
| P10 — Final release and recovery | Complete acceptance on the exact released FULL/LITE pair; all source/masters/releases preserved | Downloaded final-copy verification, full GitHub recovery, final report and links |

Do not gate every engine task behind final art. Fixture-tested engine preparation is legitimate but does not close production-asset or playable-milestone gates. Keep at most two product workstreams plus necessary preservation/validation active.

If stage P1 cannot be achieved with permitted tools, sources, quality, and budgets, do not spend further milestones generating a lower-quality game. Present the concrete feasibility conflict and approved options.

## 11.1 Vertical-slice forcing function

Title → New Game → visible qualified sister → real Ashen Husk/Cinder Knight encounter → intentional Cinder Vault traversal/puzzle/hazard/elite/shortcut → Ser Vaelor with working Ember Mantle/braziers, attacks/phases and interactive arena → death/Fragment → Dawn Shrine → save → reload → actual export/import restores correct world.

This is an INTERIM slice, not the full game, and not a substitute for all three sisters/full original content. Test hooks may accelerate automation but must not be the only way to enter, fight, interact, or finish the slice.

---

# 12. Owner-visible progress and GitHub images

The owner must never need to infer appearance from test counts.

Maintain `image/README.md` with embedded relative links to a small curated set of real current-game screenshots. At visual milestones include room/exterior, full-body hero, face/equipment detail, and actual encounter where implemented; matched editions when meaningful. Keep image names stable where useful, and archive major historical sets through verified Release storage rather than unbounded binary history.

Captions must identify edition, actual source/build identity, renderer, ordinary camera versus override, ordinary input versus QA hook, and known visual limitations. If no production heroine exists, state exactly that—do not supply a fake image to fill the slot.

Publish images and retrieve their actual remote bytes. Provide verified GitHub folder, README, immutable image/build commit or Release links in concise Persian. Local viewer display alone does not fulfill a GitHub-image deliverable.

For motion, publish a compact video through verified GitHub storage if supported; otherwise provide the playable build and a real action contact sequence. Still images alone do not prove deformation or semantic motion.

Routine engineering does not require repeated user permission. Deliberate art approvals, unresolved rights, purchases, infrastructure, and protected/unrelated user changes do.

---

# 13. Verification and evidence architecture

Use a small real command interface and test runner, not an army of report-writer scripts. Useful names include `status`, `build`, `test`, `verify:offline`, `verify:assets`, `verify:content`, `verify:parity`, `verify:budget`, `verify:workspace`, `verify:recovery`, `capture`, `checkpoint`, and `accept`. Equivalent names are fine; commands must perform the actual work. Add factory commands only when their products exist.

Evidence records: requirement/gate ID, schema, command/tool/version, exit result, source identity including relevant uncommitted diff when applicable, exact artifact bytes/SHA-256, actual edition/asset/actor coverage, input hashes, measurements, capture/log references, renderer, limitations, and observed timestamps with clock source.

- A PASS JSON with a timestamp is not evidence that a validator ran. Acceptance executes/validates real checks and referenced bytes.
- Reject empty actor coverage, missing inputs, wrong edition, changed artifacts with old evidence, and unresolved production references.
- Age alone is not validity. Bind evidence to relevant inputs and outputs; preserve historical records unchanged.
- When an older builder/hash is unavailable, preserve the historical limitation and make a fresh consistent build/capture. Do not make finding the old builder a permanent prerequisite for all new evidence.
- If machine and platform clocks differ, retain observed values and discrepancy; use source/hash/execution sequence for identity. Do not forge timestamps or discard otherwise verifiable work solely because the clock is wrong.
- Heavy browser tests run with resource-aware concurrency; instrument a timeout with lifecycle/readiness/error data. A missing old trace does not prevent a new bounded instrumented reproduction. Do not just increase waits or remove assertions.
- Test application-ready conditions, not only DOMContentLoaded or arbitrary sleep.
- Distinguish fixtures, integration via test hooks, automated real input, manual gameplay, and representative hardware tests.

## 13.1 Regression scenarios required by the previous failure history

Include negative/positive tests for:
- Clean recovery with missing local caches and optional sources.
- Required maintained build inputs hidden by ignore patterns.
- Byte hashes versus Git/LFS/storage hashes.
- Wrong branch, remote-ahead state, failed push, unrelated dirty files, protected paths, native hook behavior.
- Solved→unsolved and unsolved→solved import physically restoring colliders/meshes/lights.
- Reward duplication and stale callbacks after reset/import/teardown.
- Swept blade tunneling and hit-time dodge/parry windows.
- Doorway center/edge/diagonal passage versus visible mesh and capsule dimensions.
- Terrain chunk seams, slopes, support sampling, approach clearance, unload/disposal.
- Ordinary input controlling the actor rather than the camera.
- Final acceptance refusing mutated HTML, absent assets, empty manifests, fake self-asserted reports, and incompatible edition data.

---

# 14. Final acceptance — all 19 original obligation groups retained

`accept` must report each group explicitly, even if runners share code. It must operate on the exact downloaded release candidate artifacts, not an old protected build or unrelated scratch pair.

**Hard groups 1–15:** no silent skips or waivers.

| # | Gate | Required real proof |
|---|---|---|
| 1 | Delivery | Exact four-file export, correct sizes/hashes/readme/status; no hidden export strays |
| 2 | Budget | Actual final total/category/per-asset accounting, reserves/projection and complete assets |
| 3 | Working-set/storage compliance | Measured current active workspace/snapshot safety and tested selective recovery, not mandatory full-archive co-residency |
| 4 | Offline | Both moved HTMLs run through `file://` with network disabled, zero attempted external requests and no required server |
| 5 | Assets/provenance | Audit assets EXTRACTED from final HTML, class floors/source lineage/licenses/materials/actions/equipment/Tier-3 evidence |
| 6 | Runtime actors/visible world | Real skinned animated actors and visible-asset inventory; no production primitive substitutes or invisible-player acceptance |
| 7 | Shots | Required actual region/hero/tomb/arena coverage and sanity checks in both editions |
| 8 | Quality lock | All locked asset metrics and absolute floors preserved |
| 9 | Density/source diversity | Original active scene densities and ≥200 distinct environment source meshes without hidden-library count gaming |
| 10 | Complete content | All fixed counts, story/quest/lore/endings and reachable references actually implemented |
| 11 | Boss/tomb structure | Archetypes/base limits/signatures/modules/phases/interactive arenas; genuinely distinct traversable tombs |
| 12 | Parity | Actual consumed gameplay data/logic/topology and logical asset IDs match; compatible save handoff |
| 13 | Full smoke | Title→new game→move→attack→dodge→menus→region load→tomb entry/exit→boss intro→save→reload, both editions |
| 14 | Save | Migrations, valid round-trip, corruption backup, real file import/export, cross-edition, bidirectional world restore |
| 15 | Recovery | Three or more correctly scoped successful clean GitHub recoveries across production, including final required originals/masters/artifacts |

Original final QA groups 16–19 retain their limited-known-failure policy; they are not permission to omit implementation:
- **16 Boss automation:** all 50 encounters exercise every attack module at least once, complete death/reward, no NaN/softlock. This is not a fun/difficulty proof. At most 3 boss automation failures may be FAIL_KNOWN after 3 genuine recorded repair cycles, with all underlying hard content requirements still satisfied.
- **17 Metrics/memory:** record real frame-time/memory/resource data and method. Software-only pass means demonstrated stability/no runaway for that environment, NOT 60/30 FPS certification. Any representative-hardware gap must be prominent in the release report. Known issues require 3 genuine repair cycles where repair is applicable; unavailable hardware is a measured limitation, not fabricated cycles.
- **18 Visual review:** latest actual review exists, owner approvals recorded, ZERO open High findings; Medium findings on ≤10% of reviewed items. High issues—T-pose, missing/stretched textures, floating weapons, invisible parts, primitive-looking accepted art—are never waivable.
- **19 Browser matrix:** real Chromium execution required; test Firefox and Edge where available and record actual versions. Unavailable targets receive explicit SKIPPED_WITH_REASON under the original browser policy, never a claim of broad compatibility.

Shot sanity baseline: 960×540, both editions; each of 10 regions wide+hero views plus original tomb/arena coverage. Clarification for this restart: at least 2 tomb shots and 1 arena shot PER REGION. Per-image channel stddev ≥15, ≥2,000 quantized colors, no dominant quantized color >60%, mean luminance 0.06–0.85; hero pixel height ≥25% in hero shots by verified visibility comparison. These are supporting hard checks, not an aesthetic certificate.

Statuses: PASS / FAIL / BLOCKED / documented FAIL_KNOWN or permitted SKIPPED_WITH_REASON. Overall FINAL is impossible with a failed/blocked mandatory hard gate, missing valuable GitHub source, unresolved owner art approval, or open High visual issue.

---

# 15. Release, delivery updates, and durability

The NEW project's release outputs are not permanently frozen historical files. This PRD authorizes updating project-generated INTERIM releases after relevant stage checks, preserving a verified last-green rollback. It does not authorize touching the old project's protected DELIVERY or unrelated owner files.

Build candidates in scratch. Verify pair identity, applicable gates, exact bytes, and rollback retrieval. Publish the complete four-file export through the verified GitHub storage mode and mark its source revision and INTERIM/FINAL status. Both edition files and supporting checksums/readme must describe the same release.

Use a transactional publication manifest and supported atomic draft/finalization mechanism where available. Do not claim two independent file replacements are globally atomic. Detect partial publication, preserve last green, and recover from exact durable bytes. Never delete the only good build to make a new one fit.

Before final release, retrieve the published files and rerun final-copy checks. The release manifest pins the source revision and artifact hashes. Avoid circular self-hashes: record the source commit used for the build, then commit/publish evidence that references it.

The final Persian report links to: runnable FULL/LITE files, exact export, checksums, source revision, asset-master/recovery index, image README, acceptance result, real browser/hardware scope, and remaining permitted limitations. No “everything is complete” claim based solely on a green report generator.

---

# 16. Autonomous execution and fallback rules

## 16.1 Work selection

Use product-outcome tasks with requirement ID, prerequisites, concrete implementation result, relevant verification, fallback, and readiness boundary. No mandatory quota of 30/60 administrative tasks. Expand the next useful work only when needed.

One primary product objective, one independent objective, and necessary preservation/verification. Fix real over-serialization: implementation may depend on interfaces without depending on final art; accepted production gameplay still requires qualified assets.

Make reversible routine engineering/tuning choices within the PRD and record nontrivial choices. Do not claim provisional tuning is owner-approved. Ask only for indispensable consequential scope, rights, access, purchase, protected-work, or visual-approval decisions.

## 16.2 Bounded problem solving

For each significant blocker: observed failure → actual scope → falsifiable hypothesis → smallest discriminating experiment → measured result → next materially different route. After two equivalent failures without new evidence, change strategy. After three distinct disproved viable hypotheses, park that route with exact revisit trigger and continue independent useful work.

| Blocker | Legitimate alternative routes | Never do |
|---|---|---|
| Authoring runtime | Supported local bundle → authorized trusted dependencies → compatible supported runtime → concrete approved method/capability request | Repeat broken installs, ABI symlink tricks, unauthorized downloads, fake Tier 3 |
| Source unavailable/unclear | First-party exact bytes → explicitly traceable authorized source → different suitable legal source | Assume mirror license covers every part or label an unverified asset illegal |
| Candidate cannot fit complete budget | Shared rigs/materials/clips → measured optimization → better source family → feasibility decision | Optimize only base textures forever, cut mandatory quality/content |
| Bad materials/UV/retarget | Diagnose masks/rest transforms/mapping → native-compatible sources → actual authoring | Noise-only enrichment, arbitrary bone renaming, aliases as semantic actions |
| Dark scene/seam | Controlled geometry/material/light/post isolation → correct root cause/source module | Cover strips, global darkness/brightness, screenshot cropping as repair |
| Missing old build tool/trace | Preserve historical limitation → consistent fresh build/instrumented reproduction | Rewrite evidence or make lost history a permanent barrier |
| Workspace pressure | Stop duplicate generation → verified inactive hydration exclusions → measured architecture decision | Delete unique work, ignore `.git` growth, equate disk free space with policy headroom |
| Checkpoint refusal | Inspect exact predicate → correct approved input/review → narrow tested tooling repair | Disable hooks, endless global re-review, hide acceptance failure |
| Remote-ahead/checkpoint mismatch | Verify session/ref → preserve delta → reviewed non-rewriting integration | Reset, switch branch, blindly overlay remote files, force-push |
| Browser timeout | Explicit app readiness → serial/resource-aware reproduction → fresh trace → root-cause fix | Blind sleeps, removed assertions, fabricated browser PASS |
| External access unavailable | Exact enabling request + independent work | Promise unavailable infrastructure or unlimited background execution |

## 16.3 Communication and session boundaries

Do not send routine report-and-stop messages after a few meshes, tests, a capture, helper, state update, commit, or push. Continue the next safe authorized action while the current session and tools permit.

Necessary communication: visual approval package, requested image/build links, a real safety issue, an indispensable enabling decision, genuine platform boundary, and final delivery. These are not prohibited by quiet execution.

No prompt guarantees indefinite runtime, automatic restarts, processes after session termination, or tool access. Before a real boundary, save the exact next command/action, fallback, local-only inventory, verified remote checkpoint, and outstanding artifacts. Do not claim saved state if tools failed before it was written.

If even a minimal executable stops responding, make one bounded tool-health check, inspect supported process controls, and preserve the filesystem. Do not keep spawning jobs, kill unknown processes, delete lockfiles, or recreate the checkout.

---

# 17. First execution window in the NEW repository

Perform in order, continuing between steps where permitted:
1. Save this complete document once as `docs/PRD.md`; record its hash. Verify actual new repository and assigned branch. Preserve any pre-existing owner files.
2. Measure environment/storage/network/tool capability. Prove native GitHub source and binary round-trip using supported interfaces.
3. Select and verify the archival mode for original masters and release bytes. Demonstrate fresh download, not just upload/pointers.
4. Prove authoring import→real edit→export→reopen and browser offline rendering. If capability is blocked, issue the exact consolidated enabling request immediately rather than proceeding into weeks of environment decoration.
5. Choose one heroine/source pipeline and begin the complete art benchmark. Build only the minimum application/packaging required to inspect and control her in a coherent room/exterior.
6. Preserve selected original bytes, editable master, recipes, and runtime variants to GitHub. Perform the first isolated recovery.
7. Publish actual captures in `image/`, motion/playable build through the verified GitHub route, and request the deliberate visual approval.
8. Continue independent appropriate work while approval is pending; do not mass-produce unapproved art.

The first window may legitimately end at a capability or platform boundary. It must not pretend to have completed a heroine, a benchmark, or a recovery test that did not run. A genuine early feasibility FAIL is preferable to another long low-quality pseudo-production cycle.

---

# Annex A — Complete preserved gameplay and named-content bible

The following sections preserve the original sisters, animation, enemy, boss, environment, gameplay, story, and named-content requirements. They are included here so the new session needs no old attachment.

**Reference translation:** references below to old §2 mean this document's character/visual floors and action requirements; old §3 means this document's payload/size contract; old §6 means this document's asset pipeline; old §13.1 means the region table below. Old script/path names denote responsibilities, not a requirement to recreate the old folder layout. The new operational/storage/milestone rules above take precedence over historical operational phrasing in this annex. No product count, mechanic, name, or quality floor is waived.

## §7 SISTERS
---------------------------------------------------------------------
Hot-swap with 1/2/3. Shared: Embers (currency), heal flasks, Sun Fragments, map. Separate: HP, stamina, gear, skill tree, cooldowns. Tag-in strike: swapping within 0.5 s of a dodge triggers a short invulnerable entry attack. Inactive sisters recover stamina and 2% HP/s while safe. If one sister dies, the others continue. If all three die, respawn at the last Dawn Shrine and lose carried Embers at the death spot (recoverable once).

| Sister | Weapon | HP | Stamina | Resource | Style |
|---|---|---|---|---|---|
| Melika | twin falchions | 100% | 120% | **Tempo** (builds by consecutive hits, decays 4 s; boosts speed and skill power) | fast, evasive |
| Melina | longsword + ward shield | 130% | 100% | **Resolve** (builds by blocks/parries, spent for shield skills) | defensive, poise-heavy |
| Arnica | crystal bow-staff | 80% | 100% | **Arcana** (regenerates slowly, spent by skills/charged shots) | ranged, kiting |

Skills (Z/X/C):
- Melika: Ember Flurry (multi-hit dash), Shadow Step (blink behind target), Crimson Tempest (spin AoE, consumes Tempo).
- Melina: Aegis Slam (shield bash AoE, stagger), Dawn Bulwark (damage reduction + reflect window), Radiant Cleave (light wave).
- Arnica: Arcane Volley (3-bolt homing), Rift Snare (slow zone), Starfall (channeled AoE).
Each sister has 3 weapons (upgradable to +5), 15 skill-tree nodes, and 10 shared relics. Weapons are separate small glTFs on hand sockets with trail ribbons (inside the hero budget).

---------------------------------------------------------------------
## §8 ANIMATION
---------------------------------------------------------------------
- Required clips per class: §2.2.
- Source clips from UAL and compatible libraries; author missing/signature clips with `author_clip.py`. No placeholder poses.
- Combat timing data in `data/combat/<id>.json`: per attack frames for startup/active/recovery, hitbox shapes (swept capsules) per frame window, damage, poise damage, stamina cost, cancel windows. Telegraph ≥ 0.35 s for standard enemy attacks and ≥ 0.5 s for boss heavy attacks (with a visual cue).
- Dodge i-frames 0.25 s; parry window 0.15 s (Melina's shield parry 0.2 s); stagger/riposte window 1.2 s.
- Root motion is baked into movement curves; foot-sliding tolerance < 5 cm in walk/run.
- Secondary motion: spring bones for capes/hair/cloth, ≤ 12 simulated chains per hero (FULL), ≤ 6 (LITE).
- Crossfades 0.1–0.2 s; upper/lower body layering for movement + block.
- Boss animation sets are shared per archetype base; only signature attacks are unique per boss (intro/death may be shared, §3.3).
- Clips are stored in shared libraries by rig and referenced by id (counted in "animations").

---------------------------------------------------------------------
## §9 ENEMIES (23 distinct models)
---------------------------------------------------------------------
Two families per region (normal + elite) + 3 shared wildlife groups. Each uses a real skinned model meeting its Q-MIN class. Elites have unique attachments, bigger scale and an extra attack.

| ID | Region | Name | Class | Type |
|---|---|---|---|---|
| ENEMY_01 | 1 | Ashen Husk | enemy | humanoid, slow melee |
| ENEMY_02 | 1 | Cinder Knight | elite | armored humanoid, shield + sword |
| ENEMY_03 | 2 | Drowned Thrall | enemy | humanoid, grab/lunge |
| ENEMY_04 | 2 | Coral Revenant | elite | humanoid, trident, water bolt |
| ENEMY_05 | 3 | Bramble Stalker | enemy | quadruped, pounce |
| ENEMY_06 | 3 | Thornback Brute | elite | large humanoid, slam |
| ENEMY_07 | 4 | Tunnel Ghoul | enemy | crawler, claw combo |
| ENEMY_08 | 4 | Crystal Golem | elite | construct, shatter slam |
| ENEMY_09 | 5 | Dune Raider | enemy | humanoid, dual daggers |
| ENEMY_10 | 5 | Scarab Priest | elite | caster, summons scarabs |
| ENEMY_11 | 6 | Mist Hound | enemy | quadruped, fast bite |
| ENEMY_12 | 6 | Veil Sentinel | elite | humanoid, spear, teleports |
| ENEMY_13 | 7 | Frost Wight | enemy | humanoid, slow + freeze touch |
| ENEMY_14 | 7 | Rime Knight | elite | armored, greataxe |
| ENEMY_15 | 8 | Obsidian Soldier | enemy | humanoid, glass blade |
| ENEMY_16 | 8 | Magma Hulk | elite | large, fire slam, lava trail |
| ENEMY_17 | 9 | Shade Crawler | enemy | multi-limb, ambush |
| ENEMY_18 | 9 | Umbral Priest | elite | caster, shadow bolts |
| ENEMY_19 | 10 | Shard Wraith | enemy | floating humanoid, blink strike |
| ENEMY_20 | 10 | Prism Warden | elite | construct, beam |
| ENEMY_21 | shared | Crow Flock | wildlife | swarm of ≥ 8 skinned crow clones |
| ENEMY_22 | shared | Cave Bat Swarm | wildlife | swarm, erratic dive |
| ENEMY_23 | shared | Grave Rat Pack | wildlife | pack, bite |

AI: perception (cone + hearing), states (idle/patrol/alert/chase/attack/stagger/flee), group aggro, attack tokens (max 2 simultaneous attackers), waypoint navigation with BVH ray checks, leash and reset. Enemies drop Embers and flavor items. Every enemy attack is telegraphed.

---------------------------------------------------------------------
## §10 BOSSES (50 unique)
---------------------------------------------------------------------
- **12 archetypes:** A1 Knight, A2 Colossus, A3 Beast, A4 Serpent, A5 Winged, A6 Swarm, A7 Caster, A8 Multi-limb, A9 Aquatic, A10 Construct, A11 Undead Monarch, A12 Wraith.
- **Base models:** a base may serve **at most 4 bosses**; therefore ≥ 15 bases are required (plan 17: two bases each for A1, A2, A7, A8, A11; one for the others). Checked by `validate-bosses`.
- **Every boss has:** ≥ 3 unique attachments (≥ 60 distinct attachment meshes across all bosses is the floor), unique palette/emissive pattern and scale, ≥ 5 attacks (≥ 1 unique signature attack clip), ≥ 3 mechanics (including 1 signature), 2 phases (final boss 4), telegraphs, an intro cutscene (≥ 6 s, camera move and title card), an arena with ≥ 2 interactive elements, and a death sequence that drops a Sun Fragment.
- **Modules:** ≥ 40 attack modules and ≥ 25 mechanic modules in `src/boss/modules/`, chosen by boss JSON. No copy-paste bosses.
- Boss health bar with phase thresholds, poise bar and name. Boss arena fog-gate. Death → respawn at shrine without losing tomb progress.
- **Validation (`validate-bosses.mjs`):** counts, base reuse ≤ 4, attachments ≥ 3, attacks ≥ 5, mechanics ≥ 3, unique signature ids, phases, Q-MIN per boss in both editions, asset budgets.
- **Boss bot (`bot:bosses`):** headless run via `__SUNFALL_TEST__`; for each boss, enter the arena, force boss HP to 0 through test hooks while verifying each attack module fires at least once, no NaN, no soft-lock timeouts, the death sequence completes, and the Fragment is awarded. Report honestly. It does not prove difficulty or fun.

---------------------------------------------------------------------
## §11 ENVIRONMENT
---------------------------------------------------------------------
- Each region ≥ 300 m × 300 m playable surface; terrain per §3.6, chunked 64 m and streamed; PBR materials (≥ 4 per region, drawn from the shared ≥ 40 sets); foliage/props instanced with seeded scatter rules; rivers/lakes where relevant; weather and time-of-day preset; ambient audio; music track; fog; landmarks visible from afar.
- ≥ 200 distinct source environment meshes in total, kitbashed or from CC0 kits (Quaternius dungeon/nature, KayKit dungeon, Kenney, Poly Haven), sharing trim sheets (§3.6). Density minimums in §2.3.
- Tombs: interior instanced scenes (5 per region, 6–10 rooms each) built from modular kits (walls, floors, pillars, arches, doors, braziers, statues, coffins, rubble, banners, chains, bones, cobwebs, torches). Each tomb has a unique graph layout (hash unique across 50), a unique signature room, ≥ 1 puzzle or hazard type, ≥ 1 mini-boss/elite room, a shortcut, a boss arena, and ≥ 40 props per room (FULL) / ≥ 20 (LITE).
- Lighting: FULL 3-cascade CSM, 2048 shadow maps, hemisphere+ambient color per room, emissive torches with small PointLight pools (≤ 6 active lights per room FULL, ≤ 3 LITE). LITE one follow-camera 1024 shadow map.
- Collision: `three-mesh-bvh` for static meshes; capsule character controller; step height 0.35 m; slope limit 50°.
- Navigation: region waypoint grids; per-tomb waypoint graph from tomb JSON.
- Culling: frustum, distance fade, 3-level LOD, chunk unload. Budget ≤ 2,500 draw calls FULL, ≤ 1,200 LITE.

---------------------------------------------------------------------
## §12 GAME DESIGN
---------------------------------------------------------------------
### 12.1 Controls (rebindable except Esc)
W/A/S/D move · mouse look · Left mouse light attack · Right mouse heavy (Arnica: charged shot) · **Space tap = dodge; Space held > 0.25 s = sprint** (Left Ctrl optional rebind) · F jump · Left Shift block · Q parry · E interact · R heal · Middle mouse or Tab lock-on · Z/X/C skills · 1/2/3 switch sister · I inventory · M map · J journal · Esc pause. Never bind Ctrl+W. Gamepad (Standard mapping) is a Q-TARGET extra.

### 12.2 Systems
- Stamina, HP, poise, status buildup (burn, bleed, freeze, curse); damage types (physical, fire, frost, arcane, radiant) with resistances.
- Embers → level up (Vitality, Endurance, Strength, Focus, Resolve); weapon upgrades; 3 relic slots per sister; Dawn Shrines (checkpoint, rest, refill flasks, fast travel, level up). Resting respawns normal enemies, not bosses.
- Sun Flask: 5 charges at start (+1 per 10 fragments), refilled at shrines.
- Death: drop Embers at the death spot; one recovery attempt; a second death loses them.
- 50 Sun Fragments, one per boss. Every 5 fragments unlock a Dawn Boon (passive bonus).
- Difficulty tuned by `data/balance.json`; assist options (damage taken, stamina cost) do not change content.

### 12.3 Region gating and endings
- Region 1 open at start. Region N+1 opens after 3 tombs cleared in region N.
- Region 10 additionally requires 45 Sun Fragments (all bosses of regions 1–9).
- Endings at the Heart of the Sun: **RESTORE the Sun** (offer ≥ 40 fragments) or **LET THE SUN REST** (always available). Each has its own cinematic text sequence and credits.

### 12.4 UX
Title screen, new game/continue/load/import/export, settings (graphics preset, keybinds, volume, subtitles, camera sensitivity, FOV, assist), loading screens with lore tips, HUD (HP, stamina, resource, flask, sister portraits with swap cooldown), boss bar, compass/map, journal, inventory, credits (generated from registry). First launch runs a 5-second benchmark that picks a preset (FULL: High/Medium; LITE: Medium/Low) with dynamic resolution scaling 0.6–1.0.

### 12.5 Audio
Web Audio: music per region + boss + title (≤ 12 tracks), layered ambient loops, ≤ 150 SFX, simple reverb in tombs, spatial audio for enemies/bosses. No autoplay before the first user gesture. Encoding per §3.5 step 7.

### 12.6 Edition configs (`src/editions/*.json`; the only differences between editions)
- FULL: pixelRatioCap 2, target 60 FPS, shadowMap 2048, 3 cascades, bloom + SMAA, higher foliage density, mesh/texture tier "full".
- LITE: pixelRatioCap 1, target 30 FPS, shadowMap 1024, 1 cascade, no post, reduced foliage density, mesh/texture tier "lite".
Content (data JSON, quests, items, AI, bosses, tombs, saves) is identical. `validate-parity.mjs` compares the content-manifest hash and the LOGICAL asset-id lists of both builds (a LITE asset may share a file across ids, but every logical id must exist in both).

---------------------------------------------------------------------
## §13 CONTENT BIBLE
---------------------------------------------------------------------
### 13.0 Story
In the kingdom of **Aurelia** the Sun was shattered in an event called **the Sundering**. The three sisters are daughters of the seraph-priestess **Seraphine**. They gather 50 Sun Fragments from the tombs of fallen guardians. NPCs: **Orren** (shrine keeper), **Caldris** (blacksmith), **Haldis** (cartographer), **Tavi** (street-urchin guide), **Neris** (alchemist), **Pim** (merchant), **Valk** (veteran knight), **the Last Seraph** (lore keeper). Main quest: 10 chapters (one per region); side quests ≥ 20 (≥ 2 per region); lore items ≥ 100.

### 13.1 Regions
| # | Name | Palette / feel | Weather / light | Landmark |
|---|---|---|---|---|
| 1 | The Ashen Crown | grey, ember orange, charcoal | falling ash, red dusk | burned crown spire |
| 2 | The Drowned Kingdom | teal, bone, kelp green | rain, dim blue noon | half-sunken cathedral |
| 3 | The Thorned Expanse | olive, thorn purple, mud | overcast, wind | giant bramble heart-tree |
| 4 | The Hollow Mountains | slate, amber crystal, rust | dark, lantern light | colossal mine-gate |
| 5 | The Crimson Wastes | red sand, bleached bone, gold | harsh noon, dust storms | upturned hourglass ziggurat |
| 6 | The Veiled Forest | moss, silver mist, moon blue | heavy fog, moonlight | lantern-lit elder tree |
| 7 | The Frozen Reliquary | ice blue, white, pale gold | blizzard, aurora | frozen cathedral of relics |
| 8 | The Obsidian Dominion | black glass, magma red, bronze | embers, fire glow | throne of black glass |
| 9 | The Sunless Sanctum | indigo, void violet, cold white | permanent eclipse | broken sun-dial gate |
| 10 | The Fractured Dawn | prismatic light, ivory, gold | shard light, dawn fracture | floating shards around the Heart |

### 13.2 Tombs and bosses (ID = ordinal; BOSS_nn and TOMB_nn match)
| # | Tomb | Boss | Arch | Signature mechanic |
|---|---|---|---|---|
| 1 | Cinder Vault | Ser Vaelor the Unburnt | A1 | Ember Mantle reignites unless doused at braziers |
| 2 | Ashfall Catacomb | The Pale Cantor | A7 | Choir of Ash spirits buff him |
| 3 | Crown Foundry | Forgemother Brask | A10 | Molten Press floor plates heat in sequence |
| 4 | Hollow Throne Crypt | Kharn, Hound of Mourning | A3 | Pack Echo spectral hound clones |
| 5 | Ember Reliquary | Orsolya the Ash Wraith | A12 | Vulnerable only while lit by shrine flames |
| 6 | Sunken Cistern | Maru the Tideleviathan | A9 | Rising Water floods arena by phase |
| 7 | Pearl Crypt | Admiral Thessaly Drownwatch | A1 | Anchor Chain pull/sweep |
| 8 | Tidebell Sepulcher | Vyrn the Bell-Eel | A4 | Toll stun-wave; break the bells |
| 9 | Salt Vault | The Brine Choir | A6 | Swarm of singers; kill the conductor |
| 10 | Drowned Cathedral | Queen Nerissa of the Low Tide | A7 | Tidal Mirror reflects ranged |
| 11 | Briar Barrow | Thornwarden Ysolt | A8 | Vine limbs can be severed |
| 12 | Rootbound Crypt | The Hollow Stag | A3 | Antler beacons fire sunbeams |
| 13 | Bloomrot Vault | Mother Spore | A6 | Spore clouds cleared by fire |
| 14 | Gravewood Hollow | Gorran Barkhide | A2 | Living Grove: arena trees move |
| 15 | Thornheart Sanctum | Lady Vesperine | A12 | Petal Veil decoys |
| 16 | Deepvein Tomb | Ironjaw Dolmen | A10 | Crystal Overcharge |
| 17 | Echo Gallery | Skreel the Blind Wyrm | A4 | Hunts sound; no sprint or it dives |
| 18 | Lanternless Mine | Foreman Hask the Buried | A11 | Cave-in collapses sections |
| 19 | Anvil Deep | Thane Brogar Stonehand | A2 | Rune anvils empower throws |
| 20 | Geode Sepulcher | The Prism Matriarch | A8 | Beam refraction: redirect beams |
| 21 | Sandglass Tomb | Sultan Khet-Ra the Hourless | A11 | Time Slip rewinds position |
| 22 | Bone Bazaar Vault | Vulture-King Azrak | A5 | Dive bombs, carrion adds |
| 23 | Redglass Crypt | Zahra, Mirage Dancer | A12 | Mirage clones |
| 24 | Scarab Hive | Hive Regent Xul | A8 | Scarab armor sheds |
| 25 | Sunscorch Ziggurat | Colossus of Noon | A2 | Heat meter; shade needed |
| 26 | Mistroot Barrow | Ser Alder the Lost Knight | A1 | Fog duel; vision shrinks |
| 27 | Lantern Grove Tomb | The Wisp Mother | A6 | Wisps relight/extinguish |
| 28 | Moonbark Vault | Hirsa, Moon-Stag Spirit | A3 | Phases follow moon cycle |
| 29 | Whisper Hollow | Mask of Many Voices | A7 | Mimics the player's skills |
| 30 | Veilheart Sanctum | Tanith Veilweaver | A8 | Fog webs trap |
| 31 | Rimebound Crypt | Jarl Ulfrik the Frostbound | A11 | Freeze buildup zones |
| 32 | Glacier Choir Vault | Syrael the Ice Wyrm | A5 | Blizzard gusts push |
| 33 | Shiver Cairn | Frostfang Alpha | A3 | Pack hunt coordination |
| 34 | Cold Forge | Hrimnar the Frozen Colossus | A2 | Ice armor shatters in plates |
| 35 | Reliquary Heart | Ilvane, Seraph of Winter | A7 | Prism spears |
| 36 | Glasshold Tomb | Dravos the Magma Knight | A1 | Lava trails |
| 37 | Cinder Spire Vault | Karrak the Obsidian Drake | A5 | Aerial strafing, perches |
| 38 | Slag Pit | Slagmaw the Furnace Worm | A4 | Burrow and erupt |
| 39 | Black Mirror Crypt | Duskmother Ilsabet | A7 | Shadow swap with a double |
| 40 | Dominion Throne | Emperor Malachar Ironcrown | A11 | Crown phases change moveset |
| 41 | Umbral Gate | Gatekeeper Nox | A10 | Lantern light drain |
| 42 | Starved Crypt | Hunger-Saint Marrow | A8 | Devour heals him |
| 43 | Void Cistern | The Abyss Maw | A9 | Void pulls toward center |
| 44 | Shadow Archive | Archivist Selene Voss | A7 | Book spells with sequences |
| 45 | Sunless Heart | Umbriel, Eclipse Seraph | A5 | Eclipse darkens arena |
| 46 | Shard Cathedral | Commander Aurel the Shardknight | A1 | Mirror shards redirect attacks |
| 47 | Dawnbreak Bridge | Helion the Fractured Colossus | A2 | Glowing weak points |
| 48 | Prism Labyrinth | The Prismatic Chimera | A8 | Color-coded limbs |
| 49 | Seraph's Fall | Seraphine, the Hollow Mother | A12 | Memory echoes of the sisters |
| 50 | Heart of the Sun | Solenar the Shattered Sun-King | A11 | Final boss, 4 phases |

Archetype count check: A1×5, A2×5, A3×4, A4×3, A5×4, A6×3, A7×6, A8×6, A9×2, A10×3, A11×5, A12×4 = 50. A1, A2, A7, A8, A11 need two bases each (17 bases). `validate-content` must reproduce these numbers from `data/`.

---------------------------------------------------------------------

---

# Annex B — Restart change register and requirement coverage

## B.1 Explicit changes from the old operational contract

These are deliberate restart requirements, not silent omissions:

1. **Repository/branch:** new owner-connected repository and current platform-assigned branch; no historical repo identity, storage-architecture branch, or branch-creation command is inherited.
2. **Preservation:** every meaningful source/master/input/release must be on GitHub. Old exceptions allowing important bytes to remain only in Workspace, pending vault, or delivered HTML do not satisfy this contract.
3. **Storage modes:** LFS/Releases are neither assumed available nor forbidden because an earlier sandbox lacked them. Prove end-to-end support; otherwise choose a measured viable normal-Git route or declare the infrastructure conflict.
4. **Residency:** full remote archive, compact active checkout, heavy temporary processing in scratch. Do not force capped final binaries, all masters, all historical evidence, and `.git` into the same 120-million-byte active footprint.
5. **Output protection:** preserve the old repository's files. New project-generated interim outputs may be updated through verified last-green release handling; do not recreate the old contradiction of demanding final updates while permanently freezing the new output bytes.
6. **Production ordering:** actual Blender capability, heroine, and owner-approved visual benchmark before broad world generation; explicit go/no-go rather than indefinite fixture-only progress.
7. **Source screening:** the historical 6× raw-to-final size rule is a risk indicator, not a substitute for measuring a credible complete processing path. Final asset/edition budgets and quality floors remain binding.
8. **Authored details:** local Blender is not the only location where Blender can legally execute. A tested authorized remote Blender workflow can satisfy the method. A different authoring method still requires approval when replacing the literal requirement.
9. **Primitive policy:** extends to accepted visible environments as the owner requested. Technical invisible proxies and legitimate VFX remain allowed. A geometry-name blacklist cannot prove art quality.
10. **Checkpoint:** selected dependency-complete review, native hooks, preservation versus acceptance separation, verified remote bytes. No global dirty-tree deadlock or repeated 120-file review after a small edit.
11. **State:** one canonical PRD and execution state, no hand-edited mirrors. Record a build source revision without attempting to make a commit contain its own future hash.
12. **Tasks:** outcome-based work, no quota of administrative microtasks, no helper-only completion claims, no DONE-derived product percentage.
13. **Evidence:** source/artifact identity over timestamps alone; fresh builds/reproductions are permitted when historical tool/trace files are absent.
14. **Owner visibility:** actual GitHub images and milestone test builds are deliverables, not optional local viewer output. Owner aesthetic approval is a deliberate scaling gate.
15. **Acceptance:** all 19 original obligations remain mapped; workspace gate and recovery obligations use the new measured GitHub-first architecture. Stronger final master/source archival is required. Shot coverage is explicitly per-region as stated above.

No change above grants permission to cut the original game content, reduce character floors, exceed final HTML caps, fabricate rights, or ship simplistic stand-ins.

## B.2 Original specification coverage map

| Original specification area | Location in this standalone replacement |
|---|---|
| Mission, persistence, session operation | §§1, 4–6, 15–17 |
| Product definition / original §1 | §2 and Annex A |
| Anti-simplicity, Look Bible, Q-MIN/Q-TARGET / original §2 | §§3, 7, 12–14 |
| Size, source processing, memory / original §3 | §§6, 8, 10 |
| Exact delivery/offline/recovery / original §4 | §§2, 5, 13–15 |
| Environment/tool feasibility / original §5 | §4, §16, §17 |
| Asset sources, registry, tiers, rig, factories, texturing / original §6 | §§5, 7, 10–11 |
| Sisters / original §7 | §3, §7.5, Annex A original §7 |
| Animation / original §8 | §7, §9.2, Annex A original §8 |
| Enemies / original §9 | Annex A original §9, §§10–11 |
| Bosses / original §10 | §10, Annex A original §10, acceptance groups 10/11/16 |
| Environment / original §11 | §10 and Annex A original §11 |
| Controls/systems/gating/UX/audio/editions / original §12 | Annex A original §12, §§8–9 |
| Complete story/names/content tables / original §13 | Annex A original §13, unchanged named rows |
| Technical architecture/save/performance / original §14 | §§8–9, §13 |
| Milestones / original §15 | §11; every original product obligation retained, production order revised |
| All 19 original acceptance groups / original §16 | §14 |
| Failure handling / original §17 | §16 plus specific technical/storage/recovery sections |
| First-session start / original §18 and v2 Part III | §17; truthful boundary handling in §16 |

## B.3 Implementation traceability required in the NEW repository

Create a compact requirement index from this PRD as implementation begins. Each requirement has a stable ID, source section, owning component/content IDs, readiness, relevant test/review, and evidence identity. Generate count summaries from actual data.

Readiness must distinguish DESIGN, IMPLEMENTATION, INTEGRATION, ART QUALIFICATION, OWNER APPROVAL, and FINAL ACCEPTANCE. A task completion does not imply all dimensions pass.

All remaining original content is part of the final target even when not yet scheduled in detail. Additional engine helpers are means to those outcomes, not new definitions of completion.

## B.4 First owner-visible handoff format

At the first deliberate review or real execution boundary, give concise Persian information:
- Actual new repository, current branch, and verified remote source revision.
- Current feasibility status, including actual authoring and archive round-trip proof.
- Links to the real game images, motion/test artifact where available, and relevant GitHub commit/Release.
- What is visible and playable now; what remains missing.
- Exact decision needed, if any, with recommendation and consequences.

Do not claim that this PRD itself creates a repository, installs Blender, purchases storage, migrates the old project, or starts autonomous background work.

---

**END OF STANDALONE NEW-PROJECT PRD.**

**Entry instruction for the new agent:** Read this entire document, save it once as `docs/PRD.md` in the actual new repository, verify session/repository identity, and execute §17. Do not import old operational prompts. Do not claim a feasibility or art gate passed until its actual demonstration and required owner review occurred.
