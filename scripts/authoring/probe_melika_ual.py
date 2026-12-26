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
aliases={"light1":("sword_attack",),"light2":("attack",),"light3":("attack",),
         "heavy":("heavy", "power_attack"),"fall":("jump_loop", "fall"),
         "land":("jump_land",),"dodge":("dodge", "roll"),"parry":("parry",),
         "skill1":("spell", "cast"),"skill2":("spell", "cast"),"skill3":("spell", "cast"),
         "switch":("switch",),"heal":("heal",),"stagger":("stagger",),"block":("block",)}
def candidate_tokens(name, semantic):
    n=name.lower().replace(" ","_")
    tokens=aliases.get(semantic,(semantic,))
    if semantic in ("idle","walk","run","sprint","jump","hit","death","interact"):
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
 "imported_actions_count":len(actions),"imported_actions":actions,
 "required_semantic_actions":required,"name_only_candidates_by_semantic":semantic_candidates,
 "direct_compatible":len(exact)==len(source_names),
 "limitations":["no retargeting performed","name candidates are not semantic acceptance",
                "no deformation or pose quality review","no export or runtime budget validation"]}
(OUT/"ual-compatibility.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2),flush=True)
