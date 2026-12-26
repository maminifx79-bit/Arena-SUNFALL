#!/usr/bin/env python3
"""Inventory UAL animation compatibility against the retrieved editable Melika rig.

This is a compatibility screen, not semantic animation acceptance or a retargeted deliverable.
"""
import hashlib
import json
import lzma
import os
import re
from pathlib import Path

import bpy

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
source_pelvis=source.data.bones.get("pelvis"); target_pelvis=target.data.bones.get("pelvis")
source_upper=source.data.bones.get("neck_01"); target_upper=target.data.bones.get("neck_01")
if not all((source_pelvis,target_pelvis,source_upper,target_upper)):
    raise RuntimeError("Need pelvis/neck_01 landmarks on both rigs for scale/translation alignment")
source_pelvis_point=source.matrix_world @ source_pelvis.head_local
target_pelvis_point=target.matrix_world @ target_pelvis.head_local
source_upper_point=source.matrix_world @ source_upper.head_local
target_upper_point=target.matrix_world @ target_upper.head_local
height_scale=(target_upper_point-target_pelvis_point).length/max((source_upper_point-source_pelvis_point).length,1e-9)
translation=target_pelvis_point-source_pelvis_point*height_scale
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
        "head_error_after_pelvis_neck_alignment_m":(th-(sh*height_scale+translation)).length,
        "direction_dot":float(sd.dot(td))})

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
 "pelvis_anchor_translation_m":list(translation),
 "height_normalized_bone_comparison":rest_comparison,
 "imported_actions_count":len(actions),"imported_actions":actions,
 "required_semantic_actions":required,"name_only_candidates_by_semantic":semantic_candidates,
 "direct_compatible":len(exact)==len(source_names),
 "limitations":["no retargeting performed","name candidates are not semantic acceptance",
                "no deformation or pose quality review","no export or runtime budget validation"]}
(OUT/"ual-compatibility.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2),flush=True)
