"""Read-only Blender inspection/render of the CC BY-SA TeraMisc human candidate."""
import json
import os
import bpy
from mathutils import Vector

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SOURCE = os.path.join(ROOT, "assets/sources/tera-human/character.blend")
OUT = os.path.abspath(os.environ.get("SUNFALL_CANDIDATE_OUT", "candidate-screen"))
os.makedirs(OUT, exist_ok=True)
print(f"Opening source with Blender {bpy.app.version_string}: {SOURCE}", flush=True)
bpy.ops.wm.open_mainfile(filepath=SOURCE)
print(f"Opened source; scenes={len(bpy.data.scenes)} objects={len(bpy.data.objects)} actions={len(bpy.data.actions)}", flush=True)

scenes = []
for scene in bpy.data.scenes:
    meshes = [o for o in scene.objects if o.type == "MESH"]
    rigs = [o for o in scene.objects if o.type == "ARMATURE"]
    scenes.append({"name": scene.name, "mesh_objects": len(meshes), "armatures": len(rigs),
                   "vertices": sum(len(o.data.vertices) for o in meshes),
                   "polygons": sum(len(o.data.polygons) for o in meshes),
                   "materials": sorted({m.name for o in meshes for m in o.data.materials if m}),
                   "bones": sorted({b.name for r in rigs for b in r.data.bones})})

scene = max(bpy.data.scenes, key=lambda s: (sum(o.type == "MESH" for o in s.objects), sum(len(o.data.polygons) for o in s.objects if o.type == "MESH")))
mesh_objects = [o for o in scene.objects if o.type == "MESH"]
rigs = [o for o in scene.objects if o.type == "ARMATURE"]
if not mesh_objects:
    raise RuntimeError("candidate .blend contains no mesh scene")

# Derive bounds from evaluated world-space vertex positions, not object names.
points = [o.matrix_world @ v.co for o in mesh_objects for v in o.data.vertices]
minimum = Vector((min(p.x for p in points), min(p.y for p in points), min(p.z for p in points)))
maximum = Vector((max(p.x for p in points), max(p.y for p in points), max(p.z for p in points)))
center = (minimum + maximum) * 0.5
extent = maximum - minimum
maxdim = max(extent.x, extent.y, extent.z, 0.1)

# Temporary inspection camera; source .blend is not saved or mutated.
cam_data = bpy.data.cameras.new("__candidate_inspection_camera")
cam = bpy.data.objects.new("__candidate_inspection_camera", cam_data)
scene.collection.objects.link(cam)
cam.location = center + Vector((maxdim * 0.13, -maxdim * 2.8, maxdim * 0.12))
cam.rotation_euler = (center - cam.location).to_track_quat("-Z", "Y").to_euler()
cam_data.type = "ORTHO"
cam_data.ortho_scale = max(extent.z, extent.x, 0.1) * 1.35
scene.camera = cam
scene.render.engine = "BLENDER_WORKBENCH"
scene.render.resolution_x = 720
scene.render.resolution_y = 720
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.display.shading.light = "STUDIO"
scene.display.shading.color_type = "MATERIAL"
scene.display.shading.show_shadows = True
scene.display.shading.show_cavity = True
scene.display.shading.cavity_type = "BOTH"
scene.render.filepath = os.path.join(OUT, "candidate-human.png")
print(f"Rendering scene={scene.name!r} mesh_objects={len(mesh_objects)} vertices={sum(len(o.data.vertices) for o in mesh_objects)} polygons={sum(len(o.data.polygons) for o in mesh_objects)} bounds={list(extent)}", flush=True)

report = {
    "status": "INSPECTED",
    "blender": bpy.app.version_string,
    "source": os.path.relpath(SOURCE, ROOT),
    "source_sha256": "1e65587e882684dbf9b2327377f84b999a5c4a343cdcf0ea0a660e5fd8d452dc",
    "license": "CC-BY-SA-3.0",
    "scene_count": len(scenes),
    "scenes": scenes,
    "selected_scene": scene.name,
    "bounds_min": list(minimum),
    "bounds_max": list(maximum),
    "dimensions": list(extent),
    "mesh_objects": [o.name for o in mesh_objects],
    "armatures": [{"name": r.name, "bones": len(r.data.bones)} for r in rigs],
    "actions": [{"name": a.name, "frames": list(a.frame_range), "fcurves": len(a.fcurves)} for a in bpy.data.actions],
    "image": os.path.basename(scene.render.filepath),
    "limitation": "Screening render only; no heroine-quality or animation-semantic approval implied.",
}
report_path = os.path.join(OUT, "candidate-screen.json")
with open(report_path, "w") as f:
    json.dump(report, f, indent=2)
print(json.dumps(report, indent=2), flush=True)
print("Starting read-only preview render", flush=True)
try:
    bpy.ops.render.render(write_still=True, scene=scene.name)
    report["render_status"] = "PASS"
except Exception as exc:
    report["render_status"] = "FAIL"
    report["render_error"] = repr(exc)
    with open(report_path, "w") as f:
        json.dump(report, f, indent=2)
    raise
report["status"] = "PASS"
with open(report_path, "w") as f:
    json.dump(report, f, indent=2)
print("Preview render completed", flush=True)
