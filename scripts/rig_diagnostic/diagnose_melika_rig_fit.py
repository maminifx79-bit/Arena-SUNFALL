#!/usr/bin/env python3
"""Bounded MPFB mesh/rest-rig correspondence and skinning diagnostic (no decimation/rendering)."""
import json
import os
import sys
import time
from pathlib import Path

import bpy
from mathutils import Vector

OUT = Path(os.environ.get("SUNFALL_DIAGNOSTIC_OUT", "/tmp/sunfall-rig-diagnostic"))
OUT.mkdir(parents=True, exist_ok=True)
LOG = OUT / "measurements.jsonl"

def emit(stage, **data):
    row = {"stage": stage, "elapsed_s": round(time.monotonic() - started, 3), **data}
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, sort_keys=True) + "\n")
        f.flush()
        os.fsync(f.fileno())
    print(json.dumps(row, sort_keys=True), flush=True)

started = time.monotonic()
mpfb_root = Path(os.environ["SUNFALL_MPFB_ROOT"]).resolve()
sys.path.insert(0, str(mpfb_root / "src"))
import mpfb
mpfb_user = Path(os.environ.get("RUNNER_TEMP", "/tmp")) / "mpfb-user-data"
mpfb_user.mkdir(parents=True, exist_ok=True)
bpy.utils.extension_path_user = lambda package, *args, **kwargs: str(mpfb_user / str(package))
mpfb.get_preference = lambda name: {"mpfb_user_data": str(mpfb_user / "mpfb")}.get(name)
mpfb.register()
from mpfb.services.humanservice import HumanService
from mpfb.services.targetservice import TargetService
emit("mpfb_registered", blender=bpy.app.version_string,
     source_revision=os.environ.get("MPFB2_REVISION"))

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
info = TargetService.get_default_macro_info_dict()
info["gender"] = 0.98
info["age"] = 0.62
body = HumanService.create_human(mask_helpers=False, detailed_helpers=False,
    extra_vertex_groups=True, feet_on_ground=True, scale=0.1003229,
    macro_detail_dict=info)
body.name = "Melika_DiagnosticBody"
# Mirror A1's measured bake: uniform body height to exactly 1.70 m and feet to Z=0,
# applied before MPFB creates/weights the game-engine rig.
bpy.context.view_layer.update()
initial_world = [body.matrix_world @ v.co for v in body.data.vertices]
initial_min_z = min(v.z for v in initial_world)
initial_height = max(v.z for v in initial_world) - initial_min_z
normalization = 1.70 / initial_height
body.scale = (normalization, normalization, normalization)
body.location.z = -initial_min_z * normalization
bpy.context.view_layer.objects.active = body
body.select_set(True)
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
bpy.context.view_layer.update()
verts_world = [body.matrix_world @ v.co for v in body.data.vertices]
lo = [min(v[i] for v in verts_world) for i in range(3)]
hi = [max(v[i] for v in verts_world) for i in range(3)]
emit("body_generated", vertices=len(body.data.vertices), polygons=len(body.data.polygons),
     scene_unit_system=bpy.context.scene.unit_settings.system,
     scene_scale_length=bpy.context.scene.unit_settings.scale_length,
     object_location=list(body.location), object_rotation=list(body.rotation_euler),
     object_scale=list(body.scale), matrix_world=[list(r) for r in body.matrix_world],
     normalization_factor=normalization, initial_height_m=initial_height,
     world_bounds_min=lo, world_bounds_max=hi, world_height=hi[2]-lo[2])

rig = HumanService.add_builtin_rig(body, "game_engine", import_weights=True)
if rig is None:
    raise RuntimeError("MPFB add_builtin_rig returned None")
bpy.context.view_layer.update()
mods = [{"name": m.name, "type": m.type,
         "object": m.object.name if getattr(m, "object", None) else None,
         "use_deform_preserve_volume": getattr(m, "use_deform_preserve_volume", None),
         "use_vertex_groups": getattr(m, "use_vertex_groups", None),
         "use_bone_envelopes": getattr(m, "use_bone_envelopes", None)}
        for m in body.modifiers if m.type == "ARMATURE"]
if not any(m["object"] == rig.name for m in mods):
    raise RuntimeError(f"Armature modifier target mismatch: rig={rig.name}, modifiers={mods}")
rig_points = [rig.matrix_world @ p for b in rig.data.bones for p in (b.head_local, b.tail_local)]
rig_lo = [min(v[i] for v in rig_points) for i in range(3)]
rig_hi = [max(v[i] for v in rig_points) for i in range(3)]
emit("rig_created", rig_name=rig.name, rig_location=list(rig.location),
     rig_rotation=list(rig.rotation_euler), rig_scale=list(rig.scale),
     rig_matrix_world=[list(r) for r in rig.matrix_world], rest_bounds_min=rig_lo,
     rest_bounds_max=rig_hi, pose_position=rig.data.pose_position, armature_modifiers=mods,
     bones=len(rig.data.bones))

# Correspondence is exact upstream group/bone name equality, not substring/token proximity.
group_by_name = {g.name: g for g in body.vertex_groups}
hand_group_names = ["hand_l", "hand_r"]
for digit in ("thumb", "index", "middle", "ring", "pinky"):
    for n in range(1, 4):
        hand_group_names.extend((f"{digit}_0{n}_l", f"{digit}_0{n}_r"))
# Fingernails are a surface region, not a skeleton correspondence; record separately.
records = []
for name in hand_group_names:
    group = group_by_name.get(name)
    bone = rig.data.bones.get(name)
    if group is None:
        records.append({"name": name, "group_present": False, "bone_present": bool(bone)})
        continue
    ids = []
    total_weight = 0.0
    for v in body.data.vertices:
        for assignment in v.groups:
            if assignment.group == group.index and assignment.weight > 0.05:
                ids.append(v.index)
                total_weight += assignment.weight
                break
    coords = [body.matrix_world @ body.data.vertices[i].co for i in ids]
    group_lo = [min(p[i] for p in coords) for i in range(3)] if coords else None
    group_hi = [max(p[i] for p in coords) for i in range(3)] if coords else None
    bone_head = rig.matrix_world @ bone.head_local if bone else None
    bone_tail = rig.matrix_world @ bone.tail_local if bone else None
    if coords and bone_head and bone_tail:
        # Per-group metrics: nearest source surface vertex to either same-name bone endpoint,
        # endpoint-to-AABB distance, and group centroid-to-bone-segment distance.
        min_endpoint_distance = min(min((p-bone_head).length, (p-bone_tail).length) for p in coords)
        centroid = sum(coords, Vector()) / len(coords)
        segment = bone_tail - bone_head
        t = max(0.0, min(1.0, (centroid-bone_head).dot(segment) / max(segment.length_squared, 1e-12)))
        centroid_segment_distance = (centroid - (bone_head + t*segment)).length
        endpoint_box = []
        for endpoint in (bone_head, bone_tail):
            endpoint_box.append(sum((max(group_lo[i]-endpoint[i], 0.0, endpoint[i]-group_hi[i]))**2
                                    for i in range(3))**0.5)
    else:
        min_endpoint_distance = centroid_segment_distance = None
        endpoint_box = None
    records.append({"name": name, "group_present": True, "bone_present": bool(bone),
        "vertex_count_weight_gt_0_05": len(ids), "weight_sum": total_weight,
        "group_world_bounds_min": group_lo, "group_world_bounds_max": group_hi,
        "same_name_bone_head_world": list(bone_head) if bone_head else None,
        "same_name_bone_tail_world": list(bone_tail) if bone_tail else None,
        "nearest_vertex_to_either_endpoint_m": min_endpoint_distance,
        "endpoint_to_group_aabb_m": endpoint_box,
        "group_centroid_to_same_name_bone_segment_m": centroid_segment_distance})
emit("anatomical_correspondence", correspondence="exact group name == rest bone name",
     groups=records, fingernails_group_present="fingernails" in group_by_name,
     fingernails_vertex_count=sum(1 for v in body.data.vertices for a in v.groups
         if a.group == group_by_name["fingernails"].index and a.weight > 0.05)
         if "fingernails" in group_by_name else 0)

# Fit each axis from corresponding group AABB centers to same-name rest-bone segment midpoints.
# Exact-name mapping is corroborated by anatomy-specific MPFB groups (finger segments and hand);
# report residuals rather than treating the fit as acceptance by itself.
fit = {}
for axis, label in enumerate("xyz"):
    pairs = []
    for g in records:
        if not g.get("group_present") or not g.get("bone_present") or not g.get("vertex_count_weight_gt_0_05", 0):
            continue
        gb0, gb1 = g["group_world_bounds_min"], g["group_world_bounds_max"]
        bh, bt = g["same_name_bone_head_world"], g["same_name_bone_tail_world"]
        bone_mid = (bh[axis] + bt[axis]) * 0.5
        group_mid = (gb0[axis] + gb1[axis]) * 0.5
        pairs.append((bone_mid, group_mid))
    mx = sum(x for x, _ in pairs) / len(pairs)
    my = sum(y for _, y in pairs) / len(pairs)
    slope = sum((x-mx)*(y-my) for x,y in pairs) / sum((x-mx)**2 for x,y in pairs)
    intercept = my - slope*mx
    residuals = [y - (slope*x + intercept) for x,y in pairs]
    fit[label] = {"scale": slope, "translation": intercept, "pairs": len(pairs),
                  "rms_residual_m": (sum(d*d for d in residuals)/len(residuals))**0.5,
                  "max_abs_residual_m": max(abs(d) for d in residuals)}
emit("rest_frame_fit", source="same-name hand/digit group AABB center to rest-bone segment midpoint",
     per_axis=fit)
# Independent external validation before applying a hand-derived transform globally: test every
# other exact-name group/bone correspondence, grouped by broad anatomy. These are not fit anchors.
independent=[]
for name,group in group_by_name.items():
    if name in hand_group_names or name not in rig.data.bones:
        continue
    ids=[v.index for v in body.data.vertices if any(a.group==group.index and a.weight>0.05 for a in v.groups)]
    if not ids: continue
    coords=[body.matrix_world @ body.data.vertices[i].co for i in ids]
    lo=[min(p[i] for p in coords) for i in range(3)]; hi=[max(p[i] for p in coords) for i in range(3)]
    bone=rig.data.bones[name]; head=rig.matrix_world @ bone.head_local; tail=rig.matrix_world @ bone.tail_local
    gmid=[(lo[i]+hi[i])*0.5 for i in range(3)]
    bmid=[(head[i]+tail[i])*0.5 for i in range(3)]
    predicted=[fit[a]["scale"]*bmid[i]+fit[a]["translation"] for i,a in enumerate("xyz")]
    independent.append({"name":name,"vertices":len(ids),"group_midpoint_m":gmid,"bone_midpoint_m":bmid,
        "hand_fit_predicted_group_midpoint_m":predicted,
        "raw_midpoint_error_m":[(gmid[i]-bmid[i]) for i in range(3)],
        "hand_fit_prediction_error_m":[(gmid[i]-predicted[i]) for i in range(3)],
        "anatomy":("torso_head" if any(t in name.lower() for t in ("pelvis","spine","chest","neck","head")) else
                   "lower_limb" if any(t in name.lower() for t in ("thigh","shin","calf","foot","toe")) else
                   "upper_limb" if any(t in name.lower() for t in ("arm","shoulder","clavicle","elbow")) else "other")})
emit("independent_nonhand_rest_frame_validation", anchors="none; held out from hand/digit fit",
     exact_name_group_bones=len(independent), groups=independent,
     global_affine_supported_by_independent_groups=bool(independent) and
       max((sum(x*x for x in row["hand_fit_prediction_error_m"])**0.5 for row in independent),default=0)<0.03)
# Test a second materially different hypothesis: fit a scale/translation from all named
# group/bone landmarks, then separately within torso, upper-limb, lower-limb, and hand/digit.
all_landmarks=[]
for row in records:
    if not row.get("group_present") or not row.get("bone_present") or not row.get("vertex_count_weight_gt_0_05",0): continue
    lo,hi=row["group_world_bounds_min"],row["group_world_bounds_max"]
    bh,bt=row["same_name_bone_head_world"],row["same_name_bone_tail_world"]
    all_landmarks.append({"name":row["name"],"anatomy":"hand_digit",
        "group_mid":[(lo[i]+hi[i])*0.5 for i in range(3)],
        "bone_mid":[(bh[i]+bt[i])*0.5 for i in range(3)]})
for row in independent:
    all_landmarks.append({"name":row["name"],"anatomy":row["anatomy"],
        "group_mid":row["group_midpoint_m"],"bone_mid":row["bone_midpoint_m"]})
def fit_landmarks(rows):
    answer={}
    for axis,label in enumerate("xyz"):
        pairs=[(r["bone_mid"][axis],r["group_mid"][axis]) for r in rows]
        if len(pairs)<2: answer[label]={"pairs":len(pairs),"fit":None}; continue
        mx=sum(x for x,_ in pairs)/len(pairs); my=sum(y for _,y in pairs)/len(pairs)
        denom=sum((x-mx)**2 for x,_ in pairs)
        if denom<=1e-12: answer[label]={"pairs":len(pairs),"fit":None}; continue
        scale=sum((x-mx)*(y-my) for x,y in pairs)/denom; offset=my-scale*mx
        residual=[y-(scale*x+offset) for x,y in pairs]
        answer[label]={"pairs":len(pairs),"scale":scale,"translation":offset,
            "rms_m":(sum(v*v for v in residual)/len(residual))**0.5,"max_abs_m":max(abs(v) for v in residual)}
    return answer
region_fits={}
for anatomy in sorted({r["anatomy"] for r in all_landmarks}):
    rows=[r for r in all_landmarks if r["anatomy"]==anatomy]
    region_fits[anatomy]={"landmark_count":len(rows),"per_axis":fit_landmarks(rows)}
emit("whole_rig_landmark_fit_comparison",landmark_count=len(all_landmarks),
     global_per_axis_fit=fit_landmarks(all_landmarks),per_anatomy=region_fits,
     groups=[{"name":r["name"],"anatomy":r["anatomy"],"group_mid":r["group_mid"],"bone_mid":r["bone_mid"]} for r in all_landmarks])

# Exercise the uncorrected frame first, then apply the measured affine to all original MPFB rest
# bones (before any authored accessory chains) and repeat exactly the same skin-response probe.
pose_test_names=sorted(set(hand_group_names+[r["name"] for r in independent]))
def run_pose_tests(label):
    depsgraph = bpy.context.evaluated_depsgraph_get()
    evaluated = body.evaluated_get(depsgraph)
    base_mesh = evaluated.to_mesh()
    base_positions = [body.matrix_world @ v.co for v in base_mesh.vertices]
    evaluated.to_mesh_clear()
    results = []
    rig.data.pose_position = "POSE"
    for name in pose_test_names:
        group = group_by_name.get(name)
        pb = rig.pose.bones.get(name)
        if group is None or pb is None:
            continue
        ids = [v.index for v in body.data.vertices
               if any(a.group == group.index and a.weight > 0.05 for a in v.groups)]
        if not ids:
            continue
        pb.rotation_mode = "XYZ"
        pb.rotation_euler[0] = 0.3490658504
        bpy.context.view_layer.update()
        evaluated = body.evaluated_get(bpy.context.evaluated_depsgraph_get())
        mesh = evaluated.to_mesh()
        moved = [((body.matrix_world @ mesh.vertices[i].co) - base_positions[i]).length for i in ids]
        evaluated.to_mesh_clear()
        results.append({"name": name, "source_vertices": len(ids),
            "vertices_displaced_gt_1e-5m": sum(d > 1e-5 for d in moved),
            "max_displacement_m": max(moved) if moved else 0.0,
            "mean_displacement_m": sum(moved)/len(moved) if moved else 0.0,
            "rotation_local_x_rad": 0.3490658504})
        pb.rotation_euler[0] = 0.0
        bpy.context.view_layer.update()
    rig.data.pose_position = "REST"
    return results

raw_tests = run_pose_tests("raw")
emit("deformation_check_raw", method="same-name vertex group under same-name bone +20deg local X",
     tests=raw_tests)
original_rest={b.name:(b.head_local.copy(),b.tail_local.copy()) for b in rig.data.bones}
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode="EDIT")
for eb in rig.data.edit_bones:
    eb.head = tuple(fit[a]["scale"]*eb.head[i] + fit[a]["translation"] for i,a in enumerate("xyz"))
    eb.tail = tuple(fit[a]["scale"]*eb.tail[i] + fit[a]["translation"] for i,a in enumerate("xyz"))
bpy.ops.object.mode_set(mode="OBJECT")
bpy.context.view_layer.update()
corrected_tests = run_pose_tests("fitted-rest")
emit("deformation_check_fitted_rest", correction="per-axis affine fit applied to MPFB rest bones only",
     per_axis=fit, tests=corrected_tests)
# Discriminate global against local correction. Restore the unmodified skeleton and apply the
# hand/digit-derived affine only to exact same-name hand/digit bones; inspect affected response.
rig.data.pose_position="REST"
bpy.context.view_layer.objects.active=rig
bpy.ops.object.mode_set(mode="EDIT")
for eb in rig.data.edit_bones:
    eb.head,eb.tail=original_rest[eb.name]
for name in hand_group_names:
    eb=rig.data.edit_bones.get(name)
    if eb:
        eb.head=tuple(fit[a]["scale"]*eb.head[i]+fit[a]["translation"] for i,a in enumerate("xyz"))
        eb.tail=tuple(fit[a]["scale"]*eb.tail[i]+fit[a]["translation"] for i,a in enumerate("xyz"))
bpy.ops.object.mode_set(mode="OBJECT")
bpy.context.view_layer.update()
hand_only_tests=run_pose_tests("hand-digit-only-fit")
emit("deformation_check_hand_digit_only_fit", correction="same per-axis affine applied only to exact hand/digit bones",
     corrected_bone_names=[n for n in hand_group_names if n in rig.data.bones],
     tests=hand_only_tests)
# Test piecewise region transforms inferred from independent same-name group/bone pairs. Each
# anatomy receives its own measured scale/translation; this is a candidate fit, not acceptance.
whole_fit=fit_landmarks(all_landmarks)
def classify_bone(name):
    n=name.lower()
    if n in hand_group_names: return "hand_digit"
    if any(t in n for t in ("pelvis","spine","chest","neck","head")): return "torso_head"
    if any(t in n for t in ("thigh","calf","foot","toe","ball")): return "lower_limb"
    if any(t in n for t in ("arm","shoulder","clavicle","elbow")): return "upper_limb"
    return "other"
rig.data.pose_position="REST"
bpy.context.view_layer.objects.active=rig
bpy.ops.object.mode_set(mode="EDIT")
for eb in rig.data.edit_bones:
    eb.head,eb.tail=original_rest[eb.name]
for eb in rig.data.edit_bones:
    category=classify_bone(eb.name)
    region=region_fits.get(category,{}).get("per_axis",{})
    for endpoint_name in ("head","tail"):
        local=getattr(eb,endpoint_name)
        world=rig.matrix_world @ local
        transformed=[]
        for i,axis in enumerate("xyz"):
            result=region.get(axis,{}).get("fit") if region.get(axis,{}).get("fit") else region.get(axis,{})
            if result and "scale" in result:
                transformed.append(result["scale"]*world[i]+result["translation"])
            else:
                fallback=whole_fit[axis]
                transformed.append(fallback["scale"]*world[i]+fallback["translation"] if "scale" in fallback else world[i])
        setattr(eb,endpoint_name,rig.matrix_world.inverted() @ Vector(transformed))
bpy.ops.object.mode_set(mode="OBJECT")
bpy.context.view_layer.update()
region_tests=run_pose_tests("piecewise-anatomical-fit")
parent_gaps=[]
for bone in rig.data.bones:
    if bone.parent:
        gap=(bone.head_local-bone.parent.tail_local).length
        parent_gaps.append({"bone":bone.name,"parent":bone.parent.name,"gap_m":gap,"connected":bone.use_connect})
emit("deformation_check_piecewise_anatomical_fit", correction="per-anatomy affine fit from exact-name vertex group/bone midpoint pairs",
     per_anatomy_fits=region_fits,parent_joint_gap_count=len(parent_gaps),
     parent_joint_gap_max_m=max((g["gap_m"] for g in parent_gaps),default=0),parent_joint_gaps=parent_gaps,
     tests=region_tests)
# Test a different rig-authoring family: reconstruct rest bone segments directly from their
# exact-name weighted surface-region centroids and adjacent hierarchy landmarks, preserving the
# source skin weights. This is a feasibility probe only; no master is mutated or accepted.
group_centers={}
for name,group in group_by_name.items():
    pts=[]
    for v in body.data.vertices:
        for a in v.groups:
            if a.group==group.index and a.weight>0.05:
                pts.append((body.matrix_world @ v.co,a.weight)); break
    if pts:
        total=sum(w for _,w in pts)
        group_centers[name]=sum((p*w for p,w in pts),Vector())/total
bpy.context.view_layer.objects.active=rig
bpy.ops.object.mode_set(mode="EDIT")
for eb in rig.data.edit_bones:
    eb.head,eb.tail=original_rest[eb.name]
root_bone=bpy.context.object.data.edit_bones.get("Root") or bpy.context.object.data.edit_bones.get("root")
pelvis_center=group_centers.get("pelvis")
if root_bone and pelvis_center:
    root_bone.head=rig.matrix_world.inverted() @ Vector((0,0,0))
    root_bone.tail=rig.matrix_world.inverted() @ pelvis_center
    root_bone.use_connect=False
for eb in rig.data.edit_bones:
    own=group_centers.get(eb.name)
    if own is None: continue
    parent_center=group_centers.get(eb.parent.name) if eb.parent else None
    child_centers=[group_centers[ch.name] for ch in eb.children if ch.name in group_centers]
    head=(parent_center+own)*0.5 if parent_center else own.copy()
    if child_centers:
        child_mean=sum(child_centers,Vector())/len(child_centers)
        tail=(own+child_mean)*0.5
    else:
        axis=(own-parent_center).normalized() if parent_center and (own-parent_center).length>1e-6 else (eb.tail-eb.head).normalized()
        extent=max(0.01,eb.length*0.5)
        tail=own+axis*extent
    if (tail-head).length<0.005:
        tail=head+Vector((0,0,0.005))
    eb.head=rig.matrix_world.inverted() @ head
    eb.tail=rig.matrix_world.inverted() @ tail
    if eb.parent:
        siblings=[ch for ch in eb.parent.children if ch.name in group_centers]
        eb.use_connect=bool((eb.parent.name in group_centers and len(siblings)==1) or
                            (eb.parent==root_bone and eb.name=="pelvis" and pelvis_center is not None))
    else:
        eb.use_connect=False
bpy.ops.object.mode_set(mode="OBJECT")
bpy.context.view_layer.update()
centroid_fit=[]
for name,center in group_centers.items():
    bone=rig.data.bones.get(name)
    if not bone: continue
    h=rig.matrix_world @ bone.head_local; t=rig.matrix_world @ bone.tail_local
    v=t-h; q=max(0,min(1,(center-h).dot(v)/max(v.length_squared,1e-12)))
    centroid_fit.append({"name":name,"centroid_to_segment_m":(center-(h+q*v)).length})
centroid_tests=run_pose_tests("surface-centroid-rest-rebuild")
parent_gaps=[]
for bone in rig.data.bones:
    if bone.parent:
        parent_gaps.append({"bone":bone.name,"parent":bone.parent.name,
            "gap_m":(bone.head_local-bone.parent.tail_local).length,"connected":bone.use_connect})
emit("deformation_check_surface_centroid_rebuild",correction="bone endpoints derived from same-name group centroids and adjacent group hierarchy",
     centroid_fit_max_m=max((x["centroid_to_segment_m"] for x in centroid_fit),default=0),
     centroid_fit_rms_m=(sum(x["centroid_to_segment_m"]**2 for x in centroid_fit)/max(1,len(centroid_fit)))**0.5,
     centroid_fits=centroid_fit,parent_joint_gap_max_m=max((g["gap_m"] for g in parent_gaps),default=0),
     parent_joint_gaps=parent_gaps,tests=centroid_tests)

# Reproduce only A1's body decimation and focal surface-retention measurement; no export/render.
# This separates the previously failing geometry stage from slow Blender teardown.
face_names = ("head", "neck", "neck_01", "ears", "lips")
hand_names = [n for n in group_by_name if n in {"hand_l", "hand_r", "fingernails"}
              or n.startswith(("thumb_", "index_", "middle_", "ring_", "pinky_"))]
def ids_for(names):
    indices = {group_by_name[n].index for n in names if n in group_by_name}
    return {v.index for v in body.data.vertices
            if any(a.group in indices and a.weight > 0.05 for a in v.groups)}
face_ids, hand_ids = ids_for(face_names), ids_for(hand_names)
adjacency = {v.index: set() for v in body.data.vertices}
for edge in body.data.edges:
    a,b=edge.vertices
    adjacency[a].add(b); adjacency[b].add(a)
source_tris = sum(max(0, len(p.vertices)-2) for p in body.data.polygons)
from mathutils.bvhtree import BVHTree
def distances_to_surface(bvh, ids):
    values=[]
    for idx in ids:
        nearest=bvh.find_nearest(body.matrix_world @ body.data.vertices[idx].co)
        if nearest: values.append(float(nearest[3]))
    return values
def distance_summary(values):
    ordered=sorted(values)
    def quantile(q): return ordered[min(len(ordered)-1,int((len(ordered)-1)*q))] if ordered else None
    return {"samples":len(ordered),"within_5mm":sum(x<=0.005 for x in ordered)/max(1,len(ordered)),
            "within_10mm":sum(x<=0.010 for x in ordered)/max(1,len(ordered)),
            "within_35mm_legacy":sum(x<=0.035 for x in ordered)/max(1,len(ordered)),
            "p50_m":quantile(.50),"p90_m":quantile(.90),"p95_m":quantile(.95),
            "max_m":ordered[-1] if ordered else None}
def retention(bvh, ids):
    return distance_summary(distances_to_surface(bvh,ids))["within_35mm_legacy"]
hand_group_ids = {name: ids_for((name,)) for name in hand_names}
protected = set(face_ids | hand_ids)
frontier = set(protected)
sweep = []
for ring_count in range(5):
    if ring_count:
        frontier = {n for i in frontier for n in adjacency[i]} - protected
        protected.update(frontier)
    protect = body.vertex_groups.new(name=f"Diagnostic_Protect_{ring_count}")
    for idx in protected:
        protect.add([idx], 1.0, "REPLACE")
    dec = body.modifiers.new(f"Diagnostic_Decimate_{ring_count}", "DECIMATE")
    dec.decimate_type = "COLLAPSE"
    dec.ratio = min(1.0, 7200.0 / max(1, source_tris))
    dec.vertex_group = protect.name
    dec.invert_vertex_group = True
    stage = time.monotonic()
    bpy.context.view_layer.update()
    evaluated = body.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = evaluated.to_mesh()
    eval_tris = sum(max(0, len(p.vertices)-2) for p in mesh.polygons)
    evaluated.to_mesh_clear()
    bvh = BVHTree.FromObject(evaluated, bpy.context.evaluated_depsgraph_get())
    result = {"transition_rings": ring_count, "source_triangles": source_tris,
        "evaluated_triangles": eval_tris, "requested_ratio": dec.ratio,
        "protected_vertices": len(protected), "face_vertices": len(face_ids),
        "hand_vertices": len(hand_ids), "face_retention_35mm": retention(bvh, face_ids),
        "hand_retention_35mm": retention(bvh, hand_ids),
        "per_hand_group_retention_35mm": {name: retention(bvh, ids) for name,ids in hand_group_ids.items()},
        "elapsed_s": time.monotonic()-stage}
    sweep.append(result)
    body.modifiers.remove(dec)
    body.vertex_groups.remove(protect)
emit("decimation_retention_sweep", results=sweep)
# Discriminate whether Blender's vertex-group inversion semantics are opposite the current
# protection assumption. Same source mesh, focal mask, ratio and BVH criterion; only invert toggles.
inversion_results = []
for invert in (True, False):
    protect = body.vertex_groups.new(name=f"Diagnostic_Inversion_{invert}")
    for idx in face_ids | hand_ids:
        protect.add([idx], 1.0, "REPLACE")
    dec = body.modifiers.new(f"Diagnostic_Inversion_Decimate_{invert}", "DECIMATE")
    dec.decimate_type = "COLLAPSE"
    dec.ratio = min(1.0, 7200.0 / max(1, source_tris))
    dec.vertex_group = protect.name
    dec.invert_vertex_group = invert
    stage = time.monotonic()
    bpy.context.view_layer.update()
    evaluated = body.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = evaluated.to_mesh()
    tri_count = sum(max(0, len(p.vertices)-2) for p in mesh.polygons)
    evaluated.to_mesh_clear()
    bvh = BVHTree.FromObject(evaluated, bpy.context.evaluated_depsgraph_get())
    inversion_results.append({"invert_vertex_group": invert, "evaluated_triangles": tri_count,
        "face_retention_35mm": retention(bvh, face_ids),
        "hand_retention_35mm": retention(bvh, hand_ids),
        "elapsed_s": time.monotonic()-stage})
    body.modifiers.remove(dec)
    body.vertex_groups.remove(protect)
emit("decimation_inversion_probe", results=inversion_results)
# Budget feasibility for a materially different strategy: keep original focal source polygons
# intact and simplify only the non-focal partition. Report how many original triangles must be
# retained as the focal surface before attempting any join/weld implementation.
face_adjacency = {i: set() for i in range(len(body.data.vertices))}
for edge in body.data.edges:
    a,b=edge.vertices
    face_adjacency[a].add(b); face_adjacency[b].add(a)
region = set(face_ids | hand_ids)
partition_counts = []
for rings in range(5):
    if rings:
        region |= {n for i in tuple(region) for n in face_adjacency[i]}
    stats = {"rings": rings, "region_vertices": len(region), "focal_triangles_any": 0,
             "focal_triangles_all": 0, "focal_triangles_majority": 0,
             "rest_triangles_after_any_partition": 0}
    for poly in body.data.polygons:
        verts = tuple(poly.vertices)
        tri = max(0, len(verts)-2)
        inside = sum(i in region for i in verts)
        if inside:
            stats["focal_triangles_any"] += tri
        if inside == len(verts):
            stats["focal_triangles_all"] += tri
        if inside * 2 >= len(verts):
            stats["focal_triangles_majority"] += tri
        if inside == 0:
            stats["rest_triangles_after_any_partition"] += tri
    partition_counts.append(stats)
emit("preserve_original_focal_partition_budget", total_source_triangles=source_tris,
     full_body_allocation_target=8000, counts=partition_counts)

# Compare materially different built-in processing modes on the same source/regions. None is
# allowed to waive hand/face thresholds; the outputs are candidate screening only.
def evaluate_modifier(mod, label, **params):
    for key,value in params.items():
        setattr(mod,key,value)
    stage=time.monotonic()
    bpy.context.view_layer.update()
    evaluated=body.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh=evaluated.to_mesh()
    tris=sum(max(0,len(poly.vertices)-2) for poly in mesh.polygons)
    evaluated.to_mesh_clear()
    bvh=BVHTree.FromObject(evaluated,bpy.context.evaluated_depsgraph_get())
    result={"candidate":label,"triangles":tris,
            "face_retention_35mm":retention(bvh,face_ids),
            "hand_retention_35mm":retention(bvh,hand_ids),
            "elapsed_s":time.monotonic()-stage}
    body.modifiers.remove(mod)
    return result

variant_results=[]
# Evaluate on the real body object/modifier stack; preserve the pre-existing armature
# modifier and remove each trial modifier immediately after measuring it.
for ratio in (0.1947419643,0.10,0.06):
    mod=body.modifiers.new(f"Probe_Collapse_{ratio}","DECIMATE")
    variant_results.append(evaluate_modifier(mod,f"COLLAPSE ratio={ratio}",decimate_type="COLLAPSE",ratio=ratio))
for iterations in (1,2,3):
    mod=body.modifiers.new(f"Probe_Unsubdiv_{iterations}","DECIMATE")
    variant_results.append(evaluate_modifier(mod,f"UNSUBDIV iterations={iterations}",
        decimate_type="UNSUBDIV",iterations=iterations))
for angle in (0.0872665,0.2617994,0.5235988,0.7853982):
    mod=body.modifiers.new(f"Probe_Dissolve_{angle}","DECIMATE")
    variant_results.append(evaluate_modifier(mod,f"DISSOLVE angle={angle}",
        decimate_type="DISSOLVE",angle_limit=angle))
factor_results=[]
factor_prop=bpy.types.DecimateModifier.bl_rna.properties.get("vertex_group_factor")
for factor in (0.25,0.5,1.0):
    protect=body.vertex_groups.new(name=f"Diagnostic_Factor_{factor}")
    for idx in face_ids | hand_ids:
        protect.add([idx],1.0,"REPLACE")
    mod=body.modifiers.new(f"Probe_Factor_{factor}","DECIMATE")
    mod.decimate_type="COLLAPSE"
    mod.ratio=min(1.0,7200.0/max(1,source_tris))
    mod.vertex_group=protect.name
    mod.invert_vertex_group=True
    mod.vertex_group_factor=factor
    factor_results.append(evaluate_modifier(mod,f"COLLAPSE protect factor={factor}"))
    body.vertex_groups.remove(protect)
api_range={"default":factor_prop.default,"hard_min":factor_prop.hard_min,"hard_max":factor_prop.hard_max} if factor_prop else None
emit("alternative_decimation_modes", blender_decimate_types=[item.identifier for item in
     bpy.types.DecimateModifier.bl_rna.properties["decimate_type"].enum_items],
     vertex_group_factor=api_range, results=variant_results, protect_factor_results=factor_results)
# Measure polygon budgets for face-only and hand-only masks, then test DISSOLVE with focused
# hand/digit constraints around the promising ~7.3k-triangle angle-limit candidate.
region_budget=[]
for label,ids in (("face_only",face_ids),("hand_only",hand_ids),("face_plus_hand",face_ids|hand_ids)):
    region=set(ids); front=set(ids)
    rows=[]
    for rings in range(4):
        if rings:
            front={n for i in front for n in face_adjacency[i]}-region
            region.update(front)
        focal=rest=0
        for poly in body.data.polygons:
            tri=max(0,len(poly.vertices)-2)
            if any(i in region for i in poly.vertices): focal+=tri
            else: rest+=tri
        rows.append({"rings":rings,"region_vertices":len(region),"incident_triangles":focal,
                     "nonincident_triangles":rest})
    region_budget.append({"region":label,"rows":rows})
emit("separate_region_triangle_budgets",regions=region_budget)
dissolve_focus=[]
mask_options={"hand_only":hand_ids,
              "hand_plus_one_vertex_ring":None,
              "terminal_digits_only":ids_for([n for n in hand_names if n.endswith(("_02_l","_02_r","_03_l","_03_r"))])}
front=set(hand_ids); ring_one=set(hand_ids)|{n for i in hand_ids for n in face_adjacency[i]}
mask_options["hand_plus_one_vertex_ring"]=ring_one
for label,ids in mask_options.items():
    protect=body.vertex_groups.new(name=f"DissolveProtect_{label}")
    for idx in ids: protect.add([idx],1.0,"REPLACE")
    mod=body.modifiers.new(f"Dissolve_{label}","DECIMATE")
    mod.decimate_type="DISSOLVE"; mod.angle_limit=0.5235988
    mod.vertex_group=protect.name; mod.invert_vertex_group=True
    dissolve_focus.append(evaluate_modifier(mod,f"DISSOLVE focus={label}"))
    body.vertex_groups.remove(protect)
emit("dissolve_hand_focus_probe",results=dissolve_focus)
# Explicit budget experiment: isolate original polygons incident to hand/digit vertices into a
# temporary diagnostic component, simplify only that component, and report its cost alongside the
# untouched complementary body/head component. This is not an approved production split: seams,
# weights, UVs, materials, and animation still require integration and visual qualification.
hand_polys=[]; remainder_polys=[]
for poly in body.data.polygons:
    (hand_polys if any(i in hand_ids for i in poly.vertices) else remainder_polys).append(poly)
def make_component(name,polygons):
    used=sorted({i for poly in polygons for i in poly.vertices})
    remap={old:new for new,old in enumerate(used)}
    mesh=bpy.data.meshes.new(name+"Mesh")
    mesh.from_pydata([body.data.vertices[i].co for i in used],[],
                     [[remap[i] for i in poly.vertices] for poly in polygons])
    mesh.update()
    obj=bpy.data.objects.new(name,mesh); bpy.context.collection.objects.link(obj)
    obj.matrix_world=body.matrix_world.copy()
    return obj
hand_component=make_component("DiagnosticHands",hand_polys)
rest_component=make_component("DiagnosticBodyHead",remainder_polys)
hand_source_tri=sum(max(0,len(p.vertices)-2) for p in hand_component.data.polygons)
rest_source_tri=sum(max(0,len(p.vertices)-2) for p in rest_component.data.polygons)
component_tests=[]
for hand_ratio in (0.25,0.40,0.60,0.80,1.0):
    hm=hand_component.modifiers.new("HandBudgetProbe","DECIMATE"); hm.decimate_type="COLLAPSE"; hm.ratio=hand_ratio
    bpy.context.view_layer.update()
    he=hand_component.evaluated_get(bpy.context.evaluated_depsgraph_get())
    hmesh=he.to_mesh(); htris=sum(max(0,len(p.vertices)-2) for p in hmesh.polygons); he.to_mesh_clear()
    hbvh=BVHTree.FromObject(he,bpy.context.evaluated_depsgraph_get())
    # Pair each hand component level with an explicitly reported unchanged remainder; no hidden geometry.
    rbvh=BVHTree.FromObject(rest_component,bpy.context.evaluated_depsgraph_get())
    component_tests.append({"hand_ratio":hand_ratio,"hand_component_triangles":htris,
        "remainder_body_head_triangles_unchanged":rest_source_tri,
        "unoptimized_combined_triangles":htris+rest_source_tri,
        "hand_source_vertex_retention_35mm":retention(hbvh,hand_ids),
        "hand_source_vertex_surface_distance":distance_summary(distances_to_surface(hbvh,hand_ids)),
        "face_source_vertex_retention_35mm_against_remainder":retention(rbvh,face_ids),
        "hand_component_source_triangles":hand_source_tri})
    hand_component.modifiers.remove(hm)
emit("separate_hand_component_budget_probe", hand_incident_source_triangles=hand_source_tri,
     body_head_complement_source_triangles=rest_source_tri,
     combined_source_triangles=hand_source_tri+rest_source_tri,allocation_ceiling=8000,
     measurements_are_source_vertex_distance_not_prd_visual_acceptance=True,results=component_tests)
bpy.data.objects.remove(hand_component,do_unlink=True); bpy.data.objects.remove(rest_component,do_unlink=True)
emit("diagnostic_complete", elapsed_s=round(time.monotonic()-started, 3))
# Blender 4.5's headless native teardown stalls after large mesh evaluation even though all
# measurement stages are finished; outputs above are fsync'd. Exit directly after completion.
os._exit(0)
