import sys;sys.path.insert(0,'/home/claude/rover')
from lm import *
import time
bpy.ops.wm.read_factory_settings(use_empty=True);t=time.time();lmats();mode('pbr');tri=lambda:sum(len(p.vertices)-2 for o in OB for p in o.data.polygons)
descent();probes(False);a=tri();n=len(OB);print('descent',a,n);ascent();print('ascent',tri()-a,time.time()-t)
for o in OB[n:]:o.location.z+=3.2
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=28;sc.cycles.use_denoising=True;sc.render.resolution_x=900;sc.render.resolution_y=760;sc.view_settings.view_transform='AgX'
bpy.ops.mesh.primitive_plane_add(size=300);g=bpy.context.object;m=bpy.data.materials.new('g');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.16,.155,.15,1);m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=1;g.data.materials.append(m)
s=bpy.data.lights.new('s','SUN');s.energy=5;s.angle=.0093;so=bpy.data.objects.new('s',s);bpy.context.collection.objects.link(so);so.rotation_euler=(1.0,.0,.9)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);bpy.context.collection.objects.link(co);sc.camera=co
V_={'a':((11.5,3.2,-7.0),(0,3.1,0),40),'b':((-11,4.6,7.5),(0,3.1,0),40),'c':((5.6,5.0,-3.0),(.6,4.9,-.1),36),'d':((6.2,1.7,-3.8),(2.2,1.9,-.6),32)}
for k in sys.argv[1]:
    p,l,f=V_[k];co.location=C(*p);d=C(*l)-C(*p);co.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cam.lens=f;sc.render.filepath=f'/home/claude/rover/q_{k}.png';bpy.ops.render.render(write_still=True)
print('done',time.time()-t)
