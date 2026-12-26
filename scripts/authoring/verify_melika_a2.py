#!/usr/bin/env python3
"""Independent structural readback for the provisional A2 Blender master and GLB."""
import bpy, os, json, struct
from pathlib import Path
from mathutils import Vector

out=Path(os.environ['SUNFALL_MELIKA_A2_OUT']).resolve()
blend=out/'melika-tier3-provisional.blend'; glb=out/'melika-tier3-provisional.glb'
if not blend.is_file() or not glb.is_file(): raise RuntimeError('A2 master/export missing')
bpy.ops.wm.open_mainfile(filepath=str(blend));bpy.context.view_layer.update()
expected=['Melika_Base','Melika_Rig','Melika_EmberScarf','Melika_SweptBangs','Melika_AsymSideLock','Melika_FaceFrame_L','Melika_FaceFrame_R','Melika_CrownSweep_A','Melika_CrownSweep_B','Melika_CrownSweep_C','Melika_CrownSweep_D','Melika_Cuirass','Melika_BackHarness','Melika_Pauldron_L','Melika_Pauldron_R','Melika_ThighGuards','Melika_ShinGuards','Melika_LeatherBelt','Melika_Falchion_L','Melika_Grip_L','Melika_Falchion_R','Melika_Grip_R']
missing=[n for n in expected if bpy.data.objects.get(n) is None]
if missing: raise RuntimeError('Saved scene missing authored objects: '+repr(missing))
rig=bpy.data.objects['Melika_Rig']; body=bpy.data.objects['Melika_Base']
if len(rig.data.bones)<40: raise RuntimeError('Saved rig joint count below hero minimum')
for name in ['Melika_Base','Melika_EmberScarf','Melika_SweptBangs','Melika_AsymSideLock','Melika_FaceFrame_L','Melika_FaceFrame_R','Melika_CrownSweep_A','Melika_CrownSweep_B','Melika_CrownSweep_C','Melika_CrownSweep_D','Melika_Cuirass','Melika_BackHarness','Melika_Pauldron_L','Melika_Pauldron_R','Melika_ThighGuards','Melika_ShinGuards','Melika_LeatherBelt','Melika_Falchion_L','Melika_Grip_L','Melika_Falchion_R','Melika_Grip_R']:
    obj=bpy.data.objects[name]
    if obj.type=='MESH' and not any(m.type=='ARMATURE' and m.object==rig for m in obj.modifiers):
        if obj.name not in ('Melika_Falchion_L','Melika_Falchion_R') or obj.parent!=rig:
            raise RuntimeError(f'{name} is not bound to the saved rig')
    if obj.type=='MESH' and not obj.data.vertices: raise RuntimeError(f'{name} has empty mesh')
# Material-bearing image textures and export contents are inspected independently of the authoring report.
material_names=sorted({m.name for obj in bpy.data.objects if obj.name in expected and obj.type=='MESH' for m in obj.data.materials if m})
pauldrons={}
for name in ['Melika_Pauldron_L','Melika_Pauldron_R']:
    obj=bpy.data.objects[name]
    coords=[obj.matrix_world @ v.co for v in obj.data.vertices]
    if not coords: raise RuntimeError(name+' has no selected surface faces')
    pauldrons[name]={'vertex_count':len(coords),'center_x_m':sum(v.x for v in coords)/len(coords)}
if not (pauldrons['Melika_Pauldron_L']['center_x_m'] < 0 < pauldrons['Melika_Pauldron_R']['center_x_m']):
    raise RuntimeError('Left/right pauldron meshes do not occupy opposite X sides: '+repr(pauldrons))
raw=glb.read_bytes()
if len(raw)<20: raise RuntimeError('GLB is truncated')
magic,version,total=struct.unpack_from('<4sII',raw,0)
if magic!=b'glTF' or version!=2 or total!=len(raw): raise RuntimeError('Invalid GLB header/length')
chunk_len,chunk_type=struct.unpack_from('<I4s',raw,12)
if chunk_type!=b'JSON': raise RuntimeError('GLB JSON chunk missing')
gltf=json.loads(raw[20:20+chunk_len].decode('utf-8'))
if not gltf.get('skins'): raise RuntimeError('Exported GLB has no skin')
if len(gltf.get('materials',[]))<1: raise RuntimeError('Exported GLB has no materials')
# A2 is intentionally composition-only; semantic actions belong to the later animation stage.
report={'schema':'sunfall.melika.A2-readback.v1','blend_reopened':True,'blend_bytes':blend.stat().st_size,'glb_bytes':len(raw),'glb_mesh_count':len(gltf.get('meshes',[])),'glb_skin_count':len(gltf.get('skins',[])),'glb_material_count':len(gltf.get('materials',[])),'glb_animation_count':len(gltf.get('animations',[])),'glb_joint_count':sum(len(s.get('joints',[])) for s in gltf['skins']),'scene_object_count':len(expected),'actions_in_reopened_blend':len(bpy.data.actions),'material_names':material_names,'pauldron_side_check':pauldrons,'weapon_parent_bones':{n:bpy.data.objects[n].parent_bone for n in ['Melika_Falchion_L','Melika_Falchion_R']},'status':'structural readback only; does not establish visual quality, contribution, deformation safety, runtime behavior, or approval'}
(out/'a2-readback.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
