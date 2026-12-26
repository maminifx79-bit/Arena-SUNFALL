#!/usr/bin/env python3
"""A2 provisional authored Melika dress/hair/equipment over the preserved A1 source master.

No MPFB generation occurs here. Every output carries the A1 source identity; this is a
recoverable authoring checkpoint, not final visual or acceptance evidence.
"""
import bpy, os, json, math, hashlib, random
from pathlib import Path
from mathutils import Vector, Matrix
from math import sin, cos, pi

src=Path(os.environ['SUNFALL_MELIKA_MASTER']).resolve(); out=Path(os.environ.get('SUNFALL_MELIKA_A2_OUT','/tmp/melika-a2')).resolve();out.mkdir(parents=True,exist_ok=True)
expected=os.environ.get('SUNFALL_MELIKA_MASTER_SHA256')
source_sha=hashlib.sha256(src.read_bytes()).hexdigest()
if expected and expected!=source_sha: raise RuntimeError('A1 master hash mismatch; refusing to author from unexpected revision')
bpy.ops.wm.open_mainfile(filepath=str(src)); bpy.context.view_layer.update()
body=bpy.data.objects.get('Melika_Base'); rig=bpy.data.objects.get('Melika_Rig')
if not body or not rig: raise RuntimeError('A2 requires the preserved A1 body and armature')
if body.vertex_groups.get('body') is None: raise RuntimeError('A2 requires MPFB body mask group for source-surface work')
body_group=body.vertex_groups['body'].index
body_weights=[]
for v in body.data.vertices:
    body_weights.append(max((g.weight for g in v.groups if g.group==body_group),default=0.0))
# Stable sample to the real pre-edit source mesh only; all authored additions are separate objects.
source_id=hashlib.sha256((source_sha+'\n'+src.name).encode()).hexdigest()

def make_image(name,base,kind,res=512):
    im=bpy.data.images.new(name,width=res,height=res,alpha=False,float_buffer=False)
    pix=[]
    for y in range(res):
      v=y/res
      for x in range(res):
        u=x/res
        grain=sin(2*pi*(x*0.071+y*0.029))+0.45*sin(2*pi*(x*0.19-y*0.13))
        seam=(x%64<2 or y%64<2)
        if kind=='leather':
          diamond=abs(((x+y)%48)-24)<2 or abs(((x-y)%48)-24)<2
          worn=min(x%64,y%64,63-x%64,63-y%64)<3
          factor=0.92+0.035*grain+(0.09 if diamond else 0)-(0.16 if seam else 0)-(0.11 if worn else 0)
        elif kind=='steel':
          etch=(abs((x-2*y)%96-48)<2 or abs((x+3*y)%128-64)<2)
          factor=0.94+0.025*grain+(0.08 if etch else 0)-(0.08 if seam else 0)
        elif kind=='cloth':
          weave=(x%4==0 or y%4==0)
          border=(y%128<5 or y%128>122)
          factor=0.90+0.04*grain-(0.12 if weave else 0)+(0.19 if border else 0)
        elif kind=='skin':
          freckle=((x*17+y*31)%997)<3
          cheek=(0.045 if 0.36<u<0.64 and 0.55<v<0.76 else 0)
          factor=0.98+0.018*grain+cheek-(0.07 if freckle else 0)
        else: factor=1.0
        pix.extend([max(0,min(1,c*factor)) for c in base]+[1.0])
    im.pixels.foreach_set(pix); im.pack(); im.filepath_raw=str(out/f'{name}.png'); im.file_format='PNG'; im.save(); return im

def pbr_material(name,base,kind,metal,rough):
    tex=make_image(name+'_BaseColor',base,kind)
    mat=bpy.data.materials.new(name); mat.use_nodes=True
    nodes=mat.node_tree.nodes; links=mat.node_tree.links; bs=nodes.get('Principled BSDF')
    bs.inputs['Metallic'].default_value=metal; bs.inputs['Roughness'].default_value=rough
    if name in ('Melika_Dark_Hair','Melika_Charcoal_Leather') and 'Specular IOR Level' in bs.inputs:
      bs.inputs['Specular IOR Level'].default_value=0.16
    img=nodes.new('ShaderNodeTexImage'); img.image=tex; img.label='Hand-authored patterned base color'; links.new(img.outputs['Color'],bs.inputs['Base Color'])
    return mat

skin=pbr_material('Melika_Skin_WarmPBR',(0.46,0.245,0.18),'skin',0.0,0.52)
leather=pbr_material('Melika_Charcoal_Leather',(0.055,0.038,0.035),'leather',0.0,0.48)
steel=pbr_material('Melika_Blackened_Steel',(0.19,0.22,0.24),'steel',0.78,0.31)
cloth=pbr_material('Melika_Ember_Scarf',(0.42,0.018,0.012),'cloth',0.0,0.66)
gold=pbr_material('Melika_Aged_Bronze',(0.36,0.19,0.055),'steel',0.72,0.34)
hairmat=pbr_material('Melika_Dark_Hair',(0.018,0.010,0.008),'leather',0.0,0.88)
hair_bs=hairmat.node_tree.nodes.get('Principled BSDF')
for link in list(hairmat.node_tree.links):
    if link.to_node==hair_bs and link.to_socket.name=='Base Color': hairmat.node_tree.links.remove(link)
hair_bs.inputs['Base Color'].default_value=(0.003,0.0015,0.001,1.0)
if 'Specular IOR Level' in hair_bs.inputs: hair_bs.inputs['Specular IOR Level'].default_value=0.015
# Directional fine waves provide strand-like surface variation rather than a flat dark shell.
wave=hairmat.node_tree.nodes.new('ShaderNodeTexWave');wave.wave_type='BANDS';wave.bands_direction='X';wave.inputs['Scale'].default_value=48;wave.inputs['Distortion'].default_value=2.2
ramp=hairmat.node_tree.nodes.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].color=(0.003,0.001,0.001,1);ramp.color_ramp.elements[1].color=(0.018,0.007,0.004,1)
hairmat.node_tree.links.new(wave.outputs['Color'],ramp.inputs['Fac']);hairmat.node_tree.links.new(ramp.outputs['Color'],hair_bs.inputs['Base Color'])
hair_bump=hairmat.node_tree.nodes.new('ShaderNodeBump');hair_bump.inputs['Strength'].default_value=.16;hair_bump.inputs['Distance'].default_value=.0012
hairmat.node_tree.links.new(wave.outputs['Color'],hair_bump.inputs['Height']);hairmat.node_tree.links.new(hair_bump.outputs['Normal'],hair_bs.inputs['Normal'])
blade_mat=pbr_material('Melika_Forged_Edge',(0.48,0.55,0.60),'steel',0.88,0.22)
# Replace placeholder flat skin with a mapped warm texture; no final look approval implied.
body.data.materials.clear(); body.data.materials.append(skin)

# Build fitted armor panels directly from original body surface polygons. Preserve exact source
# vertex weights and UVs, then add small normal offset and a real solidified shell.
source_mesh=body.data; uvsrc=source_mesh.uv_layers.active
if uvsrc is None: raise RuntimeError('A1 source UV layer missing')
def panel_pred(kind,c,n):
    x,y,z=c
    if kind=='cuirass_front': return 1.00<z<1.39 and abs(x)<0.225 and y<-.055 and n.y<-.18
    if kind=='cuirass_back': return 1.00<z<1.39 and abs(x)<0.22 and y>.025 and n.y>.20
    if kind in ('pauldron_l','pauldron_r'):
        side = -1 if kind.endswith('_l') else 1
        return 1.28<z<1.51 and .15<side*x<.31 and abs(y)<.11 and abs(n.y)>.12
    if kind=='thigh': return .51<z<.91 and .07<abs(x)<.19 and y<-.04 and n.y<-.2
    if kind=='shin': return .14<z<.49 and .035<abs(x)<.13 and y<-.04 and n.y<-.2
    if kind=='belt': return .88<z<1.00 and abs(x)<.19 and ((y<-.035 and n.y<-.2) or (y>.02 and n.y>.2))
    return False

def create_surface_panel(name,kind,material,offset=0.006):
    vertices=[]; faces=[]; old_to_new={}; face_material=[]; loop_uv=[]; old_vertex_ids=[]
    for poly in source_mesh.polygons:
      ids=list(poly.vertices)
      if not ids or not all(body_weights[i]>.15 for i in ids): continue
      center=sum((source_mesh.vertices[i].co for i in ids),Vector())/len(ids)
      normal=poly.normal
      if not panel_pred(kind,center,normal): continue
      face=[]
      for i in ids:
        if i not in old_to_new:
          old_to_new[i]=len(vertices); old_vertex_ids.append(i)
          vertices.append(source_mesh.vertices[i].co+source_mesh.vertices[i].normal*offset)
        face.append(old_to_new[i])
      faces.append(face)
      face_material.append(1 if name=='Melika_LeatherBelt' and abs(center.x)<.035 else (1 if name=='Melika_Cuirass' and center.z>=1.18 else 0))
      loop_uv.extend([uvsrc.data[li].uv.copy() for li in poly.loop_indices])
    if not faces: return None
    me=bpy.data.meshes.new(name+'Mesh'); me.from_pydata(vertices,[],faces); me.update()
    obj=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(obj)
    obj.data.materials.append(material)
    if name=='Melika_Cuirass': obj.data.materials.append(steel)
    if name=='Melika_LeatherBelt': obj.data.materials.append(gold)
    for p,mi in zip(me.polygons,face_material):
      p.material_index=mi
      p.use_smooth=True
    uv=me.uv_layers.new(name='UVMap')
    for dst,srcuv in zip(uv.data,loop_uv): dst.uv=srcuv
    # Transfer original MPFB weights by source vertex identity; no nearest-name relabeling.
    for vg in body.vertex_groups: obj.vertex_groups.new(name=vg.name)
    for new_i,old_i in enumerate(old_vertex_ids):
      for g in source_mesh.vertices[old_i].groups:
        if g.weight>1e-5 and g.group<len(obj.vertex_groups): obj.vertex_groups[g.group].add([new_i],g.weight,'REPLACE')
    arm=obj.modifiers.new('MelikaRig','ARMATURE');arm.object=rig
    solid=obj.modifiers.new('TailoredShell','SOLIDIFY');solid.thickness=.004;solid.offset=-.25
    bevel=obj.modifiers.new('SoftLeatherEdges','BEVEL');bevel.width=.002;bevel.segments=2
    return obj

panels=[]
for name,kind,mat,off in [
 ('Melika_Cuirass','cuirass_front',leather,.008),('Melika_BackHarness','cuirass_back',leather,.007),
 ('Melika_Pauldron_L','pauldron_l',steel,.008),('Melika_Pauldron_R','pauldron_r',steel,.008),
 ('Melika_ThighGuards','thigh',leather,.007),('Melika_ShinGuards','shin',steel,.007),
 ('Melika_LeatherBelt','belt',leather,.008) ]:
    # For named left/right pauldron use both sides in one authored shell; avoid duplicate full patch.
    o=create_surface_panel(name,kind,mat,off)
    if o: panels.append(o)

# Sculpted two-layer asymmetrical scarf ribbon: shaped cross-section with a swept hem and
# authored cloth surface, not a primitive strip. Vertex weights blend into MPFB scarf chain bones.
def create_scarf():
    rows=18; cols=9; verts=[]; faces=[]
    for j in range(rows):
      t=j/(rows-1)
      z=1.43-0.54*t
      cx=-0.095-0.13*t+0.025*sin(2*pi*t)
      cy=-0.13-0.045*sin(pi*t)+0.018*sin(4*pi*t)
      width=.062*(1-.22*t)
      for i in range(cols):
        q=i/(cols-1)*2-1
        verts.append((cx+q*width/2,cy-0.018*(1-q*q)+0.01*sin(3*pi*t+q),z+0.012*sin(pi*q+2*pi*t)))
    for j in range(rows-1):
      for i in range(cols-1):
        a=j*cols+i; faces.append((a,a+1,a+1+cols,a+cols))
    mesh=bpy.data.meshes.new('EmberScarf_WovenSurface');mesh.from_pydata(verts,[],faces);mesh.update()
    obj=bpy.data.objects.new('Melika_EmberScarf',mesh);bpy.context.collection.objects.link(obj);mesh.materials.append(cloth)
    uv=mesh.uv_layers.new(name='UVMap')
    for p in mesh.polygons:
      for li in p.loop_indices:
        loop=mesh.loops[li]; uv.data[li].uv=(loop.vertex_index%cols/(cols-1),loop.vertex_index//cols/(rows-1))
    vg_main=obj.vertex_groups.new(name='ScarfCape1_01');vg_mid=obj.vertex_groups.new(name='ScarfCape1_02');vg_tip=obj.vertex_groups.new(name='ScarfCape1_03');vg_head=obj.vertex_groups.new(name='head')
    for j in range(rows):
      t=j/(rows-1)
      for i in range(cols):
        idx=j*cols+i
        if t<.18: vg_head.add([idx],max(0,1-t/.18),'REPLACE')
        if t<.52: vg_main.add([idx],max(0,1-abs(t-.22)/.35),'REPLACE')
        vg_mid.add([idx],max(0,1-abs(t-.55)/.38),'REPLACE')
        vg_tip.add([idx],max(0,min(1,(t-.55)/.3)),'REPLACE')
    arm=obj.modifiers.new('MelikaRig','ARMATURE');arm.object=rig
    solid=obj.modifiers.new('WovenClothThickness','SOLIDIFY');solid.thickness=.006
    sub=obj.modifiers.new('ScarfSmoothing','SUBSURF');sub.levels=1;sub.render_levels=1
    return obj
scarf=create_scarf()

# Short asymmetrical hair: a scalp cap copied from the source head surface plus fitted, swept
# locks with independent taper. Every generated lock has a real mesh section and head weights.
def create_hair_cap():
    # Authored fitted crown shell: smooth ellipsoidal scalp cap with explicit head weighting.
    # Avoids patchy copied source triangles while leaving the face and brow exposed.
    rings=10; cols=40; verts=[]; faces=[]
    cx,cy,cz=0.0,-0.105,1.59
    rx,ry,rz=.128,.140,.132
    for j in range(rings):
      theta=.035+(1.20-.035)*j/(rings-1)
      for i in range(cols):
        phi=2*pi*i/cols
        verts.append((cx+rx*sin(theta)*cos(phi),cy+ry*sin(theta)*sin(phi),cz+rz*cos(theta)))
    for j in range(rings-1):
      for i in range(cols):
        a=j*cols+i; b=j*cols+(i+1)%cols
        faces.append((a,a+cols,b+cols,b))
    faces.append(tuple(range(cols-1,-1,-1)))
    me=bpy.data.meshes.new('AsymmetricHairCapMesh');me.from_pydata(verts,[],faces);me.update()
    obj=bpy.data.objects.new('Melika_AsymmetricHairCap',me);bpy.context.collection.objects.link(obj);me.materials.append(hairmat)
    for p in me.polygons:p.use_smooth=True
    head=obj.vertex_groups.new(name='head')
    for v in me.vertices:head.add([v.index],1.0,'REPLACE')
    arm=obj.modifiers.new('MelikaRig','ARMATURE');arm.object=rig
    return obj
# Use articulated swept hair volumes rather than a smooth shell that reads as a helmet.
haircap=None

def create_lock(name,path,width,mat,side):
    # Swept four-sided tapered strand using Catmull-Rom-like interpolation across control points.
    samples=20; verts=[];faces=[]
    pts=[Vector(p) for p in path]
    def catmull(t):
      f=t*(len(pts)-1);i=min(len(pts)-2,int(f));u=f-i
      p0=pts[max(0,i-1)];p1=pts[i];p2=pts[i+1];p3=pts[min(len(pts)-1,i+2)]
      return .5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u*u*u)
    for j in range(samples):
      t=j/(samples-1);p=catmull(t); tangent=(catmull(min(1,t+.01))-catmull(max(0,t-.01))).normalized()
      sidevec=Vector((1,0,0)); sidevec=(sidevec-tangent*sidevec.dot(tangent)).normalized(); depth=tangent.cross(sidevec).normalized()
      w=width*(1-.88*t)
      verts.extend([p+sidevec*w/2+depth*.008,p-sidevec*w/2+depth*.008,p-sidevec*w/2-depth*.008,p+sidevec*w/2-depth*.008])
    for j in range(samples-1):
      for k in range(4): faces.append((4*j+k,4*j+(k+1)%4,4*(j+1)+(k+1)%4,4*(j+1)+k))
    me=bpy.data.meshes.new(name+'Mesh');me.from_pydata(verts,[],faces);me.update();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);me.materials.append(mat)
    for p in me.polygons:p.use_smooth=True
    g_head=o.vertex_groups.new(name='head')
    # Add one real short hair chain on the swept side lock; transition smoothly from skull to tip.
    chain=f'HairStrand{side}_01';g_chain=o.vertex_groups.get(chain) or o.vertex_groups.new(name=chain)
    for j in range(samples):
      for k in range(4):
        ix=4*j+k;t=j/(samples-1);g_head.add([ix],max(0,1-t*1.45),'REPLACE');g_chain.add([ix],min(1,t*1.45),'REPLACE')
    arm=o.modifiers.new('MelikaRig','ARMATURE');arm.object=rig
    return o
lock1=create_lock('Melika_SweptBangs',[(-.10,-.105,1.66),(-.04,-.155,1.64),(.015,-.174,1.60),(.075,-.168,1.53)],.055,hairmat,1)
lock2=create_lock('Melika_AsymSideLock',[(.065,-.015,1.66),(.078,-.052,1.61),(.082,-.075,1.53),(.075,-.068,1.45)],.045,hairmat,2)
lock3=create_lock('Melika_FaceFrame_L',[(-.085,-.125,1.64),(-.095,-.155,1.59),(-.098,-.15,1.52),(-.078,-.12,1.43)],.038,hairmat,3)
lock4=create_lock('Melika_FaceFrame_R',[(.080,-.125,1.64),(.095,-.155,1.59),(.098,-.15,1.52),(.078,-.12,1.45)],.038,hairmat,4)
lock5=create_lock('Melika_CrownSweep_A',[(-.075,.018,1.62),(-.062,-.040,1.68),(-.018,-.095,1.705),(.028,-.145,1.65)],.058,hairmat,1)
lock6=create_lock('Melika_CrownSweep_B',[(-.040,.035,1.63),(-.020,-.028,1.69),(.025,-.085,1.704),(.065,-.14,1.64)],.052,hairmat,2)
lock7=create_lock('Melika_CrownSweep_C',[(.005,.045,1.63),(.045,-.015,1.69),(.078,-.075,1.685),(.098,-.12,1.61)],.046,hairmat,3)
lock8=create_lock('Melika_CrownSweep_D',[(-.095,.005,1.61),(-.086,-.055,1.665),(-.05,-.115,1.68),(-.015,-.16,1.62)],.044,hairmat,4)

# Paired hand-held curved falchions. Blade sections are authored as low-volume forged profiles,
# with separate steel, bronze guard, and wrapped leather grip components.
def blade_mesh(name,sign):
    verts=[];faces=[]; rings=15
    for j in range(rings):
      t=j/(rings-1); z=.10+.42*t
      center_x=sign*(.018*t+.055*t*t)
      half=.010+.024*sin(pi*t*.82)
      thick=.009*(1-.45*t)
      # asymmetric curved cutting edge and beveled cross section (8 vertices per ring)
      section=[(-half,0),(half*.55,-thick),(half,0),(half*.55,thick),(-half*.45,thick*.7),(-half,0),(-half*.45,-thick*.7)]
      for x,y in section: verts.append((center_x+x, y, z))
    n=7
    for j in range(rings-1):
      for k in range(n):faces.append((j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k))
    faces.append(tuple(range(n-1,-1,-1)));faces.append(tuple((rings-1)*n+k for k in range(n)))
    me=bpy.data.meshes.new(name+'BladeMesh');me.from_pydata(verts,[],faces);me.update();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);me.materials.append(blade_mat)
    bevel=o.modifiers.new('ForgedEdgeBevel','BEVEL');bevel.width=.004;bevel.segments=2
    for p in me.polygons:p.use_smooth=True
    return o

def add_weapon(side,sign):
    hname='hand_l' if side=='L' else 'hand_r';bone=rig.data.bones.get(hname)
    if not bone: raise RuntimeError('Missing MPFB hand socket '+hname)
    hand_world=rig.matrix_world @ ((bone.head_local+bone.tail_local)*.5)
    sword=blade_mesh('Melika_Falchion_'+side,sign)
    # Grip origin sits at the actual hand socket; keep the weapon's visible blade extending
    # down from the palm in world space instead of inheriting the hand bone's rotated local axes.
    target_matrix=Matrix.Translation(hand_world+Vector((sign*.015,-.025,0.0))) @ Matrix.Rotation(math.radians(180),4,'X') @ Matrix.Rotation(math.radians(sign*9),4,'Z')
    sword.parent=rig;sword.parent_type='BONE';sword.parent_bone=hname
    socket_world=rig.matrix_world @ bone.matrix_local
    sword.matrix_parent_inverse=socket_world.inverted()
    sword.matrix_world=target_matrix
    bpy.context.view_layer.update()
    # Handle is a separate weighted mesh, not a primitive proxy.
    gripverts=[];gripfaces=[];seg=10;sides=8
    for j in range(seg):
      z=-.10+.25*j/(seg-1);r=.018*(1+0.12*sin(j*pi/2))
      for k in range(sides):
        a=2*pi*k/sides;gripverts.append((r*cos(a),r*sin(a),z))
    for j in range(seg-1):
      for k in range(sides):gripfaces.append((j*sides+k,j*sides+(k+1)%sides,(j+1)*sides+(k+1)%sides,(j+1)*sides+k))
    gm=bpy.data.meshes.new('FalchionGripMesh');gm.from_pydata(gripverts,[],gripfaces);gm.update();grip=bpy.data.objects.new('Melika_Grip_'+side,gm);bpy.context.collection.objects.link(grip);gm.materials.append(leather)
    grip.parent=rig;grip.parent_type='BONE';grip.parent_bone=hname
    grip.matrix_parent_inverse=socket_world.inverted()
    grip.matrix_world=target_matrix
    for p in gm.polygons:p.use_smooth=True
    arm=grip.modifiers.new('MelikaRig','ARMATURE');arm.object=rig
    vg=grip.vertex_groups.new(name=hname)
    for v in gm.vertices: vg.add([v.index],1.0,'REPLACE')
    return sword,grip
weapons=[add_weapon('L',-1),add_weapon('R',1)]
# Bounded attachment check: record weapon-to-hand local transforms before and after hand articulation.
attachment_probe={}
for side,sign in [('L',-1),('R',1)]:
    hname='hand_l' if side=='L' else 'hand_r'
    pb=rig.pose.bones[hname]
    sword=next(pair[0] for pair in weapons if pair[0].name.endswith('_'+side))
    socket=rig.matrix_world @ pb.matrix
    before=socket.inverted() @ sword.matrix_world
    saved_mode=pb.rotation_mode; saved_euler=pb.rotation_euler.copy()
    pb.rotation_mode='XYZ';pb.rotation_euler.rotate_axis('X',math.radians(25 if side=='L' else -25))
    bpy.context.view_layer.update()
    posed_socket=rig.matrix_world @ pb.matrix
    after=posed_socket.inverted() @ sword.matrix_world
    attachment_probe[side]={'rest_local_origin':list(before.translation),'posed_local_origin':list(after.translation),'local_origin_delta_m':(after.translation-before.translation).length}
    pb.rotation_euler=saved_euler;pb.rotation_mode=saved_mode;bpy.context.view_layer.update()

# Studio presentation render: actual saved A2 scene, with debug camera/lights only in render scene.
scene=bpy.context.scene;scene.render.engine='CYCLES';scene.cycles.samples=24;scene.render.resolution_x=1200;scene.render.resolution_y=1200;scene.render.resolution_percentage=100;scene.render.image_settings.file_format='PNG';scene.view_settings.view_transform='AgX'
scene.render.filepath=str(out/'melika-tier3-front.png')
coords=[body.matrix_world@v.co for v in body.data.vertices];center=Vector((0,0,(min(v.z for v in coords)+max(v.z for v in coords))/2))
camd=bpy.data.cameras.new('A2ReviewCam');cam=bpy.data.objects.new('A2ReviewCam',camd);scene.collection.objects.link(cam);cam.location=(0,-4.6,center.z);cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();camd.type='ORTHO';camd.ortho_scale=2.15;scene.camera=cam
for name,loc,energy,size in [('Key',(-2.4,-2.8,3.1),1100,3.0),('Fill',(2.2,-1.3,1.6),650,2.4),('Rim',(0,2.0,2.5),1300,2.2)]:
    ld=bpy.data.lights.new(name,'AREA');lo=bpy.data.objects.new(name,ld);scene.collection.objects.link(lo);lo.location=loc;ld.energy=energy;ld.shape='DISK';ld.size=size;lo.rotation_euler=(center-lo.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.render.render(write_still=True)
# Export the real visible body plus authored additions and rig. This provisional GLB has no accepted actions.
for obj in bpy.context.selected_objects:obj.select_set(False)
hair_objects=[lock1,lock2,lock3,lock4,lock5,lock6,lock7,lock8]
export_objects=[body,rig,scarf]+hair_objects+panels+[o for pair in weapons for o in pair]
for o in export_objects:o.select_set(True)
bpy.context.view_layer.objects.active=rig
blend=out/'melika-tier3-provisional.blend';bpy.ops.wm.save_as_mainfile(filepath=str(blend),compress=True)
glb=out/'melika-tier3-provisional.glb'
bpy.ops.export_scene.gltf(filepath=str(glb),export_format='GLB',use_selection=True,export_apply=False,export_animations=False,export_skins=True,export_morph=False)
# Readback file hashes and structural inventory after export.
body_eval=body.evaluated_get(bpy.context.evaluated_depsgraph_get());evalmesh=body_eval.to_mesh();body_tris=sum(max(0,len(p.vertices)-2) for p in evalmesh.polygons);body_eval.to_mesh_clear()
all_tri=0;vertex_count=0;blended_vertices=0;unweighted_vertices=0
for o in export_objects:
    if o.type=='MESH':
      ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=ev.to_mesh();all_tri+=sum(max(0,len(p.vertices)-2) for p in m.polygons);ev.to_mesh_clear()
      for v in o.data.vertices:
        weights=[g.weight for g in v.groups if g.weight>1e-5]
        vertex_count+=1
        blended_vertices+=len(weights)>=2
        unweighted_vertices+=len(weights)==0
blend_ratio=blended_vertices/max(1,vertex_count);unweighted_ratio=unweighted_vertices/max(1,vertex_count)
unique_mats=sorted({m.name for o in export_objects if o.type=='MESH' for m in o.data.materials if m})
head_group=body.vertex_groups.get('head');head_coords=[]
if head_group:
  for v in body.data.vertices:
    if any(g.group==head_group.index and g.weight>.35 for g in v.groups):head_coords.append(body.matrix_world@v.co)
cap_coords=[]
def bounds(coords):
  if not coords:return None
  return {'min':[min(v[i] for v in coords) for i in range(3)],'max':[max(v[i] for v in coords) for i in range(3)]}
hairmat_bs=hairmat.node_tree.nodes.get('Principled BSDF')
report={'schema':'sunfall.melika.A2-provisional.v1','hero_full_budget_diagnostic':{'triangles':all_tri,'triangle_range':[6000,25000],'joint_count':len(rig.data.bones),'material_count':len(unique_mats),'blended_vertex_ratio':blend_ratio,'minimum_blended_vertex_ratio':0.10,'unweighted_vertex_ratio':unweighted_ratio,'maximum_unweighted_vertex_ratio':0.01,'passes_listed_numeric_floors':6000<=all_tri<=25000 and len(rig.data.bones)>=40 and len(unique_mats)>=5 and blend_ratio>=.10 and unweighted_ratio<=.01},'source_master_sha256':source_sha,'source_master_bytes':src.stat().st_size,'source_identity':source_id,'starting_base_sha256':json.loads((src.parent/'generation-recipe.json').read_text())['generated_start_base']['sha256'] if (src.parent/'generation-recipe.json').exists() else None,'authored_objects':[o.name for o in export_objects],'authored_components':{'surface_panels':[o.name for o in panels],'scarf':scarf.name,'hair':[o.name for o in hair_objects],'weapons':[o.name for pair in weapons for o in pair]},'body_evaluated_triangles':body_tris,'exported_character_evaluated_triangles':all_tri,'body_materials':[m.name for m in body.data.materials],'unique_material_names':unique_mats,'hair_placement_diagnostic':{'cap_bounds_world_m':bounds(cap_coords),'weighted_head_bounds_world_m':bounds(head_coords),'hair_base_color':list(hairmat_bs.inputs['Base Color'].default_value),'hair_lock_count':len(hair_objects)},'joint_count':len(rig.data.bones),'action_count':len(bpy.data.actions),'weapon_hand_articulation_probe':attachment_probe,'master':{'path':blend.name,'bytes':blend.stat().st_size,'sha256':hashlib.sha256(blend.read_bytes()).hexdigest()},'glb':{'path':glb.name,'bytes':glb.stat().st_size,'sha256':hashlib.sha256(glb.read_bytes()).hexdigest()},'limitations':['provisional authored detail; no qualified semantic actions or runtime playback validation','no final visual approval','component topology/materials/skin weights and full hero source contribution still require independent acceptance checks']}
(out/'a2-report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
