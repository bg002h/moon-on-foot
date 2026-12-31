import bpy,pickle,sys,math
from mathutils import Matrix as M
bpy.ops.wm.read_factory_settings(use_empty=True);G=pickle.load(open('/tmp/msh.pkl','rb'));sc=bpy.context.scene
m=bpy.data.materials.new('a');m.diffuse_color=(.6,.6,.62,1)
for l,v,t,n in G:
    if len(v)<3 or l in('Screws',): continue
    me=bpy.data.meshes.new('x');me.from_pydata([(a[0],a[2],a[1]) for a in v],[],[tuple(int(i) for i in q) for q in t]);o=bpy.data.objects.new(l or 'x',me);sc.collection.objects.link(o)
cd=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cd);sc.collection.objects.link(co);sc.camera=co;cd.clip_start=.02;cd.sensor_fit='VERTICAL'
r=sc.render;r.engine='CYCLES';sc.cycles.samples=12;sc.cycles.device='CPU';sc.cycles.use_denoising=True
w=bpy.data.worlds.new('w');sc.world=w
mt=bpy.data.materials.new('m')
for o in bpy.data.objects:
    if o.type=='MESH':o.data.materials.append(mt)
ld=bpy.data.lights.new('p','POINT');ld.energy=14;ld.shadow_soft_size=.3;lo=bpy.data.objects.new('p',ld);sc.collection.objects.link(lo);lo.location=(-.2,-.75,.5)
for i,(x,y,z,yaw,pitch,fov,W,H) in enumerate([tuple(map(float,a.split(','))) for a in sys.argv[1:]]):
    co.matrix_world=M.Translation((x,z,y))@M.Rotation(-math.radians(yaw),4,'Z')@M.Rotation(math.radians(90+pitch),4,'X');cd.angle=math.radians(fov);r.resolution_x=int(W);r.resolution_y=int(H);r.filepath=f'/tmp/ref{i}.png';bpy.ops.render.render(write_still=True)
