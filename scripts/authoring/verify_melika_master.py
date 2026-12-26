#!/usr/bin/env python3
"""Read back the preserved A1 Blender master and verify usable editable structure."""
import hashlib
import json
import math
import os
import sys
from pathlib import Path

import bpy

master = Path(os.environ["SUNFALL_MELIKA_MASTER"]).resolve()
out = Path(os.environ["SUNFALL_MELIKA_VERIFY_OUT"]).resolve()
out.mkdir(parents=True, exist_ok=True)
sha = hashlib.sha256(master.read_bytes()).hexdigest()
bpy.ops.wm.open_mainfile(filepath=str(master))
bpy.context.view_layer.update()
body = bpy.data.objects.get("Melika_Base")
rig = bpy.data.objects.get("Melika_Rig")
if body is None or body.type != "MESH":
    raise RuntimeError("A1 master readback is missing mesh object Melika_Base")
if rig is None or rig.type != "ARMATURE":
    raise RuntimeError("A1 master readback is missing armature object Melika_Rig")
if not any(m.type == "ARMATURE" and m.object == rig for m in body.modifiers):
    raise RuntimeError("A1 master body is not bound to the expected armature")
if not any(m.type == "DECIMATE" and m.name == "A1_BodyBudget_Decimate" for m in body.modifiers):
    raise RuntimeError("A1 editable master lacks its recorded live decimation modifier")
if len(rig.data.bones) < 40:
    raise RuntimeError(f"A1 readback rig has only {len(rig.data.bones)} bones")
coords = [body.matrix_world @ v.co for v in body.data.vertices]
if not coords or not all(math.isfinite(float(c)) for p in coords for c in p):
    raise RuntimeError("A1 readback mesh has missing or non-finite coordinates")
height = max(p.z for p in coords) - min(p.z for p in coords)
report = {
    "schema": "sunfall.melika.A1-readback.v1",
    "master_path": str(master), "master_bytes": master.stat().st_size, "master_sha256": sha,
    "blender": bpy.app.version_string, "body_object": body.name,
    "source_vertices": len(body.data.vertices), "source_polygons": len(body.data.polygons),
    "source_fan_triangles": sum(max(0, len(p.vertices)-2) for p in body.data.polygons),
    "rig_object": rig.name, "bones": len(rig.data.bones),
    "armature_modifier_bound": True, "live_decimate_modifier": True,
    "vertex_groups": len(body.vertex_groups), "materials": len(body.data.materials),
    "height_m": height, "ground_z_m": min(p.z for p in coords),
    "editable_blend_reopened": True,
}
(out / "master-readback.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2), flush=True)
# Avoid a slow native Blender teardown after the readback file is fsync'd.
sys.stdout.flush()
os._exit(0)
