"""Read-only Blender inspect/export for the CC BY-SA TeraMisc human candidate."""
import hashlib
import json
import os
import bpy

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
    scenes.append({
        "name": scene.name,
        "mesh_objects": len(meshes),
        "armatures": len(rigs),
        "vertices": sum(len(o.data.vertices) for o in meshes),
        "polygons": sum(len(o.data.polygons) for o in meshes),
        "materials": sorted({m.name for o in meshes for m in o.data.materials if m}),
        "bones": sorted({b.name for r in rigs for b in r.data.bones}),
    })

scene = max(bpy.data.scenes, key=lambda s: (sum(o.type == "MESH" for o in s.objects), sum(len(o.data.polygons) for o in s.objects if o.type == "MESH")))
mesh_objects = [o for o in scene.objects if o.type == "MESH"]
rigs = [o for o in scene.objects if o.type == "ARMATURE"]
if not mesh_objects:
    raise RuntimeError("candidate .blend contains no mesh scene")
active_scene = bpy.context.scene
if bpy.context.window is not None:
    bpy.context.window.scene = scene
elif active_scene != scene:
    raise RuntimeError(f"headless context scene {active_scene.name!r} differs from selected scene {scene.name!r}")

candidate_glb = os.path.join(OUT, "candidate-human.glb")
print(f"Exporting screening derivative from scene {scene.name!r}", flush=True)
bpy.ops.export_scene.gltf(filepath=candidate_glb, export_format="GLB", export_scenes=False)
if not os.path.isfile(candidate_glb) or os.path.getsize(candidate_glb) == 0:
    raise RuntimeError("Blender export did not produce a GLB")
with open(candidate_glb, "rb") as f:
    candidate_sha = hashlib.sha256(f.read()).hexdigest()

report = {
    "status": "EXPORTED_FOR_BROWSER_REVIEW",
    "blender": bpy.app.version_string,
    "source": os.path.relpath(SOURCE, ROOT),
    "source_sha256": "1e65587e882684dbf9b2327377f84b999a5c4a343cdcf0ea0a660e5fd8d452dc",
    "license": "CC-BY-SA-3.0",
    "scene_count": len(scenes),
    "scenes": scenes,
    "selected_scene": scene.name,
    "mesh_objects": [o.name for o in mesh_objects],
    "armatures": [{"name": r.name, "bones": len(r.data.bones)} for r in rigs],
    "actions": [{"name": a.name, "frames": list(a.frame_range), "fcurves": len(a.fcurves)} for a in bpy.data.actions],
    "screening_glb": os.path.basename(candidate_glb),
    "screening_glb_bytes": os.path.getsize(candidate_glb),
    "screening_glb_sha256": candidate_sha,
    "limitation": "Unmodified source export for screening only; not authored or heroine-qualified.",
}
with open(os.path.join(OUT, "candidate-screen.json"), "w") as f:
    json.dump(report, f, indent=2)
print(json.dumps(report, indent=2), flush=True)
