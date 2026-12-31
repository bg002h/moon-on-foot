import bpy,sys,math,os,random
from mathutils import Matrix as M,Vector as V
import bmesh
A=dict(a.split('=') for a in sys.argv[sys.argv.index('--')+1:]);HERE='/home/claude/cm';random.seed(4)
bpy.ops.wm.open_mainfile(filepath=HERE+'/cm_o.blend');sc=bpy.context.scene;col=sc.collection
n0=set(bpy.data.objects)
with bpy.data.libraries.load(HERE+'/lm_o.blend') as(s,d):d.objects=s.objects
Y0=3.162;X=M(((1,0,0,.6-.72),(0,0,-1,Y0),(0,1,0,.53),(0,0,0,1)))
OB=[o for o in d.objects if o is not None and o.type!='CAMERA']
for o in OB:col.objects.link(o)
bpy.context.view_layer.update();MW=[o.matrix_world.copy() for o in OB]
for o,m in zip(OB,MW):o.matrix_world=X@m
def mat(n,c,r=.5,m=0,emit=0):
    k=bpy.data.materials.new(n);k.use_nodes=True;b=k.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if emit:b.inputs['Emission Color'].default_value=(1,.95,.86,1);b.inputs['Emission Strength'].default_value=emit
    else:
        nt=k.node_tree;q=nt.nodes.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=60;q.inputs['Detail'].default_value=6;bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.002;nt.links.new(q.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],b.inputs['Normal'])
        q2=nt.nodes.new('ShaderNodeTexNoise');q2.inputs['Scale'].default_value=7;q2.inputs['Detail'].default_value=8;mx=nt.nodes.new('ShaderNodeMapRange');mx.inputs[3].default_value=max(.05,r-.16);mx.inputs[4].default_value=min(1,r+.16);nt.links.new(q2.outputs[0],mx.inputs[0]);nt.links.new(mx.outputs[0],b.inputs['Roughness'])
    return k
WH=mat('t_wh',(.62,.61,.57),.5);GY=mat('t_gy',(.33,.34,.33),.45);ST=mat('t_st',(.55,.55,.56),.28,1);DS=mat('t_ds',(.18,.18,.19),.4,.8);BK=mat('t_bk',(.02,.02,.022),.5);RD=mat('t_rd',(.45,.03,.02),.45);HS=mat('t_hs',(.55,.52,.45),.7);LP=mat('t_lp',(1,1,1),.4,0,6);OL=mat('t_ol',(.30,.33,.20),.55)
AX=M(((1,0,0,.6),(0,0,1,0),(0,-1,0,-.72),(0,0,0,1)))   # local z runs up the tunnel
def add(vs,fs,m,mw,smooth=True):
    me=bpy.data.meshes.new('t');me.from_pydata(vs,[],fs);me.materials.append(m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    o=bpy.data.objects.new('t',me);o.matrix_world=mw;col.objects.link(o);return o
def lathe(pr,m,n=96,mw=AX,smooth=False):
    vs=[(r*math.cos(i*math.tau/n),r*math.sin(i*math.tau/n),z) for r,z in pr for i in range(n)];fs=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pr)-1) for i in range(n)];o=add(vs,fs,m,mw,True);bpy.context.view_layer.objects.active=o
    md=o.modifiers.new('e','EDGE_SPLIT');md.split_angle=.5;return o
def box(q,sx,sy,sz,m,b=.004):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts);bmesh.ops.bevel(bm,geom=bm.edges[:],offset=b,segments=2,affect='EDGES');me=bpy.data.meshes.new('t');bm.to_mesh(me);bm.free();me.materials.append(m);o=bpy.data.objects.new('t',me);o.matrix_world=q;col.objects.link(o)
def at(a,r,z):   # frame on the wall: x along the rim, y up the tunnel, z inward
    a=math.radians(a);c,s=math.cos(a),math.sin(a);return AX@M(((-s,0,-c,r*c),(c,0,-s,r*s),(0,1,0,z),(0,0,0,1)))
def tube(pts,r,m):
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=3;sp=cu.splines.new('NURBS');sp.points.add(len(pts)-1);sp.use_endpoint_u=True;sp.order_u=4
    for p,q in zip(sp.points,pts):p.co=(*q,1)
    cu.materials.append(m);o=bpy.data.objects.new('t',cu);col.objects.link(o)
lathe([(.36,1.60),(.392,1.665),(.392,1.80)],WH);lathe([(.392,1.80),(.372,1.80),(.372,1.835),(.392,1.835),(.392,1.90)],GY)
lathe([(.392,1.90),(.366,1.905),(.366,1.935),(.358,1.94),(.358,1.968),(.366,1.973),(.366,2.0),(.395,2.005)],ST);lathe([(.395,2.005),(.405,2.02),(.405,2.56)],WH)   # docking ring, then the lander's side
for z in(2.10,2.24,2.38):lathe([(.405,z-.012),(.384,z-.012),(.384,z+.012),(.405,z+.012)],GY)
lathe([(.405,2.50),(.382,2.505),(.382,2.545),(.40,2.55)],ST)
for i in range(12):   # docking latches
    a=i*30+15;Q=at(a,.388,1.855);box(Q@M.Translation((0,0,.012)),.052,.12,.032,DS);box(Q@M.Translation((0,.045,.034)),.024,.055,.018,ST,.003);box(Q@M.Translation((0,-.045,.033)),.018,.03,.014,RD if i%3==0 else BK,.003)
    for z in(1.68,1.77):
        q=at(a-15,.389,z);box(q,.012,.012,.008,DS,.002)
for i in range(3):   # where the drogue was held
    Q=at(i*120+40,.402,2.17);box(Q@M.Translation((0,0,.012)),.09,.05,.026,ST);box(Q@M.Translation((0,0,.03)),.03,.03,.02,DS)
for a,m,r in((100,HS,.011),(108,OL,.009),(250,HS,.011),(257,BK,.007),(330,OL,.009)):tube([at(a+d,.375,z).to_translation() for d,z in((0,1.62),(2,1.72),(-3,1.86),(-2,1.98),(4,2.1),(0,2.25),(-2,2.4),(0,2.55))],r,m)
for a in(98,250):
    Q=at(a+3,.40,2.31);box(Q@M.Translation((0,0,.02)),.10,.085,.05,GY);box(Q@M.Translation((0,0,.05)),.06,.05,.012,BK)
for i in range(24):
    for z in(2.10,2.24,2.38):box(at(i*15,.383,z),.009,.009,.005,DS,.0015)
for a in(180,0):   # lamps
    for z in(1.73,2.31):
        Q=at(a,.396,z);box(Q@M.Translation((0,0,.008)),.10,.045,.018,DS);box(Q@M.Translation((0,0,.0185)),.085,.03,.004,LP,.001)
if 'lod' in A:
    import numpy as np,zlib,base64,json
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();V_={};P_=[];F=[]
    for o in list(col.objects):
        if o.type not in('MESH','CURVE') or not o.data.materials or not o.data.materials[0].name.startswith('t_'):continue
        e=o.evaluated_get(dg);me=e.to_mesh();me.calc_loop_triangles();W=np.array(o.matrix_world);co_=np.empty(len(me.vertices)*3);me.vertices.foreach_get('co',co_);co_=co_.reshape(-1,3)@W[:3,:3].T+W[:3,3];tr=np.empty(len(me.loop_triangles)*3,dtype=np.int64);me.loop_triangles.foreach_get('vertices',tr)
        ids=[]
        for v in map(tuple,np.round(co_/.0002).astype(np.int64)):
            if v not in V_:V_[v]=len(P_);P_.append(v)
            ids.append(V_[v])
        t3=np.array(ids)[tr].reshape(-1,3);F.append(t3[(t3[:,0]!=t3[:,1])&(t3[:,1]!=t3[:,2])&(t3[:,0]!=t3[:,2])]);e.to_mesh_clear()
    P_=np.array(P_);a=np.concatenate(F);lo=P_.min(0);q=P_-lo;assert q.max()<65536
    pos=np.stack([q[:,0],q[:,2],q[:,1].max()-q[:,1]],1).astype(np.int32);off=[lo[0]*.0002,lo[2]*.0002,-(q[:,1].max()+lo[1])*.0002];d=np.diff(pos,axis=0,prepend=0).astype(np.int16);idx=a.ravel().astype(np.int32);di=np.diff(idx,prepend=0).astype(np.int32);z=zlib.compress(d.T.tobytes()+di.tobytes(),9)[2:-4]
    json.dump(dict(n=len(P_),i=len(idx),g=len(idx),s=.0002,o=[float(v) for v in off],d=base64.b64encode(z).decode()),open('/home/claude/moon/site/data/tun_mesh.json','w'));print('verts',len(P_),'tris',len(a),'bytes',len(z),off);sys.exit()
w=sc.world;w.node_tree.nodes['Background'].inputs[1].default_value=0
cd=bpy.data.cameras.new('cT');co=bpy.data.objects.new('cT',cd);col.objects.link(co);sc.camera=co;cd.clip_start=.01;co.matrix_world=M.Translation([float(v) for v in A['eye'].split(',')])@M.Rotation(math.pi/2,4,'X')
r=sc.render;r.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.samples=int(A['spp']);cy.use_adaptive_sampling=True;cy.adaptive_threshold=.02;cy.use_denoising=True;cy.max_bounces=7;cy.transparent_max_bounces=12;cy.sample_clamp_indirect=4;cy.caustics_reflective=False;cy.caustics_refractive=False
r.film_transparent=True;cy.film_transparent_glass=True;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';sc.view_settings.view_transform='Standard'
if 'yaw' in A:
    co.matrix_world=M.Translation([float(v) for v in A['eye'].split(',')])@M.Rotation(-math.radians(float(A['yaw'])),4,'Z')@M.Rotation(math.radians(90+float(A['pitch'])),4,'X');cd.sensor_fit='VERTICAL';cd.angle=math.radians(85);r.resolution_x=int(A['w']);r.resolution_y=int(A['h'])
else:
    cd.type='PANO';cd.panorama_type='EQUIRECTANGULAR';r.resolution_x=int(A['w']);r.resolution_y=int(A['w'])//2
    if 'patch' in A:
        q=math.radians(45);cd.longitude_min=-q;cd.longitude_max=q;cd.latitude_min=-q;cd.latitude_max=q;r.resolution_y=int(A['w']);co.matrix_world=co.matrix_world.copy() if A['patch']=='f' else M.Translation(co.matrix_world.to_translation())@M.Rotation(math.pi,4,'Z')@M.Rotation(math.pi/2,4,'X')
if 'only' in A:
    pass
r.filepath=os.path.join(HERE,A['out']);bpy.ops.render.render(write_still=True)
