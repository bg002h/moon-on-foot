import bpy, bmesh, math, json, sys, random
from mathutils import Vector as V, Matrix as M, noise
random.seed(7)
A=dict(a.split('=') for a in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; col=sc.collection
U=.7092e-3
# ---------- materials
def mat(name,base=(.2,.2,.2),rough=.5,metal=0,img=None,bump=None,bs=.35,noise_=0,scale=60,emit=None,es=0,spec=.5,coat=0,nb=.0,box=0,worn=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec; b.inputs['Coat Weight'].default_value=coat
    c=None; tc=n.new('ShaderNodeTexCoord')
    def tex(f,data=False):
        t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load('//tex/'+f if 0 else bpy.path.abspath(f'{HERE}/tex/{f}'),check_existing=True)
        if data: t.image.colorspace_settings.name='Non-Color'
        if box:
            t.projection='BOX'; t.projection_blend=.15; mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(box,)*3; l.new(tc.outputs['Object'],mp.inputs[0]); l.new(mp.outputs[0],t.inputs[0])
        else: l.new(tc.outputs['UV'],t.inputs[0])
        return t
    if img: c=tex(img).outputs[0]
    else: r=n.new('ShaderNodeRGB'); r.outputs[0].default_value=(*base,1); c=r.outputs[0]
    if noise_:
        # uneven paint: big soft blotches plus fine speckle, and darker handling marks
        ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=scale*.12; ns.inputs['Detail'].default_value=8; ns.inputs['Roughness'].default_value=.62; l.new(tc.outputs['Object'],ns.inputs[0])
        rp=n.new('ShaderNodeMapRange'); rp.inputs[1].default_value=.3; rp.inputs[2].default_value=.72; rp.inputs[3].default_value=1-noise_; rp.inputs[4].default_value=1+noise_*.7; l.new(ns.outputs[0],rp.inputs[0])
        mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; l.new(c,mx.inputs[6]); l.new(rp.outputs[0],mx.inputs[7]); c=mx.outputs[2]
        rr=n.new('ShaderNodeMapRange'); rr.inputs[1].default_value=.3; rr.inputs[2].default_value=.7; rr.inputs[3].default_value=rough-.1; rr.inputs[4].default_value=min(1,rough+.14); l.new(ns.outputs[0],rr.inputs[0]); l.new(rr.outputs[0],b.inputs['Roughness'])
    if worn:
        g=n.new('ShaderNodeNewGeometry'); w=n.new('ShaderNodeMapRange'); w.inputs[1].default_value=.53; w.inputs[2].default_value=.6; l.new(g.outputs['Pointiness'],w.inputs[0]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; l.new(w.outputs[0],mx.inputs[0]); l.new(c,mx.inputs[6]); mx.inputs[7].default_value=(.42,.42,.41,1); c=mx.outputs[2]
    if noise_ and name!='flood':
        ao=n.new('ShaderNodeAmbientOcclusion'); ao.samples=4; ao.inputs['Distance'].default_value=.03; ar=n.new('ShaderNodeMapRange'); ar.inputs[1].default_value=.25; ar.inputs[2].default_value=.95; ar.inputs[3].default_value=.38; ar.inputs[4].default_value=1; l.new(ao.outputs['AO'],ar.inputs[0]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; l.new(c,mx.inputs[6]); l.new(ar.outputs[0],mx.inputs[7]); c=mx.outputs[2]
        sn=n.new('ShaderNodeTexNoise'); sn.inputs['Scale'].default_value=38; sn.inputs['Detail'].default_value=12; sn.inputs['Roughness'].default_value=.78; sn.inputs['Distortion'].default_value=1.2; l.new(tc.outputs['Object'],sn.inputs[0]); sr=n.new('ShaderNodeMapRange'); sr.inputs[1].default_value=.60; sr.inputs[2].default_value=.70; sr.inputs[3].default_value=0; sr.inputs[4].default_value=.34; l.new(sn.outputs[0],sr.inputs[0]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; l.new(sr.outputs[0],mx.inputs[0]); l.new(c,mx.inputs[6]); mx.inputs[7].default_value=(base[0]*.42 if not img else .09,base[1]*.42 if not img else .09,base[2]*.42 if not img else .085,1); c=mx.outputs[2]
    l.new(c,b.inputs['Base Color'])
    prev=None
    if bump:
        bt=tex(bump,True); bu=n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=bs; bu.inputs['Distance'].default_value=.0009; l.new(bt.outputs[0],bu.inputs['Height']); prev=bu
    if nb:
        nn=n.new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value=scale*14; nn.inputs['Detail'].default_value=3; l.new(tc.outputs['Object'],nn.inputs[0]); bu=n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=nb; bu.inputs['Distance'].default_value=.0006; l.new(nn.outputs[0],bu.inputs['Height']); 
        if prev: l.new(prev.outputs[0],bu.inputs['Normal'])
        prev=bu
    if prev: l.new(prev.outputs[0],b.inputs['Normal'])
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=es
    return m
import os; HERE=os.path.dirname(os.path.abspath(__file__))
GRAY=mat('gray',(.205,.222,.232),.46,noise_=.16,scale=40,nb=.25,worn=1)
GRAYD=mat('grayd',(.12,.13,.138),.5,noise_=.18,scale=40,nb=.25,worn=1)
SHELL=mat('shell',(.225,.24,.245),.5,noise_=.22,scale=22,nb=.3)
BLACK=mat('black',(.012,.012,.013),.42,nb=.15); MATTE=mat('matte',(.006,.006,.007),.85)
STEEL=mat('steel',(.56,.56,.55),.28,1,noise_=.12,scale=90); DSTEEL=mat('dsteel',(.2,.2,.2),.38,1)
KNOB=mat('knob',(.16,.17,.175),.4,coat=.2); SKIRT=mat('skirt',(.33,.34,.34),.35,.4)
CREAM=mat('cream',img='cream.png',rough=.55,bump='cream_b.png',bs=.8,noise_=.12,scale=20,box=3.1); CREAMP=mat('creamp',(.64,.56,.36),.5,noise_=.12,scale=20,nb=.2)
COPPER=mat('copper',(.42,.12,.03),.26,.15,coat=.7); ORANGE=mat('orange',(.75,.27,.015),.35,coat=.4); BLUE=mat('blue',(.012,.11,.2),.45,coat=.2); IVORY=mat('ivory',(.66,.6,.45),.32,coat=.5,noise_=.06)
WHITE=mat('white',(.68,.69,.68),.45,noise_=.07,scale=40,nb=.2); CLOTH=mat('cloth',(.62,.6,.54),.95,noise_=.16,scale=60,nb=1.0,spec=.2); HOSE=mat('hose',(.42,.41,.38),.75,nb=.6)
KAP=mat('kap',(.3,.095,.02),.3,.1,coat=.6,noise_=.3,scale=200); WIRE=mat('wire',(.55,.5,.38),.6); WRED=mat('wred',(.28,.02,.015),.45); RED=mat('red',(.45,.008,.008),.3,coat=.6,emit=(1,.02,.01),es=.12); LBL=mat('lbl',(.02,.02,.02),.5)
BLUEL=mat('bluel',(.01,.1,.42),.22,coat=.8); TBW=mat('tb',(.36,.36,.34),.4)
GLASS=bpy.data.materials.new('glass'); GLASS.use_nodes=True
def glassy(m,ior=1.5,rough=.0,tint=(1,1,1),k=1):
    n=m.node_tree.nodes;l=m.node_tree.links;n.clear();o=n.new('ShaderNodeOutputMaterial');mx=n.new('ShaderNodeMixShader');tr=n.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(*tint,1);g=n.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=rough;f=n.new('ShaderNodeFresnel');f.inputs[0].default_value=ior
    s=n.new('ShaderNodeMath');s.operation='MULTIPLY';s.inputs[1].default_value=k;l.new(f.outputs[0],s.inputs[0]);l.new(s.outputs[0],mx.inputs[0]);l.new(tr.outputs[0],mx.inputs[1]);l.new(g.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],o.inputs[0])
glassy(GLASS,1.45,.03,(.97,.985,.98),.22)
IG=bpy.data.materials.new('ig'); IG.use_nodes=True; glassy(IG,1.45,.08,(.96,.97,.97),.7)
# ---------- geometry helpers. world: x right, y forward, z up, eye at the origin
LOD='lod' in A; SKIP=set(); PROXY={}
class Nul:
    data=None
    def __setattr__(s,k,v): pass
def link(me,mt,mw=None,smooth=False):
    if LOD and me.name in SKIP: return Nul()
    if LOD and me.name in PROXY: me=PROXY[me.name]
    if LOD and mt is not None and mt.name in('ig','ink','flood'): return Nul()
    o=bpy.data.objects.new(me.name,me); col.objects.link(o)
    if mt and not me.materials: me.materials.append(mt)
    if mw is not None: o.matrix_world=mw
    if smooth:
        for p in me.polygons: p.use_smooth=True
    return o
def T(x,y,z): return M.Translation((x,y,z))
def basis(o,u,v):  # u right, v down on a panel; normal faces the crew
    u=V(u).normalized(); v=V(v); v=(v-u*v.dot(u)).normalized(); n=u.cross(v)*-1
    # local x=u, y=-v (up), z=n (towards the crew)
    return M(((u.x,-v.x,n.x,o[0]),(u.y,-v.y,n.y,o[1]),(u.z,-v.z,n.z,o[2]),(0,0,0,1)))
def cube(sx,sy,sz,bev=.003,seg=2,name='box'):
    if LOD: seg=1 if seg<3 else 2; bev=0 if max(sx,sy,sz)<.22 else bev
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts)
    if bev: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(sx,sy,sz)*.45),segments=seg,affect='EDGES',profile=.5)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); return me
def box(mw,x,y,z,sx,sy,sz,mt,bev=.003,rot=None): 
    m=mw@T(x,y,z)
    if rot is not None: m=m@rot
    return link(cube(sx,sy,sz,bev),mt,m,False)
def lathe(prof,mt,mw,n=32,smooth=True,name='lathe'):  # profile of (r,z) about local z
    if LOD: n=max(10,min(28,int(n*.55)))
    vs=[];fs=[]
    for r,z in prof:
        for i in range(n): a=i*math.tau/n; vs.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n): k=(i+1)%n; fs.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); me.update()
    o=link(me,mt,mw)
    if smooth:
        for p in me.polygons: p.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(35))
    return o
def tube(pts,r,mt,res=6,cyc=False,smooth=True):
    if LOD: res=1 if r>.006 else 0
    c=bpy.data.curves.new('tube','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.resolution_u=3 if LOD else 8; c.use_fill_caps=True
    s=c.splines.new('NURBS' if smooth else 'POLY'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    if smooth: s.order_u=min(4,len(pts)); s.use_endpoint_u=True
    s.use_cyclic_u=cyc; o=bpy.data.objects.new('tube',c); col.objects.link(o); c.materials.append(mt); return o
def rnd(poly,r,n=8):  # round the corners of a polygon
    o=[];N=len(poly); r=r if isinstance(r,(list,tuple)) else [r]*N
    for i in range(N):
        p=V(poly[i]);a=(V(poly[i-1])-p);b=(V(poly[(i+1)%N])-p);la,lb=a.length,b.length;a/=la;b/=lb;th=a.angle(b);d=min(r[i]/math.tan(th/2),la*.45,lb*.45);q=p+a*d;s=p+b*d
        for k in range(n+1):
            t=k/n;o.append((q*(1-t)**2+p*2*t*(1-t)+s*t*t))
    return o
def off(poly,d):  # offset a closed outline outwards (d>0) for an anticlockwise polygon
    N=len(poly);o=[]
    ar=sum(poly[i].x*poly[(i+1)%N].y-poly[(i+1)%N].x*poly[i].y for i in range(N)); sg=1 if ar>0 else -1
    for i in range(N):
        t=(V(poly[(i+1)%N])-V(poly[i-1]));t=t.normalized() if t.length>1e-9 else V((1,0));o.append(V((poly[i].x+t.y*d*sg,poly[i].y-t.x*d*sg)))
    return o
def sheet(loops,mw,mt,ext=.003,bev=.0008,z=0):  # flat plate with holes
    if LOD: bev=0; loops=[lp[::2] if len(lp)>24 else lp for lp in loops]
    c=bpy.data.curves.new('sheet','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=1; c.resolution_u=1
    for lp in loops:
        s=c.splines.new('POLY'); s.points.add(len(lp)-1); s.use_cyclic_u=True
        for p,q in zip(s.points,lp): p.co=(q[0],q[1],0,1)
    o=bpy.data.objects.new('sheet',c); col.objects.link(o); c.materials.append(mt); o.matrix_world=mw@T(0,0,z); return o
def quad(mw,x0,y0,x1,y1,z,mt):  # textured face, uv 0..1, local coords y up
    if LOD: return Nul()
    me=bpy.data.meshes.new('quad'); me.from_pydata([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[],[(0,1,2,3)]); uv=me.uv_layers.new()
    for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[i].uv=c
    return link(me,mt,mw)
# shared small parts
def mjoin(parts):  # parts: list of (mesh, matrix, slot)
    bm=bmesh.new()
    for me,mx,sl in parts:
        b2=bmesh.new(); b2.from_mesh(me); b2.transform(mx)
        t=bpy.data.meshes.new('t'); 
        for f in b2.faces: f.material_index=sl
        b2.to_mesh(t); b2.free(); bm.from_mesh(t)
    me=bpy.data.meshes.new('part'); bm.to_mesh(me); bm.free(); return me
def lm(prof,n=20):
    vs=[];fs=[]
    for r,z in prof:
        for i in range(n): a=i*math.tau/n; vs.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n): k=(i+1)%n; fs.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    me=bpy.data.meshes.new('l'); me.from_pydata(vs,[],fs); me.update(); 
    for p in me.polygons: p.use_smooth=True
    me.set_sharp_from_angle(angle=math.radians(35)); return me
def part(ps,mts):
    me=mjoin(ps)
    for m in mts: me.materials.append(m)
    return me
I=M.Identity(4)
SCREW=part([(lm([(0,.0014),(.0022,.0014),(.0029,.0006),(.003,0)],14),I,0),(cube(.0042,.0007,.0004,0),T(0,0,.0014),1),(cube(.0007,.0042,.0004,0),T(0,0,.0014),1)],[DSTEEL,MATTE])
RIVET=part([(lm([(0,.0014),(.0014,.0012),(.0026,.0006),(.003,0)],12),I,0)],[GRAY])
def toggle(t): return part([(lm([(.0062,0),(.0062,.0022),(.0055,.003),(.0036,.003),(.0036,.0058),(0,.0058)],6 if 0 else 18),I,0),(lm([(0,.0205),(.0014,.0202),(.0021,.0185),(.0019,.016),(.0012,.005),(.0012,0)],14),T(0,0,.004)@M.Rotation(t,4,'X'),0)],[STEEL])
TOGU,TOGD=toggle(-.42),toggle(.42)
def knobm():
    n=40;prof=[];return part([(lm([(.0205,0),(.0205,.003),(.0185,.005),(.0155,.006)],40),I,1),(lm([(.0148,.005),(.0142,.018),(.013,.0195),(0,.0195)],12),I,0),(cube(.007,.034,.013,.002),T(0,0,.0145),0),(cube(.0012,.015,.0006,0),T(0,.0095,.0212),2)],[KNOB,SKIRT,WHITE])
KN=knobm()
CB=part([(lm([(.0068,0),(.0068,.0025),(.005,.0035)],18),I,1),(lm([(.0042,.002),(.0042,.0105),(.0055,.0112),(.0057,.0165),(.0046,.0178),(0,.018)],18),I,0)],[BLACK,DSTEEL])
CBW=part([(lm([(.0068,0),(.0068,.0025),(.005,.0035)],18),I,1),(lm([(.0042,.002),(.0042,.0105),(.0055,.0112),(.0057,.0165),(.0046,.0178),(0,.018)],18),I,0)],[WHITE,DSTEEL])
TB=part([(cube(.018,.011,.0022,.0006),I,0),(cube(.0125,.0068,.0006,0),T(0,0,.0012),1)],[DSTEEL,TBW])
if LOD:
    for m in(SCREW,RIVET,TB): SKIP.add(m.name)
    lev=lambda a:part([(cube(.003,.003,.017,0),T(0,0,.004)@M.Rotation(a,4,'X')@T(0,0,.009),0)],[STEEL])
    PROXY[TOGU.name]=lev(-.42); PROXY[TOGD.name]=lev(.42)
    PROXY[KN.name]=part([(lm([(.0205,0),(.0205,.004),(.0148,.006),(.014,.018),(0,.019)],12),I,0)],[KNOB]); PROXY[CB.name]=part([(lm([(.0045,0),(.005,.0165),(0,.018)],7),I,0)],[BLACK]); PROXY[CBW.name]=PROXY[CB.name]
def put(me,mw,x,y,z=0,rz=0,s=1): return link(me,None,mw@T(x,y,z)@M.Rotation(rz,4,'Z')@M.Scale(s,4))
def jput(me,mw,x,y,z=0): return put(me,mw,x,y,z,random.uniform(-.05,.05))
def bezel(mw,x,y,w,h,b,d,mt=None,r=.003):
    o=[V((x-w/2-b,y-h/2-b)),V((x+w/2+b,y-h/2-b)),V((x+w/2+b,y+h/2+b)),V((x-w/2-b,y+h/2+b))];i=[V((x-w/2,y-h/2)),V((x+w/2,y-h/2)),V((x+w/2,y+h/2)),V((x-w/2,y+h/2))]
    sheet([rnd(o,r,4),rnd(i,r*.5,3)],mw,mt or GRAYD,d/2,.0006,d/2)
def inst(mw,x,y,w,h,img,b=.004,d=.006,glass=True):
    bezel(mw,x,y,w,h,b,d); quad(mw,x-w/2,y-h/2,x+w/2,y+h/2,.0006,mat('f_'+img,img=img+'.png',rough=.6))
    if glass: quad(mw,x-w/2,y-h/2,x+w/2,y+h/2,d*.72,IG)
live={}
ST=int(A.get('st',0)); ctl={}
TOGM=toggle(0.0)
def dirof(p): return [round(math.degrees(math.atan2(p.x,p.y)),3),round(math.degrees(math.atan2(p.z,math.hypot(p.x,p.y))),3),round(p.length,4)]
def op(name,mw,x,y,z=.01): ctl[name]=dirof(mw@V((x,y,z)))
def optog(name,mw,x,y,z=.0004): op(name,mw,x,y); random.uniform(-.05,.05); put((TOGU,TOGM,TOGD)[ST],mw,x,y,z,0,1.12)
def btn(name,mw,x,y,m):
    op(name,mw,x,y); d=-.0035 if ST==1 else 0; box(mw,x,y,.003,.0235,.0235,.006,DSTEEL,.001); box(mw,x,y,.0085+d,.0185,.0185,.007,m,.0018)
def mark(name,mw,x,y,w,h,z=.002):  # where a live display goes: corner, right and up vectors in the eye frame
    live[name]=[list(mw@V((x-w/2,y-h/2,z))),list(mw.to_3x3()@V((w,0,0))),list(mw.to_3x3()@V((0,h,0)))]
