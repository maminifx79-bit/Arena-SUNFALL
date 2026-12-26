#!/usr/bin/env python3
"""Inventory UAL animation compatibility against the retrieved editable Melika rig.

This is a compatibility screen, not semantic animation acceptance or a retargeted deliverable.
"""
import hashlib
import json
import lzma
import math
import os
import re
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

MASTER = Path(os.environ["SUNFALL_MELIKA_MASTER"]).resolve()
UAL_XZ = Path(os.environ["SUNFALL_UAL_XZ"]).resolve()
OUT = Path(os.environ["SUNFALL_UAL_OUT"]).resolve()
OUT.mkdir(parents=True, exist_ok=True)
raw = lzma.decompress(UAL_XZ.read_bytes())
fbx = OUT / "UAL1_Standard.fbx"
fbx.write_bytes(raw)
source_sha = hashlib.sha256(raw).hexdigest()
source_bytes = len(raw)
if source_bytes != 24_908_124 or source_sha != "05b7912f6926eb023b3bf5133012dca1ee27e41f453909857e1d471e9eacef12":
    raise RuntimeError(f"Reconstructed UAL original does not match pinned provenance: {source_bytes} bytes {source_sha}")
bpy.ops.wm.open_mainfile(filepath=str(MASTER))
bpy.context.view_layer.update()
target = bpy.data.objects.get("Melika_Rig")
if target is None or target.type != "ARMATURE":
    raise RuntimeError("Retrieved editable master has no Melika_Rig armature")
target_names = {b.name for b in target.data.bones}
# Import is an inspection only; no source actions or geometry are saved into the master.
bpy.ops.import_scene.fbx(filepath=str(fbx), use_anim=True, ignore_leaf_bones=True,
                         automatic_bone_orientation=False)
sources = [o for o in bpy.data.objects if o.type == "ARMATURE" and o != target]
if not sources:
    raise RuntimeError("UAL FBX imported without a source armature")
source = max(sources, key=lambda o: len(o.data.bones))
source_names = {b.name for b in source.data.bones}
exact = sorted(source_names & target_names)
# Record likely normalized-name suggestions for manual mapping review, never auto-accept them.
def norm(s): return re.sub(r"[^a-z0-9]", "", s.lower())
normalized = {}
for src_name in sorted(source_names):
    matches = [dst for dst in target_names if norm(dst) == norm(src_name)]
    if matches: normalized[src_name] = matches
# Compare skeleton anatomy after height normalization without altering either rig.
source_points=[source.matrix_world @ p for b in source.data.bones for p in (b.head_local,b.tail_local)]
target_points=[target.matrix_world @ p for b in target.data.bones for p in (b.head_local,b.tail_local)]
source_height=max(p.z for p in source_points)-min(p.z for p in source_points)
target_height=max(p.z for p in target_points)-min(p.z for p in target_points)
def bone_point(obj,name,endpoint="head"):
    bone=obj.data.bones.get(name)
    if bone is None: return None
    local=bone.head_local if endpoint=="head" else bone.tail_local
    return obj.matrix_world @ local
body=bpy.data.objects.get("Melika_Base")
if body is None or body.type!="MESH": raise RuntimeError("A1 master has no Melika_Base mesh")
group_by_name={g.name:g for g in body.vertex_groups}
group_centers={}
for name,group in group_by_name.items():
    weighted=[]
    for v in body.data.vertices:
        for a in v.groups:
            if a.group==group.index and a.weight>0.05:
                weighted.append((body.matrix_world @ v.co,a.weight)); break
    if weighted:
        total=sum(w for _,w in weighted)
        group_centers[name]=sum((p*w for p,w in weighted),Vector())/total
def anatomical_basis(obj,swap_side_labels=False,use_surface_groups=False):
    if use_surface_groups:
        pelvis=group_centers.get("pelvis"); neck=group_centers.get("neck_01")
        left_name,right_name=("clavicle_r","clavicle_l") if swap_side_labels else ("clavicle_l","clavicle_r")
        left=group_centers.get(left_name); right=group_centers.get(right_name)
    else:
        pelvis=bone_point(obj,"pelvis"); neck=bone_point(obj,"neck_01")
        left_name,right_name=("clavicle_r","clavicle_l") if swap_side_labels else ("clavicle_l","clavicle_r")
        left=bone_point(obj,left_name); right=bone_point(obj,right_name)
    if not all((pelvis,neck,left,right)):
        raise RuntimeError(f"Rig {obj.name} lacks pelvis/neck/clavicle alignment landmarks")
    z=(neck-pelvis).normalized()
    x=(left-right).normalized()
    y=z.cross(x).normalized()
    x=y.cross(z).normalized()
    return pelvis,neck,Matrix((x,y,z)).transposed()
def fit_frames(swap_side_labels=False,surface_target=False):
    sp,sn,sbasis=anatomical_basis(source,swap_side_labels)
    tp,tn,tbasis=anatomical_basis(target,False,use_surface_groups=surface_target)
    scale=(tn-tp).length/max((sn-sp).length,1e-9)
    transform=tbasis @ sbasis.transposed()
    offset=tp-(transform @ sp)*scale
    return scale,transform,offset
height_scale,rotation,translation=fit_frames(False)
rest_comparison=[]
for src_name in sorted(source_names):
    matches=normalized.get(src_name,[])
    if len(matches)!=1: continue
    sb=source.data.bones[src_name]; tb=target.data.bones[matches[0]]
    sh=source.matrix_world @ sb.head_local; st=source.matrix_world @ sb.tail_local
    th=target.matrix_world @ tb.head_local; tt=target.matrix_world @ tb.tail_local
    sd=(st-sh).normalized(); td=(tt-th).normalized()
    rest_comparison.append({"source_bone":src_name,"target_bone":matches[0],
        "source_parent":sb.parent.name if sb.parent else None,
        "target_parent":tb.parent.name if tb.parent else None,
        "parent_match_normalized":norm(sb.parent.name)==norm(tb.parent.name) if sb.parent and tb.parent else sb.parent is None and tb.parent is None,
        "source_length_m":(st-sh).length,"target_length_m":(tt-th).length,
        "length_ratio_target_over_scaled_source":(tt-th).length/max((st-sh).length*height_scale,1e-9),
        "head_error_after_anatomical_basis_alignment_m":(th-(rotation @ (sh*height_scale)+translation)).length,
        "direction_dot_after_alignment":float((rotation @ sd).dot(td))})
# Test whether apparent left/right inversion is a coordinate convention mismatch. This maps
# source *_l bones to target *_r (and vice versa), fits the lateral basis accordingly, and reports
# rather than silently selecting the mapping.
swap_scale,swap_rotation,swap_translation=fit_frames(True)
def swap_side(name):
    if name.endswith("_l"): return name[:-2]+"_r"
    if name.endswith("_r"): return name[:-2]+"_l"
    if name=="Root": return "Root"
    return name
side_swapped=[]
for src_name in sorted(source_names):
    dst_name=swap_side(src_name)
    if dst_name=="Root": dst_name="root" if "root" in target_names else dst_name
    if dst_name not in target_names: continue
    sb=source.data.bones[src_name]; tb=target.data.bones[dst_name]
    sh=source.matrix_world @ sb.head_local; st=source.matrix_world @ sb.tail_local
    th=target.matrix_world @ tb.head_local; tt=target.matrix_world @ tb.tail_local
    sd=(st-sh).normalized(); td=(tt-th).normalized()
    parent_expected=swap_side(sb.parent.name) if sb.parent else None
    if parent_expected=="Root": parent_expected="root" if "root" in target_names else parent_expected
    side_swapped.append({"source_bone":src_name,"target_bone":dst_name,
        "parent_match_after_side_swap":(parent_expected==tb.parent.name if tb.parent else parent_expected is None),
        "head_error_after_alignment_m":(th-(swap_rotation @ (sh*swap_scale)+swap_translation)).length,
        "length_ratio_target_over_scaled_source":(tt-th).length/max((st-sh).length*swap_scale,1e-9),
        "direction_dot_after_alignment":float((swap_rotation @ sd).dot(td))})
# Predict a target rest skeleton rebuilt directly from the base mesh's weighted group centroids,
# then test mirrored UAL mapping against it without modifying/saving the master.
surface_scale,surface_rotation,surface_translation=fit_frames(True,surface_target=True)
target_by_norm={norm(n):n for n in target_names}
centroid_bones={}
for bone in target.data.bones:
    own=group_centers.get(bone.name)
    if bone.name in ("Root","root") and "pelvis" in group_centers:
        centroid_bones[bone.name]=(Vector((0,0,0)),group_centers["pelvis"])
        continue
    if own is None: continue
    parent_center=group_centers.get(bone.parent.name) if bone.parent else None
    child_centers=[group_centers[ch.name] for ch in bone.children if ch.name in group_centers]
    head=(parent_center+own)*0.5 if parent_center else own.copy()
    if child_centers: tail=(own+sum(child_centers,Vector())/len(child_centers))*0.5
    else:
        old=target.matrix_world @ bone.tail_local - target.matrix_world @ bone.head_local
        axis=(own-parent_center).normalized() if parent_center and (own-parent_center).length>1e-6 else old.normalized()
        tail=own+axis*max(0.01,old.length*0.5)
    if bone.name in ("Root","root") and "pelvis" in group_centers:
        head=Vector((0,0,0)); tail=group_centers["pelvis"]
    centroid_bones[bone.name]=(head,tail)
surface_rebuilt=[]
def mapped_surface_name(src_name):
    return target_by_norm.get(norm(swap_side(src_name)))
for src_name in sorted(source_names):
    dst_name=mapped_surface_name(src_name)
    if not dst_name or dst_name not in centroid_bones: continue
    sb=source.data.bones[src_name]; sh=source.matrix_world @ sb.head_local; st=source.matrix_world @ sb.tail_local
    th,tt=centroid_bones[dst_name]
    sd=(st-sh).normalized(); td=(tt-th).normalized()
    source_parent=mapped_surface_name(sb.parent.name) if sb.parent else None
    target_parent=target.data.bones[dst_name].parent.name if target.data.bones[dst_name].parent else None
    surface_rebuilt.append({"source_bone":src_name,"predicted_target_bone":dst_name,
        "parent_match_after_mapping":norm(source_parent)==norm(target_parent) if source_parent and target_parent else source_parent is None and target_parent is None,
        "head_error_m":(th-(surface_rotation @ (sh*surface_scale)+surface_translation)).length,
        "length_ratio_target_over_scaled_source":(tt-th).length/max((st-sh).length*surface_scale,1e-9),
        "direction_dot_after_alignment":float((surface_rotation @ sd).dot(td))})

actions=[]
for action in bpy.data.actions:
    # Imported action inventories are valid only when the source armature has an NLA/action
    # assignment; names alone are retained as library candidates, not accepted semantic clips.
    actions.append({"name":action.name,"frame_start":float(action.frame_range[0]),
                    "frame_end":float(action.frame_range[1]),
                    "duration_frames":float(action.frame_range[1]-action.frame_range[0])})
actions.sort(key=lambda x:x["name"].lower())
required = ["idle","walk","run","sprint","jump","fall","land","dodge","block","parry",
            "light1","light2","light3","heavy","skill1","skill2","skill3","hit","stagger",
            "death","interact","heal","switch"]
# Alias candidates assist review only. Distinct, semantically appropriate clips remain required.
aliases={"run":("run","jog"),"light1":("sword_attack",),"light2":("attack",),"light3":("attack",),
         "heavy":("heavy", "power_attack"),"fall":("jump_loop", "fall"),
         "land":("jump_land",),"dodge":("dodge", "roll"),"parry":("parry",),
         "skill1":("spell", "cast"),"skill2":("spell", "cast"),"skill3":("spell", "cast"),
         "switch":("switch",),"heal":("heal",),"stagger":("stagger",),"block":("block",)}
def candidate_tokens(name, semantic):
    n=name.lower().replace(" ","_")
    tokens=aliases.get(semantic,(semantic,))
    if semantic in ("idle","walk","sprint","jump","hit","death","interact"):
        tokens=(semantic,)
    return any(t in n for t in tokens)
semantic_candidates={key:[a["name"] for a in actions if candidate_tokens(a["name"],key)]
                     for key in required}
# Bounded pose-retarget proof on a temporary copy whose rest bones come from surface-region
# centroids. Sample representative UAL actions; never save this rig or treat the clips as accepted.
def bone_depth(bone):
    n=0; parent=bone.parent
    while parent: n+=1; parent=parent.parent
    return n

def horizontal_root_trajectory(delta):
    """Extract world-XY translation and world-up yaw; retain vertical and tilt motion."""
    loc,rot,scale=delta.decompose()
    yaw=rot.to_euler('XYZ').z
    return Matrix.Translation(Vector((loc.x,loc.y,0.0))) @ Matrix.Rotation(yaw,4,'Z')
probe_rig=target.copy(); probe_rig.data=target.data.copy(); probe_rig.name="UALRetargetProbe_Rig"
bpy.context.collection.objects.link(probe_rig)
probe_body=body.copy(); probe_body.data=body.data.copy(); probe_body.name="UALRetargetProbe_Body"
bpy.context.collection.objects.link(probe_body)
for mod in list(probe_body.modifiers):
    if mod.type=="ARMATURE": mod.object=probe_rig
    elif mod.type=="DECIMATE": probe_body.modifiers.remove(mod)
# Apply the same predicted surface-centroid construction to the temporary duplicate.
bpy.context.view_layer.objects.active=probe_rig
bpy.ops.object.mode_set(mode="EDIT")
edit_bones=probe_rig.data.edit_bones
root_edit=edit_bones.get("Root") or edit_bones.get("root")
if root_edit and "pelvis" in group_centers:
    root_edit.head=probe_rig.matrix_world.inverted() @ Vector((0,0,0))
    root_edit.tail=probe_rig.matrix_world.inverted() @ group_centers["pelvis"]
for eb in edit_bones:
    own=group_centers.get(eb.name)
    if own is None: continue
    parent_center=group_centers.get(eb.parent.name) if eb.parent else None
    child_centers=[group_centers[ch.name] for ch in eb.children if ch.name in group_centers]
    head=(parent_center+own)*0.5 if parent_center else own.copy()
    if child_centers: tail=(own+sum(child_centers,Vector())/len(child_centers))*0.5
    else:
        old=eb.tail-eb.head
        axis=(own-parent_center).normalized() if parent_center and (own-parent_center).length>1e-6 else old.normalized()
        tail=own+axis*max(0.01,old.length*0.5)
    if (tail-head).length<0.005: tail=head+Vector((0,0,0.005))
    eb.head=probe_rig.matrix_world.inverted() @ head; eb.tail=probe_rig.matrix_world.inverted() @ tail
    if eb.parent:
        kids=[ch for ch in eb.parent.children if ch.name in group_centers]
        eb.use_connect=bool((eb.parent.name in group_centers and len(kids)==1) or
                            (eb.parent==root_edit and eb.name=="pelvis" and "pelvis" in group_centers))
bpy.ops.object.mode_set(mode="OBJECT")
bpy.context.view_layer.update()
probe_rig.data.pose_position="POSE"
base_eval=probe_body.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
base_positions=[probe_body.matrix_world @ v.co for v in base_eval.vertices]
probe_body.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh_clear()
source.animation_data_create()
retarget_trials=[]
for suffix in ("Idle_Loop","Walk_Loop","Sword_Attack","Jump_Loop","Death01"):
    action=next((a for a in bpy.data.actions if a.name.endswith("|"+suffix)),None)
    if action is None: continue
    source.animation_data.action=action
    slots=getattr(action,"slots",None)
    if slots and hasattr(source.animation_data,"action_slot"):
        source.animation_data.action_slot=slots[0]
    start=float(action.frame_range[0]); end=float(action.frame_range[1]); mid=(start+end)*0.5
    sample_frames=sorted(set((start,mid,end)))
    bpy.context.scene.frame_set(int(start)); bpy.context.view_layer.update()
    first={b.name:source.matrix_world @ source.pose.bones[b.name].matrix for b in source.data.bones}
    first_basis={b.name:source.pose.bones[b.name].matrix_basis.copy() for b in source.data.bones}
    source_object_start=source.matrix_world.copy()
    motion_bones=[b.name for b in source.data.bones if norm(b.name) in {"root","hips","hip","pelvis","motionroot","rootmotion"}]
    action_fcurves=[]
    for layer in getattr(action,"layers",[]):
        for strip in getattr(layer,"strips",[]):
            for bag in getattr(strip,"channelbags",[]):
                for curve in getattr(bag,"fcurves",[]):
                    points=list(curve.keyframe_points)
                    action_fcurves.append({"data_path":curve.data_path,"array_index":curve.array_index,
                        "key_count":len(points),"value_min":min((p.co.y for p in points),default=None),
                        "value_max":max((p.co.y for p in points),default=None),
                        "frame_min":min((p.co.x for p in points),default=None),"frame_max":max((p.co.x for p in points),default=None)})
    if not action_fcurves:
        action_fcurves=[]
        for fc in getattr(action,"fcurves",[]):
            points=list(fc.keyframe_points)
            action_fcurves.append({"data_path":fc.data_path,"array_index":fc.array_index,
                "key_count":len(points),"value_min":min((p.co.y for p in points),default=None),
                "value_max":max((p.co.y for p in points),default=None),
                "frame_min":min((p.co.x for p in points),default=None),"frame_max":max((p.co.x for p in points),default=None)})
    frame_results=[]; clip_start_positions=None; in_place_start_positions=None; local_start_positions=None
    ordered_target=sorted(probe_rig.data.bones,key=bone_depth)
    for frame in sample_frames:
        bpy.context.scene.frame_set(int(round(frame))); bpy.context.view_layer.update()
        for pb in probe_rig.pose.bones:
            pb.matrix_basis=Matrix.Identity(4)
        bpy.context.view_layer.update()
        source_translation=[]; source_rotation=[]
        root_src=next((n for n in source_names if norm(n)=="root"),None)
        root_current=source.matrix_world @ source.pose.bones[root_src].matrix if root_src else None
        root_delta=root_current @ first[root_src].inverted() if root_src else Matrix.Identity(4)
        object_delta=source.matrix_world @ source_object_start.inverted()
        trajectory_deltas={name:(source.matrix_world @ source.pose.bones[name].matrix) @ first[name].inverted() for name in motion_bones}
        for sb in sorted(source.data.bones,key=bone_depth):
            dst_name=mapped_surface_name(sb.name)
            if not dst_name or dst_name not in probe_rig.pose.bones: continue
            current=source.matrix_world @ source.pose.bones[sb.name].matrix
            delta=current @ first[sb.name].inverted()
            source_translation.append(delta.translation.length)
            source_rotation.append(delta.to_3x3().to_quaternion().angle)
            delta_target=surface_rotation.to_4x4() @ delta @ surface_rotation.to_4x4().inverted()
            rest_world=probe_rig.matrix_world @ probe_rig.data.bones[dst_name].matrix_local
            desired=delta_target @ rest_world
            probe_rig.pose.bones[dst_name].matrix=probe_rig.matrix_world.inverted() @ desired
            bpy.context.view_layer.update()
        eval_probe=probe_body.evaluated_get(bpy.context.evaluated_depsgraph_get())
        ev=eval_probe.to_mesh()
        positions=[probe_body.matrix_world @ v.co for v in ev.vertices]
        eval_probe.to_mesh_clear()
        # In-place alternative: remove the source root's world delta from all bones; this
        # isolates articulated motion from locomotion translation for combat/pose inspection.
        for pb in probe_rig.pose.bones: pb.matrix_basis=Matrix.Identity(4)
        bpy.context.view_layer.update()
        for sb in sorted(source.data.bones,key=bone_depth):
            dst_name=mapped_surface_name(sb.name)
            if not dst_name or dst_name not in probe_rig.pose.bones: continue
            current=source.matrix_world @ source.pose.bones[sb.name].matrix
            delta=current @ first[sb.name].inverted()
            if sb.name==root_src: delta=Matrix.Identity(4)
            elif root_src:
                trajectory=horizontal_root_trajectory(root_delta)
                delta=trajectory.inverted() @ delta
            delta_target=surface_rotation.to_4x4() @ delta @ surface_rotation.to_4x4().inverted()
            rest_world=probe_rig.matrix_world @ probe_rig.data.bones[dst_name].matrix_local
            probe_rig.pose.bones[dst_name].matrix=probe_rig.matrix_world.inverted() @ (delta_target @ rest_world)
            bpy.context.view_layer.update()
        eval_probe=probe_body.evaluated_get(bpy.context.evaluated_depsgraph_get())
        ev=eval_probe.to_mesh()
        in_place_positions=[probe_body.matrix_world @ v.co for v in ev.vertices]
        eval_probe.to_mesh_clear()
        # Local-channel alternative: copy per-bone transform deltas relative to each clip's
        # first frame, preserving the target hierarchy rather than assigning global bone matrices.
        for pb in probe_rig.pose.bones: pb.matrix_basis=Matrix.Identity(4)
        bpy.context.view_layer.update()
        for sb in sorted(source.data.bones,key=bone_depth):
            dst_name=mapped_surface_name(sb.name)
            if not dst_name or dst_name not in probe_rig.pose.bones: continue
            local_delta=source.pose.bones[sb.name].matrix_basis @ first_basis[sb.name].inverted()
            probe_rig.pose.bones[dst_name].matrix_basis=local_delta
            bpy.context.view_layer.update()
        eval_probe=probe_body.evaluated_get(bpy.context.evaluated_depsgraph_get())
        ev=eval_probe.to_mesh()
        local_positions=[probe_body.matrix_world @ v.co for v in ev.vertices]
        eval_probe.to_mesh_clear()
        if clip_start_positions is None: clip_start_positions=positions
        if in_place_start_positions is None: in_place_start_positions=in_place_positions
        if local_start_positions is None: local_start_positions=local_positions
        from_rest=[(p-q).length for p,q in zip(positions,base_positions)]
        from_clip_start=[(p-q).length for p,q in zip(positions,clip_start_positions)]
        in_place_delta=[(p-q).length for p,q in zip(in_place_positions,in_place_start_positions)]
        local_delta=[(p-q).length for p,q in zip(local_positions,local_start_positions)]
        frame_results.append({"frame":frame,"sampled":len(from_rest),"moved_gt_1e-5m":sum(x>1e-5 for x in from_clip_start),
            "start_pose_offset_max_from_rest_m":max(from_rest,default=0),
            "animation_max_displacement_from_start_m":max(from_clip_start,default=0),
            "animation_mean_displacement_from_start_m":sum(from_clip_start)/max(1,len(from_clip_start)),
            "in_place_max_displacement_from_start_m":max(in_place_delta,default=0),
            "in_place_mean_displacement_from_start_m":sum(in_place_delta)/max(1,len(in_place_delta)),
            "local_channel_max_displacement_from_start_m":max(local_delta,default=0),
            "local_channel_mean_displacement_from_start_m":sum(local_delta)/max(1,len(local_delta)),
            "source_root_delta_translation_m":root_delta.translation.length,
            "source_object_delta_translation_m":object_delta.translation.length,
            "source_motion_bone_deltas_m":{name:list(delta.translation) for name,delta in trajectory_deltas.items()},
            "source_pose_delta_max_translation_m":max(source_translation,default=0),
            "source_pose_delta_max_rotation_rad":max(source_rotation,default=0),
            "finite":all(math.isfinite(x) for p in positions for x in p)})
    retarget_trials.append({"action":action.name,"frames":frame_results,
        "action_fcurves":action_fcurves,"source_object_has_action":bool(source.animation_data and source.animation_data.action),
        "source_object_constraints":[{"name":c.name,"type":c.type,"mute":c.mute} for c in source.constraints],
        "source_nla_tracks":[{"name":t.name,"mute":t.mute,"strips":[s.name for s in t.strips]} for t in (source.animation_data.nla_tracks if source.animation_data else [])],
        "motion_bone_candidates":motion_bones,
        "mapped_source_bones":sum(1 for b in source.data.bones if mapped_surface_name(b.name))})
# Synthetic transform controls for trajectory semantics: root motion is world-XY plus world-up
# yaw; vertical root translation and non-yaw articulation are intentionally retained.
def point_error(a,b): return (a.translation-b.translation).length
control_point=Vector((0.2,0.1,1.0))
control_fixtures={}
fixtures={
    "stationary":(Matrix.Identity(4),Matrix.Identity(4)),
    "known_translation":(Matrix.Translation(Vector((0.25,-0.10,0.0))),Matrix.Identity(4)),
    "known_yaw":(Matrix.Rotation(math.radians(30),4,'Z'),Matrix.Identity(4)),
    "vertical_plus_articulation":(Matrix.Translation(Vector((0.25,-0.10,0.12))) @ Matrix.Rotation(math.radians(30),4,'Z'),
        Matrix.Translation(Vector((0,0,0.04))) @ Matrix.Rotation(math.radians(20),4,'X')),
}
for label,(root_transform,articulation) in fixtures.items():
    full=root_transform @ articulation
    isolated=horizontal_root_trajectory(root_transform).inverted() @ full
    expected_vertical=Matrix.Translation(Vector((0,0,root_transform.translation.z))) @ articulation
    control_fixtures[label]={"root_xy_m":list(root_transform.translation.xy),
        "root_vertical_m":root_transform.translation.z,
        "root_yaw_rad":root_transform.to_3x3().to_quaternion().to_euler('XYZ').z,
        "full_motion_point_m":list(full @ control_point),
        "in_place_point_m":list(isolated @ control_point),
        "expected_in_place_point_m":list(expected_vertical @ control_point),
        "articulation_only_point_m":list(articulation @ control_point),
        "in_place_error_m":((isolated @ control_point)-(expected_vertical @ control_point)).length,
        "trajectory_preserved_in_full":(full @ control_point-root_transform @ articulation @ control_point).length<1e-7,
        "articulation_preserved":(articulation.to_quaternion().angle>0.1 if label=="vertical_plus_articulation" else True)}
if any(v["in_place_error_m"]>1e-5 or not v["trajectory_preserved_in_full"] for v in control_fixtures.values()):
    raise RuntimeError(f"Root trajectory control failed: {control_fixtures}")
if ((Vector(control_fixtures["known_translation"]["full_motion_point_m"])-control_point).length<0.1 or
    (Vector(control_fixtures["known_yaw"]["full_motion_point_m"])-control_point).length<0.05 or
    abs(control_fixtures["vertical_plus_articulation"]["in_place_point_m"][2]-
        control_fixtures["vertical_plus_articulation"]["articulation_only_point_m"][2]-0.12)>1e-5):
    raise RuntimeError("Full-motion, yaw or preserved-vertical trajectory control failed")
# Actual Blender synthetic two-bone armature controls exercise evaluated pose matrices and
# parent propagation. The fixture is temporary and is never saved or treated as an asset.
control_arm=bpy.data.armatures.new("RootMotionControl_Data")
control_rig=bpy.data.objects.new("RootMotionControl_Rig",control_arm)
bpy.context.collection.objects.link(control_rig)
bpy.context.view_layer.objects.active=control_rig; control_rig.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")
cb_root=control_arm.edit_bones.new("root"); cb_root.head=(0,0,0); cb_root.tail=(0,1,0)
cb_pelvis=control_arm.edit_bones.new("pelvis"); cb_pelvis.head=(0,1,0); cb_pelvis.tail=(0,2,0); cb_pelvis.parent=cb_root; cb_pelvis.use_connect=True
bpy.ops.object.mode_set(mode="OBJECT"); bpy.context.view_layer.update()
cp_root=control_rig.pose.bones["root"]; cp_pelvis=control_rig.pose.bones["pelvis"]
base_root=cp_root.matrix.copy(); base_pelvis=cp_pelvis.matrix.copy()
def control_eval(root_basis=None,pelvis_basis=None):
    cp_root.matrix_basis=root_basis.copy() if root_basis else Matrix.Identity(4)
    cp_pelvis.matrix_basis=pelvis_basis.copy() if pelvis_basis else Matrix.Identity(4)
    bpy.context.view_layer.update()
    root_delta=cp_root.matrix.copy() @ base_root.inverted()
    pelvis_delta=cp_pelvis.matrix.copy() @ base_pelvis.inverted()
    return root_delta,pelvis_delta

def matrix_error(a,b): return max(abs(a[r][c]-b[r][c]) for r in range(4) for c in range(4))
synthetic_controls={}
rd,pd=control_eval()
synthetic_controls["stationary"]={"root_delta_m":list(rd.translation),"root_yaw_rad":rd.to_3x3().to_quaternion().to_euler('XYZ').z,
    "pelvis_identity_error":matrix_error(pd,Matrix.Identity(4))}
rd,pd=control_eval(Matrix.Translation(Vector((0.25,-0.10,0))))
synthetic_controls["translated"]={"root_translation_m":list(rd.translation),"pelvis_full_translation_m":list(pd.translation),
    "isolated_pose_error":matrix_error(horizontal_root_trajectory(rd).inverted() @ pd,Matrix.Identity(4))}
rd,pd=control_eval(Matrix.Rotation(math.radians(30),4,'Z'))
synthetic_controls["rotated"]={"root_yaw_rad":rd.to_3x3().to_quaternion().to_euler('XYZ').z,
    "pelvis_full_yaw_rad":pd.to_3x3().to_quaternion().to_euler('XYZ').z,
    "isolated_pose_error":matrix_error(horizontal_root_trajectory(rd).inverted() @ pd,Matrix.Identity(4))}
root_combo=Matrix.Translation(Vector((0.25,-0.10,0.12))) @ Matrix.Rotation(math.radians(30),4,'Z')
pelvis_art=Matrix.Rotation(math.radians(20),4,'X')
rd,pd=control_eval(root_combo,pelvis_art)
isolated=horizontal_root_trajectory(rd).inverted() @ pd
_,expected_vertical_art=control_eval(Matrix.Translation(Vector((0,0,0.12))),pelvis_art)
vertical_retained=horizontal_root_trajectory(rd).inverted() @ rd
synthetic_controls["vertical_and_articulated"]={"root_vertical_retained_m":vertical_retained.translation.z,
    "pelvis_articulation_retained_error":matrix_error(isolated,expected_vertical_art),
    "articulation_angle_rad":pelvis_art.to_3x3().to_quaternion().angle}
if (synthetic_controls["stationary"]["pelvis_identity_error"]>1e-5 or
    any(synthetic_controls[k]["isolated_pose_error"]>1e-5 for k in ("translated","rotated")) or
    synthetic_controls["vertical_and_articulated"]["pelvis_articulation_retained_error"]>1e-5 or
    abs(synthetic_controls["vertical_and_articulated"]["root_vertical_retained_m"]-0.12)>1e-5):
    raise RuntimeError(f"Evaluated Blender synthetic root-motion control failed: {synthetic_controls}")
bpy.data.objects.remove(control_rig,do_unlink=True); bpy.data.armatures.remove(control_arm)
landmarks={}
for name in ("pelvis","spine_01","spine_02","spine_03","neck_01","clavicle_l","upperarm_l","lowerarm_l","hand_l","index_01_l","index_03_l"):
    if name not in source.data.bones or name not in target.data.bones: continue
    sb=source.data.bones[name]; tb=target.data.bones[name]
    landmarks[name]={"source_head_world":list(source.matrix_world @ sb.head_local),
        "source_tail_world":list(source.matrix_world @ sb.tail_local),
        "target_head_world":list(target.matrix_world @ tb.head_local),
        "target_tail_world":list(target.matrix_world @ tb.tail_local)}
report={"schema":"sunfall.melika.UAL-compatibility-probe.v1",
 "master_sha256":hashlib.sha256(MASTER.read_bytes()).hexdigest(),
 "master_bytes":MASTER.stat().st_size,"ual_revision":"8456155dbae7eb861f553a2341871ccae633c857",
 "ual_archive_path":str(UAL_XZ),"ual_archive_sha256":hashlib.sha256(UAL_XZ.read_bytes()).hexdigest(),
 "ual_fbx_uncompressed_bytes":source_bytes,"ual_fbx_sha256":source_sha,
 "blender":bpy.app.version_string,"source_armature":source.name,
 "source_bone_count":len(source_names),"target_armature":target.name,
 "target_bone_count":len(target_names),"exact_bone_name_overlap_count":len(exact),
 "exact_bone_name_overlap":exact,"normalized_name_suggestions":normalized,
 "normalized_name_coverage_count":len(normalized),"source_rig_height_m":source_height,
 "target_rig_height_m":target_height,"pelvis_to_neck_scale":height_scale,
 "pelvis_anchor_translation_m":list(translation),"anatomical_basis_alignment_rotation":[list(r) for r in rotation],
 "height_normalized_bone_comparison":rest_comparison,"selected_landmark_coordinates":landmarks,
 "side_swapped_mapping_test":{"scale":swap_scale,"rotation":[list(r) for r in swap_rotation],
     "translation_m":list(swap_translation),"mapped_bones":len(side_swapped),"comparisons":side_swapped},
 "surface_centroid_rebuild_ual_test":{"scale":surface_scale,"rotation":[list(r) for r in surface_rotation],
     "translation_m":list(surface_translation),"mapped_bones":len(surface_rebuilt),
     "comparisons":surface_rebuilt,"is_predicted_only_not_saved":True},
 "root_motion_control_fixtures":{"method":"synthetic transform fixtures test world-XY translation/world-up yaw extraction; vertical and non-yaw articulation retained",
     "controls":control_fixtures,"is_production_asset":False},
 "evaluated_armature_root_motion_controls":{"method":"temporary two-bone Blender armature; evaluated pose matrices and parent propagation; no mesh or production asset",
     "controls":synthetic_controls,"is_production_asset":False},
 "temporary_animation_retarget_trials":{"method":"compare global-matrix pose-delta transfer, horizontal-root-trajectory-stripped variant, and per-bone local-channel deltas against surface-centroid duplicate rig",
     "trials":retarget_trials,"is_production_asset":False},
 "imported_actions_count":len(actions),"imported_actions":actions,
 "required_semantic_actions":required,"name_only_candidates_by_semantic":semantic_candidates,
 "direct_compatible":len(exact)==len(source_names),
 "limitations":["no retargeting performed","name candidates are not semantic acceptance",
                "no deformation or pose quality review","no export or runtime budget validation"]}
(OUT/"ual-compatibility.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2),flush=True)
