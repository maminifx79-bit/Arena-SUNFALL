#!/usr/bin/env python3
"""Import the pinned CC0 MPFB base into an editable Blender master and measure source geometry.

This is a source/authoring baseline only. It does not claim heroine qualification or visual approval.
"""
import hashlib
import json
import os
from pathlib import Path

import bpy

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "assets/sources/mpfb2-base/base.obj"
OUT = Path(os.environ.get("SUNFALL_MPFB_OUT", "/tmp/sunfall-mpfb-screen"))
OUT.mkdir(parents=True, exist_ok=True)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
for mesh in list(bpy.data.meshes):
    if mesh.users == 0:
        bpy.data.meshes.remove(mesh)

# Preserve the source coordinate frame; Blender OBJ import performs its documented Y-up/Z-up conversion.
bpy.ops.wm.obj_import(filepath=str(SOURCE))
meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
if not meshes:
    raise RuntimeError("OBJ import produced no mesh objects")

# Keep only authored base body and graphical helper groups; exclude disconnected joint markers.
for ob in meshes:
    if ob.name.lower().startswith("joint-") or "joint-" in ob.name.lower():
        ob.hide_render = True
        ob.hide_set(True)

bpy.context.view_layer.update()
verts = sum(len(o.data.vertices) for o in meshes if not o.hide_get())
faces = sum(len(o.data.polygons) for o in meshes if not o.hide_get())
tris = sum(sum(max(0, len(p.vertices) - 2) for p in o.data.polygons) for o in meshes if not o.hide_get())
uv_layers = {o.name: (len(o.data.uv_layers.active.data) if o.data.uv_layers.active else 0)
             for o in meshes if not o.hide_get()}
materials = sorted({m.name for o in meshes if not o.hide_get() for m in o.data.materials if m})
coords = [o.matrix_world @ v.co for o in meshes if not o.hide_get() for v in o.data.vertices]
mins = [min(v[i] for v in coords) for i in range(3)]
maxs = [max(v[i] for v in coords) for i in range(3)]
source_bytes = SOURCE.stat().st_size
source_sha = hashlib.sha256(SOURCE.read_bytes()).hexdigest()

# Save an editable imported master as a real W4 authoring checkpoint, not a runtime/heroine deliverable.
blend_path = OUT / "mpfb-base-import.blend"
bpy.ops.wm.save_as_mainfile(filepath=str(blend_path), compress=True)
report = {
    "schema": "sunfall.mpfb-source-import.v1",
    "status": "SOURCE_IMPORTED_EDITABLE_MASTER",
    "source_path": "assets/sources/mpfb2-base/base.obj",
    "source_bytes": source_bytes,
    "source_sha256": source_sha,
    "blender": bpy.app.version_string,
    "mesh_objects": len([o for o in meshes if not o.hide_get()]),
    "vertices": verts,
    "polygons": faces,
    "triangles_fan_estimate": tris,
    "uv_layer_entries_by_object": uv_layers,
    "material_names": materials,
    "bounds_min": mins,
    "bounds_max": maxs,
    "editable_master": {"path": blend_path.name, "bytes": blend_path.stat().st_size,
                         "sha256": hashlib.sha256(blend_path.read_bytes()).hexdigest()},
    "limitations": ["unrigged", "untextured authored heroine not created", "no clips", "no quality or owner approval claim"],
}
(OUT / "mpfb-source-screen.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
