import sys,json,time,struct,zlib,base64;sys.path.insert(0,'/home/claude/rover')
from model import *
import numpy as np
which=sys.argv[1];N=int(sys.argv[2]);t0=time.time()
bpy.ops.wm.read_factory_settings(use_empty=True);mats();TAG={'fender':1,'foil':2,'web':3,'wire':9};parts=[]
if which=='body':
    body();n0=len(OB);dish()
    for o in OB[n0:]:o.data.transform(Matrix.Translation((0,0,6)))
    n1=len(OB);sign()
    for o in OB[n1:]:o.data.transform(Matrix.Translation((0,0,9)))
elif which=='wheel':wheel()
else:man()
# mark parts and wires before joining
for o in OB:
    a=o.data.attributes.new('wire','INT','FACE');v=1 if o.name.startswith('wire') else 0
    a.data.foreach_set('value',[v]*len(o.data.polygons))
    if 'art' not in o.data.uv_layers:o.data.uv_layers.new(name='art')
O=join(list(OB),which);m=O.modifiers.new('t','TRIANGULATE');m.keep_custom_normals=True if hasattr(m,'keep_custom_normals') else False;bpy.ops.object.modifier_apply(modifier='t');me=O.data
me.uv_layers.new(name='bake');me.uv_layers.active=me.uv_layers['bake'];me.uv_layers['bake'].active_render=True
wire=np.zeros(len(me.polygons),int);me.attributes['wire'].data.foreach_get('value',wire)
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_mode(type='FACE');bpy.ops.mesh.select_all(action='DESELECT');bpy.ops.object.mode_set(mode='OBJECT');me.polygons.foreach_set('select',(wire==0));bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.uv.smart_project(angle_limit=math.radians(66),island_margin=(.0005 if which=='body' else .0012),area_weight=.0,correct_aspect=True,scale_to_bounds=False);bpy.ops.object.mode_set(mode='OBJECT')
uv=np.zeros(len(me.loops)*2,np.float32);me.uv_layers['bake'].data.foreach_get('uv',uv);uv=uv.reshape(-1,2);uv=uv*.985+.001
lw=np.repeat(wire,3);uv[lw==1]=(.9955,.9955);me.uv_layers['bake'].data.foreach_set('uv',uv.ravel());me.update()
if wire.any():  # wires use one flat patch: move them off the bake by hiding their area in the corner
    pass
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.use_denoising=False;w=bpy.data.worlds.new('w');sc.world=w;w.light_settings.distance=.55;w.light_settings.ao_factor=1
imgs={}
def bake(kind,typ,spp,cs):
    im=bpy.data.images.new(kind,N,N,alpha=False,float_buffer=(typ=='NORMAL' or typ=='AO'));im.colorspace_settings.name=cs
    for b in SOCK.values():
        t=b[5];nd=t.nodes.get('BK') or t.nodes.new('ShaderNodeTexImage');nd.name='BK';nd.image=im;t.nodes.active=nd
    mode({'color':'col','rm':'rm'}.get(kind,'pbr'));sc.cycles.samples=spp;sc.render.bake.margin=(3 if which=='body' else 6);sc.render.bake.use_clear=True;kw={}
    if typ=='NORMAL':sc.render.bake.normal_space='OBJECT'
    bpy.ops.object.select_all(action='DESELECT');O.select_set(True);bpy.context.view_layer.objects.active=O;bpy.ops.object.bake(type=typ)
    a=np.zeros(N*N*4,np.float32);im.pixels.foreach_get(a);np.save(f'b_{which}_{kind}.npy',a.reshape(N,N,4)[::-1,:,:3].astype(np.float16));print(kind,round(time.time()-t0),flush=True)
bake('color','EMIT',6,'Non-Color');bake('rm','EMIT',4,'Non-Color');bake('normal','NORMAL',6,'Non-Color');bake('ao','AO',int(sys.argv[3]),'Non-Color')
# mesh out
L=len(me.loops);P=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',P);P=P.reshape(-1,3);vi=np.zeros(L,int);me.loops.foreach_get('vertex_index',vi);nr=np.zeros(L*3,np.float32);me.corner_normals.foreach_get('vector',nr);nr=nr.reshape(-1,3)
mi=np.zeros(len(me.polygons),int);me.polygons.foreach_get('material_index',mi);names=[x.material.name if x.material else '' for x in O.material_slots];tg=np.array([TAG.get(n,0) for n in names])[mi];tg[wire==1]=9;tl=np.repeat(tg,3)
pos=P[vi];part=np.where(pos[:,2]>8,2,np.where(pos[:,2]>4,1,0)) if which=='body' else np.zeros(L,int);part=np.repeat(part.reshape(-1,3).min(1),3);pos=pos.copy();pos[part==1,2]-=6;pos[part==2,2]-=9
app=np.stack([pos[:,0],pos[:,2],-pos[:,1]],1);an=np.stack([nr[:,0],nr[:,2],-nr[:,1]],1)
np.savez(f'm_{which}.npz',p=app,n=an,uv=uv,tag=tl,part=part);print('tris',L//3,'wires',int(wire.sum()),'time',round(time.time()-t0),'uv area',float(np.abs((uv[1::3]-uv[0::3])[:,0]*(uv[2::3]-uv[0::3])[:,1]-(uv[1::3]-uv[0::3])[:,1]*(uv[2::3]-uv[0::3])[:,0]).sum()/2))
