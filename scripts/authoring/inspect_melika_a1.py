#!/usr/bin/env python3
"""Read-only visual/structural inspection of an existing A1 .blend; no source regeneration."""
import bpy, json, math, os, hashlib
from pathlib import Path
from mathutils import Vector
src=Path(os.environ['MELIKA_BLEND']).resolve(); out=Path(os.environ.get('MELIKA_INSPECT_OUT','reports/authoring/melika/review')).resolve();out.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(src)); bpy.context.view_layer.update()
body=bpy.data.objects.get('Melika_Base'); rig=bpy.data.objects.get('Melika_Rig')
if not body or not rig: raise RuntimeError('Expected Melika_Base and Melika_Rig')
dg=bpy.context.evaluated_depsgraph_get(); ev=body.evaluated_get(dg); me=ev.to_mesh()
coords=[body.matrix_world @ v.co for v in body.data.vertices]; bounds=[[min(p[i] for p in coords),max(p[i] for p in coords)] for i in range(3)]
tri=lambda polys: sum(max(0,len(p.vertices)-2) for p in polys)
uv=body.data.uv_layers.active; uv_nonzero=0; uv_degenerate=0
if uv:
  for p in body.data.polygons:
    pts=[uv.data[li].uv for li in p.loop_indices]
    area=abs(sum(pts[i].x*pts[(i+1)%len(pts)].y-pts[(i+1)%len(pts)].x*pts[i].y for i in range(len(pts)))/2) if len(pts)>=3 else 0
    if area>1e-10: uv_nonzero+=max(0,len(p.vertices)-2)
    else: uv_degenerate+=max(0,len(p.vertices)-2)
matinfo=[]
for m in body.data.materials:
  if not m: continue
  textures=[n.image.name for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image] if m.use_nodes else []
  matinfo.append({'name':m.name,'node_based':m.use_nodes,'image_textures':textures})
weighted=blended=unweighted=0
for v in body.data.vertices:
  ws=[g.weight for g in v.groups if g.weight>1e-6 and g.group<len(body.vertex_groups)]
  if not ws: unweighted+=1
  else:
    weighted+=1
    if len(ws)>=2: blended+=1
report={'schema':'sunfall.melika.A1-review.v1','input':str(src),'input_bytes':src.stat().st_size,'input_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'blender':bpy.app.version_string,'body_vertices':len(body.data.vertices),'body_polygons':len(body.data.polygons),'body_base_fan_triangles':tri(body.data.polygons),'evaluated_vertices':len(me.vertices),'evaluated_polygons':len(me.polygons),'evaluated_fan_triangles':tri(me.polygons),'bounds_xyz_m':bounds,'height_m':bounds[2][1]-bounds[2][0],'body_material_slots':len(body.data.materials),'materials':matinfo,'uv_layer_count':len(body.data.uv_layers),'active_uv':uv.name if uv else None,'uv_nonzero_source_triangle_fraction':uv_nonzero/max(1,tri(body.data.polygons)),'uv_degenerate_triangles':uv_degenerate,'weighted_vertex_fraction':weighted/max(1,len(body.data.vertices)),'blended_vertex_fraction':blended/max(1,len(body.data.vertices)),'unweighted_vertex_fraction':unweighted/max(1,len(body.data.vertices)),'bone_count':len(rig.data.bones),'pose_action':rig.animation_data.action.name if rig.animation_data and rig.animation_data.action else None,'actions':[a.name for a in bpy.data.actions],'armature_modifiers':[{'name':m.name,'enabled_viewport':m.show_viewport,'enabled_render':m.show_render} for m in body.modifiers if m.type=='ARMATURE'],'other_modifiers':[{'name':m.name,'type':m.type,'ratio':getattr(m,'ratio',None),'enabled_viewport':m.show_viewport,'enabled_render':m.show_render} for m in body.modifiers if m.type!='ARMATURE'],'exported_character_glb_present':False,'qualification_note':'A1 base only; no authored hair/scarf/clothing/equipment/action set or visual approval.'}
ev.to_mesh_clear()
# Make neutral studio preview of actual evaluated mesh, without altering the master.
scene=bpy.context.scene; scene.render.engine='CYCLES'; scene.cycles.samples=12
scene.render.resolution_x=900;scene.render.resolution_y=900;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.render.film_transparent=False
scene.view_settings.view_transform='AgX'
mat=bpy.data.materials.new('TEMP neutral studio preview');mat.diffuse_color=(0.42,0.24,0.18,1);mat.use_nodes=True;mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(0.42,0.24,0.18,1);mat.node_tree.nodes.get('Principled BSDF').inputs['Roughness'].default_value=.55
preview=body.copy();preview.data=body.data.copy();preview.name='TEMP review body';scene.collection.objects.link(preview); preview.data.materials.clear();preview.data.materials.append(mat); body.hide_render=True
mask_test=preview.modifiers.new('TEMP_MPFB_MaskHelpers_Test','MASK')
mask_test.vertex_group='body'
# Render front and side with three-point studio lighting; axis front is +Y in this source setup unless report suggests otherwise.
center=Vector(tuple((b[0]+b[1])/2 for b in bounds)); height=bounds[2][1]-bounds[2][0]
scenarios=[('front',(0,-4.6,0.1),'normal',None,None),('side',(4.6,0,0.1),'normal',None,None),('back',(0,4.6,0.1),'normal',None,None),('front_no_decimation',(0,-4.6,0.1),'no_dec',None,None),('front_no_armature',(0,-4.6,0.1),'no_arm',None,None),('front_raw_mesh',(0,-4.6,0.1),'raw',None,None),('front_decimate_065_inverted',(0,-4.6,0.1),'normal',0.65,True),('front_decimate_050_inverted',(0,-4.6,0.1),'normal',0.50,True),('front_decimate_065_normal',(0,-4.6,0.1),'normal',0.65,False),('front_decimate_050_normal',(0,-4.6,0.1),'normal',0.50,False),('front_decimate_060_normal',(0,-4.6,0.1),'normal',0.60,False),('front_mask_helpers',(0,-4.6,0.1),'mask',None,None)]
scenario_metrics=[]
for name,offset,variant,test_ratio,test_invert in scenarios:
  for modifier in preview.modifiers:
    if modifier.type=='DECIMATE':
      modifier.show_render=variant not in ('no_dec','raw')
      if test_ratio is not None: modifier.ratio=test_ratio; modifier.invert_vertex_group=test_invert
    if modifier.type=='ARMATURE': modifier.show_render=variant not in ('no_arm','raw')
    if modifier==mask_test: modifier.show_render=variant=='mask'
  bpy.context.view_layer.update()
  if test_ratio is not None or variant=='mask':
    test_obj=preview.evaluated_get(bpy.context.evaluated_depsgraph_get()); test_mesh=test_obj.to_mesh()
    scenario_metrics.append({'scenario':name,'requested_ratio':test_ratio,'invert_vertex_group':test_invert,'evaluated_triangles':tri(test_mesh.polygons),'evaluated_vertices':len(test_mesh.vertices)})
    test_obj.to_mesh_clear()
  camd=bpy.data.cameras.new('TEMP camera '+name); cam=bpy.data.objects.new('TEMP camera '+name,camd);scene.collection.objects.link(cam);cam.location=center+Vector(offset);cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();camd.type='ORTHO';camd.ortho_scale=height*1.25;scene.camera=cam
  for j,(off,power,size) in enumerate([((-2,-2,2.5),750,3),((2,-1,0.5),420,2),((0,2,1.5),900,2.5)]):
    ld=bpy.data.lights.new(f'TEMP {name} studio {j}','AREA');lo=bpy.data.objects.new(ld.name,ld);scene.collection.objects.link(lo);lo.location=center+Vector(off);ld.energy=power;ld.shape='DISK';ld.size=size;lo.rotation_euler=(center-lo.location).to_track_quat('-Z','Y').to_euler()
  scene.render.filepath=str(out/f'{name}.png');bpy.ops.render.render(write_still=True)
  for obj in [cam]+[o for o in scene.objects if o.name.startswith('TEMP '+name+' studio')]:bpy.data.objects.remove(obj,do_unlink=True)
report['renders']=[name+'.png' for name,_,_,_,_ in scenarios];report['decimation_scenarios']=scenario_metrics;(out/'inspection.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
