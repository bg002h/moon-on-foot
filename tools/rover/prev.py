import sys;sys.path.insert(0,'/home/claude/rover')
from model import *
import time
bpy.ops.wm.read_factory_settings(use_empty=True);t=time.time();mats();mode('pbr')
def tri():return sum(len(p.vertices)-2 for o in OB for p in o.data.polygons)
body();print('body',tri(),len(OB));n=len(OB);b=tri();dish();
for o in OB[n:]:
    q=Quaternion((0,1,0),.5);o.data.transform(Matrix.Translation(C(1.42,1.85,.32))@q.to_matrix().to_4x4())
print('dish',tri()-b);b=tri();n=len(OB);man();print('man',tri()-b);b=tri();n=len(OB);wheel();W=OB[n:];print('wheel',tri()-b,time.time()-t)
for i,(sx,sz) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
    R=Matrix.Rotation(-math.pi/2 if sz>0 else math.pi/2,4,'Z')
    for o in W:
        c=o if i==3 else bpy.data.objects.new('w',o.data);
        if i!=3:bpy.context.collection.objects.link(c)
        c.matrix_world=Matrix.Translation(C(sx*1.145,.41,sz*.92))@R
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=40;sc.cycles.use_denoising=True;sc.render.resolution_x=1100;sc.render.resolution_y=720;sc.view_settings.view_transform='AgX'
bpy.ops.mesh.primitive_plane_add(size=60);g=bpy.context.object;m=bpy.data.materials.new('g');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.16,.155,.15,1);m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=1;g.data.materials.append(m)
s=bpy.data.lights.new('s','SUN');s.energy=5;s.angle=.0093;so=bpy.data.objects.new('s',s);bpy.context.collection.objects.link(so);so.rotation_euler=(.95,.0,.9)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
cam=bpy.data.cameras.new('c');cam.lens=40;co=bpy.data.objects.new('c',cam);bpy.context.collection.objects.link(co);sc.camera=co
V_={'a':((4.0,1.7,-3.4),(0,.75,0)),'b':((-3.6,1.6,3.0),(-.1,.75,0)),'c':((-1.0,1.95,-.30),(1.2,.85,.05)),'d':((1.9,1.0,-2.1),(.9,.6,-.6))}
for k in sys.argv[1]:
    p,l=V_[k];co.location=C(*p);d=C(*l)-C(*p);co.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cam.lens={'c':24,'d':38}.get(k,42);sc.render.filepath=f'/home/claude/rover/p_{k}.png';bpy.ops.render.render(write_still=True)
print('done',time.time()-t)
