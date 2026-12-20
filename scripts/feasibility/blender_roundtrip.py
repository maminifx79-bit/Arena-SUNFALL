"""Blender 4.5 LTS feasibility probe: import, edit, export, reopen, inspect."""
import json
import os
import sys
import bpy

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SOURCE = os.path.join(ROOT, "assets/sources/cesium-man/CesiumMan.glb")
OUT = os.path.abspath(os.environ.get("SUNFALL_PROBE_OUT", "feasibility-output"))
os.makedirs(OUT, exist_ok=True)
EDITED = os.path.join(OUT, "cesium-man-edited.glb")
MASTER = os.path.join(OUT, "cesium-man-edited.blend")

# Start from a clean scene and import the licensed real GLB source.
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=SOURCE)
source_meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
source_armatures = [o for o in bpy.context.scene.objects if o.type == "ARMATURE"]
source_animations = sum(len(a.animation_data.action.fcurves) if a.animation_data and a.animation_data.action else 0 for a in source_armatures)
if not source_meshes or not source_armatures:
    raise RuntimeError(f"source import lacks mesh/armature: {len(source_meshes)} / {len(source_armatures)}")

# Meaningful non-destructive material authoring: make an existing clothing/armor
# material more matte and warmer; preserve all source meshes, skinning and actions.
changed = []
for obj in source_meshes:
    for mat in obj.data.materials:
        if mat and mat.use_nodes:
            principled = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
            if principled:
                rough = principled.inputs.get("Roughness")
                if rough:
                    rough.default_value = min(0.9, max(0.35, rough.default_value + 0.18))
                base = principled.inputs.get("Base Color")
                if base:
                    c = base.default_value
                    base.default_value = (min(c[0] * 1.12, 1), min(c[1] * 0.94, 1), min(c[2] * 0.82, 1), c[3])
                changed.append(mat.name)
                break
    if changed:
        break
if not changed:
    raise RuntimeError("No shader material available to author")

# Add an authored, shaped collar plate and bind it to the imported rig so the
# exported result proves actual geometry/material/rig integration, not metadata edits.
arm = source_armatures[0]
mesh = bpy.data.meshes.new("SUNFALL_P0_CollarMesh")
verts = [(-0.16, -0.05, 0.02), (0.16, -0.05, 0.02), (0.12, 0.02, 0.11), (-0.12, 0.02, 0.11),
         (-0.16, 0.05, 0.02), (0.16, 0.05, 0.02), (0.12, 0.04, 0.11), (-0.12, 0.04, 0.11)]
faces = [(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
mesh.from_pydata(verts, [], faces)
mesh.update()
collar = bpy.data.objects.new("SUNFALL_P0_Authored_Collar", mesh)
bpy.context.collection.objects.link(collar)
collar.location = (0, 0, 0)
collar.parent = arm
collar.parent_type = "ARMATURE"
vg = collar.vertex_groups.new(name=arm.data.bones[0].name)
vg.add(list(range(len(verts))), 1.0, "REPLACE")
mod = collar.modifiers.new("Rig Deform", "ARMATURE")
mod.object = arm
mat = bpy.data.materials.new("SUNFALL_P0_Warm_Matte_Enamel")
mat.diffuse_color = (0.42, 0.16, 0.055, 1)
mat.use_nodes = True
p = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
p.inputs["Base Color"].default_value = mat.diffuse_color
p.inputs["Metallic"].default_value = 0.45
p.inputs["Roughness"].default_value = 0.32
collar.data.materials.append(mat)

bpy.ops.wm.save_as_mainfile(filepath=MASTER)
bpy.ops.export_scene.gltf(filepath=EDITED, export_format="GLB", use_selection=False)

# Reopen exported GLB in a clean Blender scene and validate actual content.
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=EDITED)
meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
rigs = [o for o in bpy.context.scene.objects if o.type == "ARMATURE"]
collars = [o for o in meshes if o.name.startswith("SUNFALL_P0_Authored_Collar")]
if not collars or not rigs:
    raise RuntimeError("reopened GLB missing authored geometry or armature")
if not any(o.parent and o.parent.type == "ARMATURE" for o in collars):
    raise RuntimeError("reopened authored geometry not attached to armature")
report = {
    "status": "PASS",
    "blender": bpy.app.version_string,
    "source": os.path.relpath(SOURCE, ROOT),
    "source_meshes": len(source_meshes),
    "source_armatures": len(source_armatures),
    "source_action_fcurves": source_animations,
    "modified_source_material": changed[0],
    "reopened_meshes": len(meshes),
    "reopened_armatures": len(rigs),
    "authored_geometry": [o.name for o in collars],
    "edited_glb": os.path.basename(EDITED),
    "editable_master": os.path.basename(MASTER),
}
with open(os.path.join(OUT, "blender-verification.json"), "w") as f:
    json.dump(report, f, indent=2)
print(json.dumps(report, indent=2))
