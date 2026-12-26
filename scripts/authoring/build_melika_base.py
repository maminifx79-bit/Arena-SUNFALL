#!/usr/bin/env python3
"""A1 — create a real MPFB2 adult-female rigged base checkpoint in Blender 4.5.18.

The pinned MPFB2 source checkout is supplied in SUNFALL_MPFB_ROOT. This produces a base only;
clothes, weapons, semantic clips, approval and final quality qualification are later artifacts.
"""
import hashlib
import json
import os
import shutil
import sys
import time
from pathlib import Path

import bpy

ROOT = Path(__file__).resolve().parents[2]
MPFB_ROOT = Path(os.environ["SUNFALL_MPFB_ROOT"]).resolve()
OUT = Path(os.environ.get("SUNFALL_MELIKA_OUT", "/tmp/sunfall-melika-A1"))
OUT.mkdir(parents=True, exist_ok=True)
A1_STARTED = time.monotonic()
def stage_done(name):
    print(f"A1 timing: stage={name} elapsed_total_s={time.monotonic()-A1_STARTED:.3f}", flush=True)
sys.path.insert(0, str(MPFB_ROOT / "src"))
print("A1 stage: addon import", flush=True)

# Initialize MPFB's registered Blender properties/services before direct service use; importing a package
# without register() leaves its contextual metadata unset and fails inside LogService.
import mpfb  # noqa: E402
# The addon is source-loaded for this deterministic headless run, not installed into Blender's extension
# repository; MPFB's location service still asks Blender for an extension-owned user directory. Supply a
# private, isolated user-data path for package name `mpfb` instead of invoking the extension registry.
mpfb_user_path = Path(os.environ.get("RUNNER_TEMP", "/tmp")) / "mpfb-user-data"
mpfb_user_path.mkdir(parents=True, exist_ok=True)
bpy.utils.extension_path_user = lambda package, *args, **kwargs: str(mpfb_user_path / str(package))
# In headless bpy there is no UI add-on preference collection. Supply only MPFB's documented default
# preferences plus the isolated user-data path; all asset generation and rig APIs remain upstream.
_headless_preferences = {"mpfb_user_data": str(mpfb_user_path / "mpfb")}
mpfb.get_preference = lambda name: _headless_preferences.get(name)
print("A1 stage: MPFB registration", flush=True)
mpfb.register()
print("A1 stage: MPFB registered", flush=True)
from mpfb.services.humanservice import HumanService  # noqa: E402
from mpfb.services.targetservice import TargetService  # noqa: E402
print("A1 stage: MPFB services imported", flush=True)

# Reset the file. MPFB's detailed_helpers=False omits marker/helper weight groups;
# mask_helpers=True uses the documented body group to hide helper geometry in its actual mesh.
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
print("A1 stage: defaults", flush=True)
info = TargetService.get_default_macro_info_dict()
info["gender"] = 0.02  # pinned MPFB2 documents 0.0=female and 1.0=male; near-female endpoint for Melika
info["age"] = 0.62  # adult, not a child preset
# Keep neutral race defaults; this is a model control, not a real-world racial claim.
scale_requested = 0.1003229
print("A1 stage: create_human", flush=True)
start_base_path = OUT / "mpfb-generated-start.blend"
reuse_start = os.environ.get("SUNFALL_REUSE_GENERATED_START")
if reuse_start:
    reuse_start_path = Path(reuse_start).resolve()
    if not reuse_start_path.is_file():
        raise FileNotFoundError(f"Requested preserved generated start base is absent: {reuse_start_path}")
    reuse_recipe_path = reuse_start_path.with_name("generation-recipe.json")
    if not reuse_recipe_path.is_file():
        raise FileNotFoundError(f"Cannot verify reused start base without adjacent recipe: {reuse_recipe_path}")
    reuse_recipe = json.loads(reuse_recipe_path.read_text())
    actual_reuse_sha = hashlib.sha256(reuse_start_path.read_bytes()).hexdigest()
    if actual_reuse_sha != reuse_recipe.get("generated_start_base", {}).get("sha256"):
        raise RuntimeError("Preserved generated start base hash does not match its adjacent recorded recipe")
    if reuse_recipe.get("generation", {}).get("macro_detail_dict") != info:
        raise RuntimeError("Preserved generated start base macro inputs differ from current authorized recipe")
    bpy.ops.wm.open_mainfile(filepath=str(reuse_start_path))
    body = bpy.data.objects.get("Melika_Base")
    if not body or body.type != "MESH":
        raise RuntimeError("Preserved generated start base is missing Melika_Base mesh")
    shutil.copy2(reuse_start_path, start_base_path)
    print(f"A1 stage: reused exact preserved generated start base {actual_reuse_sha}", flush=True)
else:
    body = HumanService.create_human(
        mask_helpers=True,
        detailed_helpers=False,
        extra_vertex_groups=True,
        feet_on_ground=True,
        scale=scale_requested,
        macro_detail_dict=info,
    )
    print("A1 stage: human created", flush=True)
    body.name = "Melika_Base"
    body.data.name = "Melika_BaseMesh"
    # Preserve the exact generated starting base before any project scale, rig, correction,
    # decimation, materials, equipment, or other downstream authoring.
    bpy.ops.wm.save_as_mainfile(filepath=str(start_base_path), compress=True)
stage_done("human_generation_or_exact_start_reuse")
body.name = "Melika_Base"
body.data.name = "Melika_BaseMesh"
start_base_bytes = start_base_path.stat().st_size
start_base_sha256 = hashlib.sha256(start_base_path.read_bytes()).hexdigest()
base_obj_path = MPFB_ROOT / "src/mpfb/data/3dobjs/base.obj"
base_obj_sha256 = hashlib.sha256(base_obj_path.read_bytes()).hexdigest()
mpfb_archive_path = Path(os.environ["MPFB2_ARCHIVE_PATH"]).resolve()
mpfb_archive_sha256 = hashlib.sha256(mpfb_archive_path.read_bytes()).hexdigest()

# Register generated faces against the exact pinned bundled base topology before later edits.
# This records identity; it does not itself claim any final triangle contribution.
from collections import Counter, defaultdict, deque
source_faces = []
source_vertex_count = 0
for line in base_obj_path.read_text(errors="strict").splitlines():
    if line.startswith("v "):
        source_vertex_count += 1
    elif line.startswith("f "):
        face = []
        for item in line.split()[1:]:
            raw_index = int(item.split("/", 1)[0])
            face.append(raw_index - 1 if raw_index > 0 else source_vertex_count + raw_index)
        source_faces.append(tuple(sorted(face)))
generated_faces = [tuple(sorted(p.vertices)) for p in body.data.polygons]
source_topology_exact = Counter(source_faces) == Counter(generated_faces) and source_vertex_count == len(body.data.vertices)
source_face_ids = defaultdict(deque)
for source_index, face in enumerate(source_faces):
    source_face_ids[face].append(source_index)
face_id_values = [source_face_ids[face].popleft() if source_face_ids[face] else -1 for face in generated_faces]
face_id = body.data.attributes.new(name="MPFB_SourceFaceIndex", type="INT", domain="FACE")
face_id.data.foreach_set("value", face_id_values)
source_triangles_registered = sum(max(0, len(face) - 2) for face in source_faces)
generation_recipe = {
    "schema": "sunfall.melika.mpfb-generated-base-recipe.v1",
    "mpfb2_revision": os.environ.get("MPFB2_REVISION"),
    "mpfb2_archive": {"path": mpfb_archive_path.name,
                      "repository_path": "assets/sources/mpfb2-base/mpfb2-source-232321450cb8f1090efb30dd70465c6749dc94d6.zip",
                      "bytes": mpfb_archive_path.stat().st_size, "sha256": mpfb_archive_sha256,
                      "code_license": "GPL-3.0-or-later", "bundled_graphical_asset_license": "CC0-1.0"},
    "source_base_obj": {"path": str(base_obj_path.relative_to(MPFB_ROOT)),
                         "repository_path": "assets/sources/mpfb2-base/base.obj", "bytes": base_obj_path.stat().st_size,
                         "sha256": base_obj_sha256, "vertices": source_vertex_count,
                         "polygons": len(source_faces), "registered_fan_triangles": source_triangles_registered},
    "generation": {"operation": "HumanService.create_human", "mask_helpers": True, "detailed_helpers": False,
                    "extra_vertex_groups": True, "feet_on_ground": True, "scale": scale_requested,
                    "macro_detail_dict": info, "explicit_random_seed": None},
    "generated_start_base": {"path": start_base_path.name, "bytes": start_base_bytes, "sha256": start_base_sha256,
                              "vertices": len(body.data.vertices), "polygons": len(body.data.polygons),
                              "source_topology_exact_unoriented_face_sets": source_topology_exact},
    "face_identity_attribute": "MPFB_SourceFaceIndex on working derivative maps each generated polygon to its original OBJ face ordinal by unordered vertex-index set; unmatched faces are -1",
    "contribution_notice": "Identity/topology registration only; does not prove the final derivative meets PRD 7.4 source-triangle contribution floor.",
}
recipe_path = OUT / "generation-recipe.json"
recipe_path.write_text(json.dumps(generation_recipe, indent=2, sort_keys=True, default=str) + "\n")
print("A1 stage: preserved exact generated base and source identity", flush=True)
stage_done("generated_base_preservation")

# Apply the actual adult feminine macro state before rigging; capture the resulting height and bake
# a single uniform correction to exactly 1.70 m while keeping the feet on Z=0.
bpy.context.view_layer.update()
world_verts = [body.matrix_world @ v.co for v in body.data.vertices]
min_z = min(v.z for v in world_verts)
max_z = max(v.z for v in world_verts)
height = max_z - min_z
if height <= 0:
    raise RuntimeError(f"Invalid generated body height: {height}")
correction = 1.70 / height
ground_offset_z = -min_z * correction
body.scale = (correction, correction, correction)
body.location.z = ground_offset_z
bpy.context.view_layer.objects.active = body
body.select_set(True)
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
bpy.context.view_layer.update()
# Freeze a geometry snapshot of the actual MPFB helper-masked body surface before rigging,
# simplification, or project edits. This is the source surface used for later correspondence checks.
masked_source_eval = body.evaluated_get(bpy.context.evaluated_depsgraph_get())
masked_source_mesh = masked_source_eval.to_mesh()
masked_source_vertices = [v.co.copy() for v in masked_source_mesh.vertices]
masked_source_polygons = [tuple(p.vertices) for p in masked_source_mesh.polygons]
masked_source_fan_triangles = sum(max(0, len(p.vertices)-2) for p in masked_source_mesh.polygons)
masked_source_eval.to_mesh_clear()
print(f"A1 stage: helper-masked registered source surface vertices={len(masked_source_vertices)} triangles={masked_source_fan_triangles}", flush=True)

# Inspect available MPFB standard rig file list and use the game-engine deform skeleton (no Rigify controls).
print("A1 stage: add_builtin_rig", flush=True)
rig = HumanService.add_builtin_rig(body, "game_engine", import_weights=True)
print("A1 stage: rig created", flush=True)
stage_done("builtin_rig_generation")
if rig is None:
    raise RuntimeError("MPFB2 game_engine rig creation returned no armature")
rig.name = "Melika_Rig"
rig.data.name = "Melika_GameEngineSkeleton"

# MPFB's normalized source mesh and game-engine rest bones have different frames despite
# identity object transforms. Fit ONLY exact hand/digit group-to-bone correspondences before
# adding authored accessory chains (those chains must not contaminate the body-rig calibration).
from mathutils import Vector
hand_digit_names = ["hand_l", "hand_r"] + [
    f"{digit}_{joint:02d}_{side}" for digit in
    ("thumb", "index", "middle", "ring", "pinky") for joint in range(1, 4) for side in ("l", "r")]
mesh_group_map = {g.name: g for g in body.vertex_groups}
fit_pairs = {axis: [] for axis in range(3)}
for name in hand_digit_names:
    group = mesh_group_map.get(name)
    bone = rig.data.bones.get(name)
    if group is None or bone is None:
        continue
    coords = [body.matrix_world @ v.co for v in body.data.vertices
              if any(a.group == group.index and a.weight > 0.05 for a in v.groups)]
    if not coords:
        continue
    bhead = rig.matrix_world @ bone.head_local
    btail = rig.matrix_world @ bone.tail_local
    for axis in range(3):
        group_center = (min(p[axis] for p in coords) + max(p[axis] for p in coords)) * 0.5
        bone_center = (bhead[axis] + btail[axis]) * 0.5
        fit_pairs[axis].append((bone_center, group_center))
fit_transform = {}
for axis, label in enumerate("xyz"):
    pairs = fit_pairs[axis]
    if len(pairs) < 28:
        raise RuntimeError(f"MPFB rig-fit anchors insufficient on {label}: {len(pairs)} exact group/bone pairs")
    mx = sum(x for x, _ in pairs) / len(pairs)
    my = sum(y for _, y in pairs) / len(pairs)
    denom = sum((x - mx) ** 2 for x, _ in pairs)
    if denom <= 1e-12:
        raise RuntimeError(f"MPFB rig-fit anchors degenerate on {label}")
    scale_fit = sum((x - mx) * (y - my) for x, y in pairs) / denom
    translate_fit = my - scale_fit * mx
    residuals = [y - (scale_fit * x + translate_fit) for x, y in pairs]
    rms_fit = (sum(r*r for r in residuals) / len(residuals)) ** 0.5
    max_fit = max(abs(r) for r in residuals)
    if rms_fit > 0.015 or max_fit > 0.03 or not 0.75 <= scale_fit <= 1.15:
        raise RuntimeError(f"MPFB rig-fit correspondence failed on {label}: scale={scale_fit:.5f} "
                           f"offset={translate_fit:.5f} RMS={rms_fit:.4f} max={max_fit:.4f}m")
    fit_transform[label] = {"scale": scale_fit, "translation": translate_fit,
                            "rms_residual_m": rms_fit, "max_abs_residual_m": max_fit,
                            "pairs": len(pairs)}
print(f"A1 stage: exact-name rest-rig fit {json.dumps(fit_transform, sort_keys=True)}", flush=True)
stage_done("rig_fit_and_rest_bone_correction")

# Add real deform-chain bones to the generated skeleton. These are authoring joints for later actual hair/scarf
# geometry, not fake mesh details; A3 must bind the authored surfaces to them.
arm = rig.data
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode="EDIT")
edit = arm.edit_bones
rig_world_inv = rig.matrix_world.inverted()
# Held-out exact group/bone correspondences show the hand-derived affine is not valid for
# pelvis/legs/ball joints. Apply it only to its measured hand/digit domain; keep unrelated
# spine, shoulder, arm, and leg rest transforms unchanged until independently fitted/validated.
for bone in edit:
    if bone.name not in hand_digit_names:
        continue
    for endpoint_name in ("head", "tail"):
        point_local = getattr(bone, endpoint_name)
        point_world = rig.matrix_world @ point_local
        fitted_world = Vector(tuple(
            fit_transform[axis]["scale"] * point_world[i] + fit_transform[axis]["translation"]
            for i, axis in enumerate("xyz")))
        setattr(bone, endpoint_name, rig_world_inv @ fitted_world)
existing = {b.name for b in edit}
root = edit.get("root") or edit.get("pelvis") or next(iter(edit))
head_bone = edit.get("head") or max(edit, key=lambda b: b.head.z)

# Anchor helper uses the measured 1.70 m body coordinate frame (Z up, X lateral, Y depth).
def chain(prefix, start, direction, count, parent, length):
    par = parent
    p = start
    for i in range(count):
        name = f"{prefix}_{i+1:02d}"
        if name in existing:
            raise RuntimeError(f"Duplicate authored bone: {name}")
        b = edit.new(name)
        b.head = p
        p = (p[0] + direction[0] * length, p[1] + direction[1] * length, p[2] + direction[2] * length)
        b.tail = p
        b.parent = par
        b.use_connect = False
        existing.add(name)
        par = b

# Four separated short hair locks, two scarf/cape falls and two weapon-holder/socket bones.
for i, x in enumerate((-0.055, -0.018, 0.018, 0.055), 1):
    chain(f"HairStrand{i}", (x, 0.015, 1.59), (x * 0.15, 0.10, -1.0), 3, head_bone, 0.035)
for i, x in enumerate((-0.07, 0.07), 1):
    chain(f"ScarfCape{i}", (x, 0.015, 1.48), (x * 0.10, 0.20, -1.0), 3, head_bone, 0.055)
# Holder bones parented to the nearest named hand/wrist bones when available; fall back to root only
# if the pinned game-engine skeleton has no hand names, and record the exact parent chosen.
weapon_parents = []
for side, sign in (("L", -1), ("R", 1)):
    candidates = [b for b in edit if side.lower() in b.name.lower() and ("hand" in b.name.lower() or "wrist" in b.name.lower())]
    parent = candidates[0] if candidates else root
    weapon_parents.append({"side": side, "parent": parent.name})
    b = edit.new(f"WeaponHolder_{side}")
    b.head = (sign * 0.33, 0.0, 0.92)
    b.tail = (sign * 0.42, 0.0, 0.92)
    b.parent = parent
    b.use_connect = False
    existing.add(b.name)
bpy.ops.object.mode_set(mode="OBJECT")

# Decimate the body before garment/equipment authoring. Preserve face/hands by restricting simplification
# to the torso/limbs interior via a vertex group; the report separately records region vertex and edge counts.
# Region masks use normalized coordinates and are conservative; if the target or protected coverage fails,
# abort rather than silently erode a focal region.
# Use MPFB anatomical influence groups as the focal masks; the former broad coordinate masks
# mislabeled arm/torso vertices as hands and protected too little actual hand topology.
body_groups = {g.name: g.index for g in body.vertex_groups}
def semantic_vertices(names):
    group_ids = {body_groups[n] for n in names if n in body_groups}
    return {v.index for v in body.data.vertices
            if any(g.group in group_ids and g.weight > 0.05 for g in v.groups)}
face_ids = semantic_vertices(("head", "neck", "neck_01", "ears", "lips"))
# MPFB's pinned game-engine rig uses lowercase suffix conventions (hand_l, index_01_r, ...).
hand_groups = [name for name in body_groups
               if name in {"hand_l", "hand_r", "fingernails"}
               or name.startswith(("thumb_", "index_", "middle_", "ring_", "pinky_"))]
hand_ids = semantic_vertices(hand_groups)
print(f"A1 stage: anatomical hand mask vertices={len(hand_ids)}; fit used exact group/bone names only", flush=True)
if not face_ids or not hand_ids:
    raise RuntimeError(f"MPFB anatomical masks missing: face={len(face_ids)} hands={len(hand_ids)}; groups={sorted(body_groups)}")
protect = body.vertex_groups.new(name="A1_Protected_Face_Hands")
# Preserve a two-edge transition ring around focal anatomy too: collapse operations on its
# immediate neighbors otherwise pull hand/facial silhouette vertices even when their own
# group weight is protected.
protected_ids = set(face_ids | hand_ids)
adjacency = {v.index: set() for v in body.data.vertices}
for edge in body.data.edges:
    adjacency[edge.vertices[0]].add(edge.vertices[1])
    adjacency[edge.vertices[1]].add(edge.vertices[0])
frontier = set(protected_ids)
for _ in range(2):
    frontier = {n for idx in frontier for n in adjacency[idx]} - protected_ids
    protected_ids.update(frontier)
for idx in protected_ids:
    protect.add([idx], 1.0, "REPLACE")
print(f"A1 stage: protected focal vertices={len(face_ids | hand_ids)} plus transition={len(protected_ids)}", flush=True)
body.data.update()
# Modifier's vertex-group protection reduces collapse locally; body geometry is measured from evaluated result.
body_tris_source = sum(max(0, len(p.vertices) - 2) for p in body.data.polygons)
print(f"A1 stage: decimate source_tris={body_tris_source}", flush=True)
dec = body.modifiers.new("A1_BodyBudget_Decimate", "DECIMATE")
dec.decimate_type = "COLLAPSE"
# The old 0.1947 ratio visibly collapsed large regions. Existing-master render trials show
# 0.60 without mask inversion retains the source silhouette while remaining inside the FULL cap.
dec.ratio = 0.60
dec.vertex_group = protect.name
# Non-inverted weights preserve the face/hand mask; this path is kept only as a retopology
# reduction step and must still pass explicit surface-shape diagnostics and later visual review.
dec.invert_vertex_group = False
print("A1 stage: decimate evaluate", flush=True)
bpy.context.view_layer.update()
eval_obj = body.evaluated_get(bpy.context.evaluated_depsgraph_get())
eval_mesh = eval_obj.to_mesh()
print(f"A1 stage: decimate evaluated vertices={len(eval_mesh.vertices)} polygons={len(eval_mesh.polygons)}", flush=True)
triangles = sum(max(0, len(p.vertices) - 2) for p in eval_mesh.polygons)
source_attr_eval = eval_mesh.attributes.get("MPFB_SourceFaceIndex")
source_attr_values = [int(item.value) for item in source_attr_eval.data] if source_attr_eval and source_attr_eval.domain == "FACE" else []
source_tagged_output_tris = sum(max(0, len(poly.vertices)-2) for poly, source_id in zip(eval_mesh.polygons, source_attr_values)
                                if 0 <= source_id < len(source_faces))
source_tagged_unique_faces = len({v for v in source_attr_values if 0 <= v < len(source_faces)})
# Independently compare actual output triangle centroids to the registered source surface in
# both directions. This tests geometric correspondence after reduction; it does not rely on
# Blender's propagated face-ID attribute, which is explicitly diagnostic-only.
from mathutils.bvhtree import BVHTree
source_bvh = BVHTree.FromPolygons(masked_source_vertices, masked_source_polygons, all_triangles=False)
output_vertices = [v.co.copy() for v in eval_mesh.vertices]
output_polygons = [tuple(p.vertices) for p in eval_mesh.polygons]
output_bvh = BVHTree.FromPolygons(output_vertices, output_polygons, all_triangles=False)
def triangle_centroids(mesh_vertices, mesh_polygons):
    out = []
    for poly in mesh_polygons:
        ids = list(poly)
        for i in range(1, len(ids)-1):
            out.append((mesh_vertices[ids[0]] + mesh_vertices[ids[i]] + mesh_vertices[ids[i+1]]) / 3.0)
    return out
source_samples = triangle_centroids(masked_source_vertices, masked_source_polygons)
output_samples = triangle_centroids(output_vertices, output_polygons)
def nearest_distances(tree, samples):
    vals=[]
    for pt in samples:
        hit=tree.find_nearest(pt)
        vals.append(float(hit[3]) if hit else float('inf'))
    return vals
def distance_summary(vals):
    ordered=sorted(vals)
    return {"samples":len(vals), "median_m":ordered[len(ordered)//2], "p95_m":ordered[min(len(ordered)-1, int(len(ordered)*0.95))],
            "max_m":ordered[-1], "fraction_within_0_035m":sum(v<=0.035 for v in vals)/max(1,len(vals))}
source_to_output_distance = nearest_distances(output_bvh, source_samples)
output_to_source_distance = nearest_distances(source_bvh, output_samples)
source_surface_correspondence = {"source_triangle_centroids_to_output_surface":distance_summary(source_to_output_distance),
    "output_triangle_centroids_to_source_surface":distance_summary(output_to_source_distance),
    "interpretation":"bidirectional geometric proximity diagnostic for decimator-derived output; not by itself a PRD acceptance pass or literal surviving face identity"}
source_lineage_diagnostic = {"output_triangles": triangles,
    "output_face_attribute_present": bool(source_attr_eval),
    "faces_tagged_with_registered_source_ids": sum(1 for v in source_attr_values if 0 <= v < len(source_faces)),
    "unique_registered_source_face_ids_on_output": source_tagged_unique_faces,
    "output_triangles_on_tagged_polygons_candidate_only": source_tagged_output_tris, "generated_face_ids_preserved_on_output": False,
    "registered_source_fan_triangles_before_reduction": source_triangles_registered,
    "source_triangles_after_registered_helper_mask_before_reduction": masked_source_fan_triangles,
    "decimation_operation": {"type": dec.decimate_type, "ratio": dec.ratio, "vertex_group": dec.vertex_group,
                              "invert_vertex_group": dec.invert_vertex_group},
    "bidirectional_surface_correspondence": source_surface_correspondence,
    "candidate_fraction_of_final_triangles": source_tagged_output_tris / max(1, triangles),
    "prd_7_4_pass": None,
    "limitation": "propagated face-ID attribute is a diagnostic, not sufficient to establish geometric source-triangle contribution after decimation"}
print(f"A1 stage: decimate measured tris={triangles}", flush=True)
print(f"A1 stage: source-face-ID propagation diagnostic={json.dumps(source_lineage_diagnostic, sort_keys=True)}", flush=True)
stage_done("decimate_evaluation")
if not 6000 <= triangles <= 25000:
    eval_obj.to_mesh_clear()
    raise RuntimeError(f"A1 decimated body outside FULL body allocation 6,000..25,000 tris: {triangles}")
# Measure source focal points against the evaluated triangle surface. Collapse removes original
# vertices, so nearest surviving-vertex distance incorrectly reports shape-preserving collapse as loss.
print("A1 stage: measure focal surface retention", flush=True)
retention_started = time.monotonic()
from mathutils.bvhtree import BVHTree
depsgraph = bpy.context.evaluated_depsgraph_get()
bvh = BVHTree.FromObject(eval_obj, depsgraph)
def retained(ids, tolerance=0.035):
    if not ids:
        return 0.0
    hit = 0
    for idx in ids:
        point = body.matrix_world @ body.data.vertices[idx].co
        nearest = bvh.find_nearest(point)
        if nearest and nearest[3] <= tolerance:
            hit += 1
    return hit / len(ids)
face_retention = retained(face_ids)
print(f"A1 stage: face surface retention={face_retention:.4f}", flush=True)
hands_retention = retained(hand_ids)
print(f"A1 stage: hand surface retention={hands_retention:.4f}", flush=True)
print(f"A1 timing: stage=focal_surface_retention elapsed_s={time.monotonic()-retention_started:.3f}", flush=True)
stage_done("focal_surface_retention")
eval_obj.to_mesh_clear()
# These legacy percentages are a one-way source-vertex proximity diagnostic with a 35mm
# tolerance. The PRD requires finished visible anatomy and qualified animations, but specifies
# no numeric source-surface-retention floor or 35mm metric. Preserve the measurements without
# mislabeling them as acceptance gates; A1 remains only a rigged-base checkpoint.

# Validate all original mesh vertices carry rig weights and record blended/unweighted ratios.
armature_mod = next((m for m in body.modifiers if m.type == "ARMATURE"), None)
if not armature_mod:
    raise RuntimeError("MPFB2 rig did not attach an armature modifier")
weighted = blended = 0
for v in body.data.vertices:
    influences = [g for g in v.groups if g.weight > 1e-6 and g.group < len(body.vertex_groups)
                  and body.vertex_groups[g.group].name in {b.name for b in rig.data.bones}]
    if influences:
        weighted += 1
    if len(influences) >= 2:
        blended += 1
unweighted_ratio = 1.0 - weighted / max(1, len(body.data.vertices))
blended_ratio = blended / max(1, len(body.data.vertices))

# Create a quiet neutral material so the base reads in A2; no textures or final art claim here.
mat = bpy.data.materials.new("A1_Neutral_SkinScreen")
mat.diffuse_color = (0.48, 0.24, 0.17, 1.0)
mat.use_nodes = True
bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
bsdf.inputs["Base Color"].default_value = (0.48, 0.24, 0.17, 1.0)
if not body.data.materials:
    body.data.materials.append(mat)

bones = [{"name": b.name, "parent": b.parent.name if b.parent else None, "deform": b.use_deform}
         for b in rig.data.bones]
height_final = max((body.matrix_world @ v.co).z for v in body.data.vertices) - min((body.matrix_world @ v.co).z for v in body.data.vertices)
body_tris_raw = sum(max(0, len(p.vertices)-2) for p in body.data.polygons)

# Save editable master with live decimator and skin; export set is body + deform skeleton only.
print(f"A1 stage: save tris={triangles} bones={len(bones)} weighted={weighted}/{len(body.data.vertices)}", flush=True)
blend_path = OUT / "melika-base-rigged.blend"
bpy.ops.wm.save_as_mainfile(filepath=str(blend_path), compress=True)
report = {
    "schema": "sunfall.melika.A1.v1",
    "status": "PASS" if len(bones) >= 40 and unweighted_ratio <= 0.01 and blended_ratio >= 0.10 and 1.55 <= height_final <= 1.95 else "FAIL",
    "route": "MPFB2 CC0 bundled base; owner amendment PRD-7.3-MPB-01 permits starting source only",
    "source_revision": "232321450cb8f1090efb30dd70465c6749dc94d6",
    "mpfb2_source_sha256": "8e761e6624b8f54536409135d1636da63b32486a90d4897f84e121d144f6fb4c",
    "mpfb2_addon_revision": os.environ.get("MPFB2_REVISION"),
    "blender": bpy.app.version_string,
    "creation_flags": {"detailed_helpers": False, "mask_helpers": True, "extra_vertex_groups": True, "scale_requested": scale_requested, "macro_detail_dict": info},
    "generation_recipe": {"path": recipe_path.name, "bytes": recipe_path.stat().st_size,
                          "sha256": hashlib.sha256(recipe_path.read_bytes()).hexdigest()},
    "generated_start_base": generation_recipe["generated_start_base"],
    "registered_source_identity": {"base_obj_sha256": base_obj_sha256,
                                    "source_triangles_before_edits": source_triangles_registered,
                                    "source_topology_exact": source_topology_exact,
                                    "stable_face_attribute": "MPFB_SourceFaceIndex",
                                    "final_source_contribution_verified": False,
                                    "output_lineage_attribute_diagnostic": source_lineage_diagnostic},
    "dimensions_m": {"height": height_final},
    "baked_scale_correction": correction,
    "rig_fit_from_exact_anatomical_groups": fit_transform,
    "rig_fit_applied_to_bones": "exact hand/digit bone names only; held-out non-hand landmarks reject global affine",
    "feet_ground_z_m": min((body.matrix_world @ v.co).z for v in body.data.vertices),
    "body_triangles_source": body_tris_raw,
    "body_triangles_evaluated": triangles,
    "body_decimation_ratio_requested": dec.ratio,
    "face_protected_vertices": len(face_ids),
    "hands_protected_vertices": len(hand_ids),
    "face_retention_within_0_035m": face_retention,
    "hands_retention_within_0_035m": hands_retention,
    "focal_surface_metric": {"kind": "one-way source-vertex to evaluated-surface proximity fraction",
                             "tolerance_m": 0.035,
                             "prd_acceptance_threshold": None,
                             "limitations": "does not establish visual quality, topology retention, or deformation"},
    "joints": len(bones),
    "bone_inventory": bones,
    "weapon_holder_parents": weapon_parents,
    "hair_chain_bones": [b["name"] for b in bones if b["name"].startswith("HairStrand")],
    "scarf_chain_bones": [b["name"] for b in bones if b["name"].startswith("ScarfCape")],
    "weighted_vertex_ratio": weighted / max(1, len(body.data.vertices)),
    "blended_ratio": blended_ratio,
    "unweighted_ratio": unweighted_ratio,
    "editable_master": {"path": blend_path.name, "bytes": blend_path.stat().st_size,
                         "sha256": hashlib.sha256(blend_path.read_bytes()).hexdigest()},
    "limitations": ["no hair or scarf mesh yet; chain bones are authoring structure only", "no clothes or weapons", "not a qualified heroine", "no owner visual approval"],
}
(OUT / "rig-report.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
if report["status"] != "PASS":
    raise SystemExit("A1 hard checks did not pass")
