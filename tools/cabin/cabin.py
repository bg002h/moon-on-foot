import bpy, bmesh, math, json, sys, random
from mathutils import Vector as V, Matrix as M, noise
random.seed(7)
A=dict(a.split('=') for a in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; col=sc.collection
lay=json.load(open('tex/lay.json')); U=.788e-3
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
    if LOD: seg=1 if seg<3 else 2; bev=0 if max(sx,sy,sz)<.03 else bev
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
# ---------- panels 1 and 2
W,H=1015*U,805*U; CX=.72; PY=.545
P=basis((CX-W/2,PY,.372),(1,0,0),(0,.0,-1))  # origin top left
def pu(x,y): return x*U,-y*U
box(P,W/2,-H/2,-.011,W+.004,H+.004,.02,GRAY,.002)
pm=mat('p12',img='p12.png',bump='p12_b.png',rough=.5,noise_=.1,scale=26,nb=.18,bs=.5); quad(P,0,-H,W,0,.0002,pm)
for x,y in lay['scr']: put(SCREW,P,*pu(x,y),.0003,random.random()*3)
for i,(x,y) in enumerate(lay['tog']):
    up=random.random()<.6; nm={(157,725):'engArm',(211,725):'thrCont'}.get((x,y))
    if nm: optog(nm,P,*pu(x,y))
    else: jput(TOGU if up else TOGD,P,*pu(x,y),.0004)
for x,y,r in lay['knob']: put(KN,P,*pu(x,y),.0004,random.uniform(-1.4,1.4),r/28)
for x,y in lay['talk']: put(TB,P,*pu(x,y),.001)
for x in (289,845): inst(P,*pu(x,60),212*U,90*U,'cw',.004,.005)
for x in (87.5,930): inst(P,*pu(x,345),106*U,102*U,'xp',.0115,.0135)
for x,y in((317,336),(389,336),(460,336),(637,195),(702,195),(766,197),(838,197),(768,348),(836,348)): inst(P,*pu(x,y),50*U,98*U,'meter',.0065,.011)
inst(P,*pu(932,200),24*U,98*U,'meter',.006,.009)
# tape meters: altitude and its rate (live), thrust to weight
for n,x,w in(('tape',365,104),('tw',442,34)):
    bezel(P,*pu(x,508),w*U,128*U,.007,.012); a=pu(x,508); quad(P,a[0]-w*U/2,a[1]-64*U,a[0]+w*U/2,a[1]+64*U,.0006,mat('tp'+n,(.012,.012,.013),.6) if n=='tape' else mat('twm',img='meter.png',rough=.6)); quad(P,a[0]-w*U/2,a[1]-64*U,a[0]+w*U/2,a[1]+64*U,.009,IG); mark(n,P,a[0],a[1],w*U,128*U)
for n,x,y,w,h in(('timer',88,187,150,24),('event',234,192,84,24)): bezel(P,*pu(x,y),w*U,h*U,.0025,.002); a=pu(x,y); quad(P,a[0]-w*U/2,a[1]-h*U/2,a[0]+w*U/2,a[1]+h*U/2,.0006,mat('tm'+n,(.01,.02,.02),.25)); mark(n,P,a[0],a[1],w*U,h*U)
def octo(r): return [V((r*math.cos((i+.5)*math.pi/4),r*math.sin((i+.5)*math.pi/4))) for i in range(8)]
for n,x,y in(('ball1',185,527),('ball2',835,525)):
    a=pu(x,y); Q=P@T(a[0],a[1],0); sheet([octo(100*U),octo(78*U)],Q,GRAY,.004,.001,.004); sheet([octo(78*U),[V((38*U*math.cos(-t*math.tau/40),38*U*math.sin(-t*math.tau/40))) for t in range(40)]],Q,BLACK,.0015,.0004,.0035)
    lathe([(39*U,.006),(36*U,.004),(36*U,-.03)],BLACK,Q,40); lathe([(0,-.024),(.04,-.024)],MATTE,Q,24)
    for i in range(36): t=i*math.tau/36; box(Q@M.Rotation(t,4,'Z'),0,(44 if i%3 else 46)*U,.0053,.0008,(5 if i%3 else 9)*U,.0004,WHITE if i%9 else RED,0)
    for ang,w,h in((0,66*U,11*U),(math.pi,66*U,11*U),(-math.pi/2,66*U,11*U)): box(Q@M.Rotation(ang,4,'Z'),0,62*U,.0055,w,h,.0008,WHITE,0)
    for i in range(8): t=(i+.0)*math.pi/4; put(SCREW,Q,86*U*math.cos(t),86*U*math.sin(t),.009)
    lathe([(0,.008),(70*U,.0075)],IG,Q,40); mark(n,P,a[0],a[1],72*U,72*U,-.002)
a=pu(397,646); lathe([(.0135,0),(.0135,.004),(.0115,.005)],STEEL,P@T(*a,0)); lathe([(.0112,.003),(.0108,.008),(.009,.0095),(0,.0098)],RED,P@T(*a,0)); a=pu(453,646); op('abortStage',P,*a); box(P,*a,.004,.022,.022,.008,DSTEEL,.001); box(P,*a,.0085-(.0013 if ST==1 else 0),.018,.018,.004,RED,.002)
for x,y in((40,455),(966,455)): a=pu(x,y); box(P,*a,.003,.022,.021,.007,DSTEEL,.001); box(P,*a,.0065,.018,.017,.003,RED,.001)
def dome(Q,x,y,m): lathe([(.0155,0),(.0155,.0025),(.0138,.003)],DSTEEL,Q@T(x,y,0)); lathe([(.0135,.0025),(.012,.006),(.007,.0085),(0,.0092)],m,Q@T(x,y,0))
BLIT=mat('blit',(.02,.2,.8),.22,coat=.8,emit=(.05,.35,1),es=9); op('contact',P,*pu(237,298)); dome(P,*pu(237,298),BLIT if ST==1 else BLUEL)
# ---------- panel 3, sloping back towards the crew
W3,H3=1085*U,190*U; p0=P@V((-.027,-H-.004,.004)); P3=basis(p0,(1,0,0),(0,-.8,-.6))
box(P3,W3/2,-H3/2,-.011,W3+.004,H3+.004,.02,GRAY,.002); quad(P3,0,-H3,W3,0,.0002,mat('p3',img='p3.png',bump='p3_b.png',rough=.5,noise_=.1,scale=26,nb=.18,bs=.5))
for x,y in lay['t3']:
    up=random.random()<.6; nm={455:'mode',290:'ovrd'}.get(x) if y>80 else None
    if nm: optog(nm,P3,*pu(x,y))
    else: jput(TOGU if up else TOGD,P3,*pu(x,y),.0004)
for x,y,r in lay['k3']: put(KN,P3,*pu(x,y),.0004,random.uniform(-1.4,1.4),r/28)
for x in(10,120,240,352,362,460,552,562,680,796,808,900,990,1074):
    for y in(5,185): put(SCREW,P3,*pu(x,y),.0003,random.random()*3)
dome(P3,*pu(980,42),BLUEL); inst(P3,*pu(608,55),28*U,72*U,'meter',.004,.006); a=pu(212,52); lathe([(.024,0),(.024,.003),(.0205,.0045)],DSTEEL,P3@T(*a,0),40); lathe([(.0202,.003),(.0195,.006),(.0095,.0065),(.009,.004)],BLACK,P3@T(*a,0),40); lathe([(.0088,.004),(.0082,.0085),(0,.009)],WHITE,P3@T(*a,0))
# ---------- panel 4: guidance computer display and keyboard
d0=P3@V((W3/2-.21,-H3-.012,-.012)); P4=basis(d0,(1,0,0),(0,-.42,-.9)); W4,H4=.42,.245
box(P4,W4/2,-H4/2,-.03,W4,H4,.058,GRAY,.004)
D=P4@T(.105,-.012,0); box(D,.105,-.108,.004,.208,.214,.012,GRAY,.003)
D=D@T(0,0,.0101)
inst(D,.0555,-.052,.082,.088,'annun',.003,.004)
bezel(D,.1535,-.052,.084,.09,.004,.005); quad(D,.1115,-.097,.1955,-.007,.0004,mat('dskyg',(.012,.03,.022),.12,coat=1)); mark('dsky',D,.1535,-.052,.084,.09,.0012)
kx=[.0165+i*.0296 for i in range(7)]
def key(x,y,i):
    d=-.0062 if ST==1 else 0; ctl['k:'+names[i]]=dirof(D@V((x,y,.012)))
    link(cube(.0255,.0255,.012,.0028),BLACK,D@T(x,y,.006+d)); quad(D,x-.011,y-.011,x+.011,y+.011,.01205+d,mat(f'k{i}',img=f'k{i}.png',rough=.45))
cols=[['VERB','NOUN'],['+','-','0'],['7','4','1'],['8','5','2'],['9','6','3'],['CLR','PRO','KEY REL'],['ENTR','RSET']]
names=['VERB','NOUN','+','-','0','7','4','1','8','5','2','9','6','3','CLR','PRO','KEY REL','ENTR','RSET']
for i,cl_ in enumerate(cols):
    for j,k in enumerate(cl_): key(kx[i],-.118-(j+(0 if len(cl_)==3 else .5))*.0296,names.index(k))
for x in(.006,.105,.204):
    for y in(-.004,-.21): put(SCREW,D,x,y,.0002,1)
for x in(.045,.375):
    box(P4,x,-.09,.001,.055,.15,.003,SHELL,.001)
    for y in(-.045,-.095,-.14): jput(TOGU,P4,x,y,.003)
    for y in(-.022,-.16): put(SCREW,P4,x-.018,y,.0026); put(SCREW,P4,x+.018,y,.0026)
box(P4,W4/2,-H4-.05,-.05,W4+.16,.12,.06,GRAY,.006,M.Rotation(.45,4,'X'))
# ---------- windows
def ray(tx,tz,c,n): d=V((tx,1,tz)); return d*(V(c).dot(n)/d.dot(n))
def window(s):  # s=+1 commander (left), -1 mirrored to the right
    mir=M.Identity(4) if s>0 else M(((-1,0,0,2*CX),(0,1,0,0),(0,0,1,0),(0,0,0,1)))
    c=V((-.04,.40,-.02)); n=V((-.26,1,-.2)).normalized(); u=V((1,0,0)); u=(u-n*u.dot(n)).normalized(); v=n.cross(u)*-1; v=v if v.z>0 else -v; k=u.cross(v)
    B=M(((u.x,v.x,k.x,c.x),(u.y,v.y,k.y,c.y),(u.z,v.z,k.z,c.z),(0,0,0,1)));Bi=B.inverted()
    def pl(t): q=Bi@ray(*t,c,n); return V((q.x,q.y))
    B=mir@B; glass=rnd([pl(t) for t in((-.93,.74),(.565,.72),(.31,-.90))],[.055,.05,.05],10)
    outer=[pl(t) for t in((-3.4,2.3),(.70,2.3),(.70,-1.6),(-3.4,-1.6))]
    sheet([outer,glass],B,GRAY,.004,.001,-.012)               # bulkhead skin
    fr=off(glass,.044); sheet([fr,off(glass,.006)],B,GRAY,.0045,.002,-.003)  # riveted frame
    sheet([off(glass,.012),off(glass,-.0015)],B,GRAYD,.004,.0015,.0035); 
    for z,t in((-.02,.004),(-.045,.012)): sheet([off(glass,.012),off(glass,0 if z>-.03 else -.001)],B,BLACK if z>-.03 else GRAYD,t,.0005,z)
    mid=off(glass,.029); L=0
    for i in range(len(mid)):
        a,b=mid[i],mid[(i+1)%len(mid)];d=(b-a).length;L+=d
        if d<1e-6: continue
        while L>.021: L-=.021; q=b-(b-a)*(L/d); put(RIVET,B,q.x,q.y,.002)
    sheet([off(glass,.004)],B,GLASS,.0004,0,-.018); sheet([off(glass,.004)],B,GLASS,.0004,0,-.042)
    if s>0:  # landing point designator, etched on the panes
        ink=mat('ink',(.75,.74,.66),.7)
        def bar(t0,t1,w):
            a,b=pl(t0),pl(t1);d=b-a;m=B@T((a.x+b.x)/2,(a.y+b.y)/2,-.0172)@M.Rotation(math.atan2(d.y,d.x),4,'Z');link(cube(d.length,w,.0003,0),ink,m)
        tn=lambda g:-math.tan(math.radians(g))
        bar((0,tn(4)),(0,tn(36)),.0007)
        for g in range(4,37,2): w=.028 if g%10==0 else .012; bar((-w,tn(g)),(w,tn(g)),.0007)
        for g in(10,20,30):
            f=bpy.data.curves.new('t','FONT'); f.body=str(g); f.size=.0085; f.align_x='LEFT'; f.align_y='CENTER'; q=pl((.036,tn(g))); o=bpy.data.objects.new('t',f); col.objects.link(o); f.materials.append(ink); o.matrix_world=B@T(q.x,q.y,-.017)
    # slanted light shield running along the window's lower edge
    a=mir@ray(-1.55,.50,c+V((0,-.055,0)),n); b=mir@ray(.52,-1.18,c+V((0,-.02,0)),n); d=(b-a); Ln=d.length; x=d.normalized(); nn=(mir.to_3x3()@n)*-1; y=nn.cross(x).normalized(); y=y if y.z<0 else -y; nn=x.cross(y); nn=nn if nn.y<0 else -nn
    G=M(((x.x,y.x,nn.x,a.x),(x.y,y.y,nn.y,a.y),(x.z,y.z,nn.z,a.z),(0,0,0,1)))
    box(G,Ln/2,.045,-.03,Ln,.1,.004,SHELL,.001); box(G,Ln/2,-.004,-.012,Ln,.006,.05,GRAY,.002); box(G,Ln/2,.096,-.012,Ln,.006,.05,GRAY,.002)
    tube([G@V((0,-.007,.014)),G@V((Ln,-.007,.014))],.006,GRAY,4,smooth=False)
    for i in range(4): box(G,Ln*(.1+i*.265),.046,-.012,.004,.096,.044,GRAY,.001)
    for i in range(16):
        for yy in(-.0,.092): put(RIVET,G,Ln*(i+.5)/16,yy+.004,.0135)
    box(G,Ln*.74,.05,.004,.06,.045,.05,GRAY,.004); box(G,Ln*.86,.02,.0,.02,.03,.02,DSTEEL,.002)
    return G,Ln
GL,LnL=window(1); GR_,LnR=window(-1)
# ---------- the rest of the forward wall, cylinder shell, floor
CZ,R=-.45,1.19
back=T(0,.62,0)@M.Rotation(math.pi/2,4,'X')
link(cube(.68,.02,.5,.004),GRAY,T(CX,.605,.60)); link(cube(1.4,.02,.4,.004),GRAY,T(CX,.606,.69)); link(cube(.74,.05,.03,.006),GRAY,T(CX,.575,.395)); link(cube(.66,.02,.5,.004),SHELL,T(CX,.63,-.2)); link(cube(.72,.02,.5,.004),SHELL,T(CX,.60,-.6)); link(cube(1.7,.02,.8,.004),SHELL,T(CX,.60,-1.24))
def shell(y0,y1,r,a0,a1,mt,n=64,ny=8,flip=False,box_=False):
    vs=[];fs=[]
    for j in range(ny+1):
        for i in range(n+1): a=a0+(a1-a0)*i/n; vs.append((CX+r*math.cos(a),y0+(y1-y0)*j/ny,CZ+r*math.sin(a)))
    for j in range(ny):
        for i in range(n): k=j*(n+1)+i; fs.append((k,k+1,k+n+2,k+n+1))
    me=bpy.data.meshes.new('shell'); me.from_pydata(vs,[],fs); return link(me,mt,None,True)
dg=math.radians
shell(-.72,.36,R,dg(-60),dg(240),SHELL,120)
shell(-.72,.36,R-.035,dg(38),dg(142),CREAM,60); shell(.36,.60,R-.035,dg(62),dg(118),CREAM,40)        # perforated ceiling liner
for y in(-.70,-.44,-.18,.08,.30):   # ring frames
    for a0,a1 in((-60,36),(144,240)):
        shell(y-.003,y+.003,R-.04,dg(a0),dg(a1),GRAY,60,1); shell(y-.016,y+.016,R-.042,dg(a0),dg(a1),GRAY,60,1)
        n=40
        vs=[];fs=[]
        for i in range(n+1):
            a=dg(a0+(a1-a0)*i/n)
            for r in(R,R-.042): vs.append((CX+r*math.cos(a),y,CZ+r*math.sin(a)))
        for i in range(n): fs.append((2*i,2*i+1,2*i+3,2*i+2))
        me=bpy.data.meshes.new('rib'); me.from_pydata(vs,[],fs); link(me,GRAY)
        for i in range(0,44): a=dg(a0+(a1-a0)*(i+.5)/44); link(RIVET,None,M(((0,-math.sin(a),-math.cos(a),CX+(R-.0425)*math.cos(a)),(1,0,0,y+random.choice((-.009,.009))),(0,math.cos(a),-math.sin(a),CZ+(R-.0425)*math.sin(a)),(0,0,0,1))))
for a in list(range(-50,36,14))+list(range(150,236,14)):  # stringers
    a=dg(a); link(cube(.012,1.04,.02,.002),GRAY,M(((-math.sin(a),0,math.cos(a),CX+(R-.01)*math.cos(a)),(0,1,0,-.2),(math.cos(a),0,math.sin(a),CZ+(R-.01)*math.sin(a)),(0,0,0,1))))
link(cube(2.2,1.4,.03,.002),GRAYD,T(CX,-.1,-1.52))
for i in range(6): link(cube(1.7,.012,.006,.002),GRAY,T(CX,-.6+i*.2,-1.503))
for i in range(5): link(cube(.05,.09,.004,.001),mat('velcro',(.02,.05,.1),.95),T(CX-.6+i*.3,.3-(i%2)*.3,-1.503))
# lip where the ceiling liner meets the front, and floodlight recesses
tube([(CX+(R-.045)*math.cos(dg(a)),.585,CZ+(R-.045)*math.sin(dg(a))) for a in range(64,117,4)],.014,CREAMP,6)
lights=[]
FL=mat('flood',(.9,.9,.85),.5,emit=(1,.93,.8),es=float(A.get('flood',0)))
for a in(72,108,54,126):
    a=dg(a); Q=M(((-math.sin(a),0,-math.cos(a),CX+(R-.042)*math.cos(a)),(0,1,0,.30),(math.cos(a),0,-math.sin(a),CZ+(R-.042)*math.sin(a)),(0,0,0,1)))
    box(Q,0,0,0,.17,.075,.01,GRAYD,.003); box(Q,0,0,.0045,.135,.045,.006,MATTE,.001); box(Q,0,0,.0085,.125,.036,.002,FL,.0005)
# overhead docking window above the commander
a=dg(125); Q=M(((-math.sin(a),0,-math.cos(a),CX+(R-.045)*math.cos(a)),(0,1,0,.02),(math.cos(a),0,-math.sin(a),CZ+(R-.045)*math.sin(a)),(0,0,0,1)))
o=[V(p) for p in((-.095,-.17),(.095,-.17),(.095,.17),(-.095,.17))]; sheet([rnd(off(o,.05),.05),rnd(o,.035)],Q,GRAY,.008,.003,.006); sheet([rnd(off(o,.012),.04),rnd(off(o,-.004),.035)],Q,GRAYD,.006,.002,.014); sheet([rnd(off(o,.005),.035)],Q,mat('dg',(.004,.004,.005),.04,coat=1),.001,0,.004)
for i in range(26): t=i*math.tau/26; x,y=.118*math.copysign(min(1,abs(math.cos(t))*1.35),math.cos(t)),.193*math.copysign(min(1,abs(math.sin(t))*1.35),math.sin(t)); put(RIVET,Q,x,y,.0165)
for i in range(9): box(Q,0,-.12+i*.03,.0095,.05 if i%4 else .1,.0009,.0004,WHITE,0)
# ---------- alignment telescope and its copper guard
ax=CX-.01; lathe([(.0,.0),(.075,.0),(.08,.02),(.08,.06),(.06,.075),(.06,.2),(.085,.21),(.085,.24)],GRAY,T(ax,.40,.44),40)
lathe([(0,0),(.012,0),(.03,.012),(.05,.02),(.055,.04),(.055,.09),(.045,.1)],BLACK,T(ax,.385,.335)@M.Rotation(dg(62),4,'X'),40); lathe([(0,.001),(.014,.001),(.016,-.004),(.026,-.004),(.03,.004)],mat('eyep',(.1,.08,.04),.12,.3,coat=1),T(ax,.383,.332)@M.Rotation(dg(62),4,'X'),32)
g=lambda pts:[(ax+x,y,z) for x,y,z in pts]
tube(g([(-.045,.36,.52),(-.05,.34,.46),(-.062,.325,.38),(-.066,.32,.31),(-.04,.315,.262),(.0,.315,.25),(.04,.315,.262),(.066,.32,.31),(.062,.325,.38),(.05,.34,.46),(.045,.36,.52)]),.0085,COPPER)
tube(g([(-.105,.40,.60),(-.107,.38,.5),(-.108,.36,.4),(-.10,.345,.31),(-.075,.34,.262),(-.03,.335,.245)]),.009,COPPER); tube(g([(.105,.40,.60),(.107,.38,.5),(.108,.36,.4),(.10,.345,.31),(.075,.34,.262),(.03,.335,.245)]),.009,COPPER)
for s in(-1,1): tube(g([(s*.105,.40,.62),(s*.107,.38,.5),(s*.1077,.366,.42)]),.0115,BLACK)
box(I,ax-.11,.375,.50,.045,.03,.07,GRAYD,.004); box(I,ax,.42,.60,.30,.16,.05,CREAMP,.012)
# ---------- side consoles, armrests, hand controllers
def console(s,panel,dedA):
    X=lambda x: x if s>0 else 2*CX-x
    cx=X(.02); B=T(cx,.30,-.56)
    box(B,0,-.02,0,.50,.27,.13,GRAY,.006); box(B,0,-.158,.008,.51,.008,.125,WHITE if s>0 else GRAY,.003)
    for x in(-.225,0,.225):
        for z in(-.04,.05): link(SCREW,None,B@T(x,-.1625,z)@M.Rotation(math.pi/2,4,'X')@M.Scale(1.5,4))
    Q=basis(B@V((-.22,.10,.115)),(1,0,0),(0,-.9,-.42)); w,h=560*U,190*U; box(Q,w/2,-h/2,-.02,w+.01,h+.01,.04,GRAY,.004)
    if panel:
        quad(Q,0,-h,w,0,.0004,mat('p5',img='p5.png',bump='p5_b.png',rough=.5,noise_=.1,scale=26))
        for x,y in lay['p5']:
            nm={46:'start',140:'stop',233:'rate',326:'xtrans'}.get(int(x)) if y>100 else None
            if nm=='rate': optog(nm,Q,*pu(x,y))
            elif nm: random.uniform(-.05,.05); btn(nm,Q,*pu(x,y),RED if nm=='stop' else WHITE)
            else: jput(TOGU,Q,*pu(x,y),.0004)
    else:
        for i in range(4):
            for j in range(5): link(cube(.0225,.017,.01,.002),BLACK,Q@T(.13+j*.029,-.03-i*.024,.004))
        bezel(Q,.33,-.04,.1,.03,.004,.004,BLACK)
    for x in(-.255,.25): lathe([(0,0),(.016,0),(.0165,.008),(.0165,.15),(.013,.165),(.006,.172),(0,.173)],ORANGE,B@T(x,-.05,.07),24)
    box(B,-.17 if s>0 else .17,-.02,.115,.055,.05,.11,GRAY,.005)
    # wiring under the console
    for k in range(9): r=random.uniform(-.01,.01);tube([B@V((-.24,-.10+k*.004,-.085+r)),B@V((-.1,-.105+r,-.092-k*.002)),B@V((.08,-.1+r,-.088+r)),B@V((.21,-.09,-.095)),B@V((.262,-.08+k*.004,-.05)),B@V((.268,-.02,.05))],.0036,KAP if k%3 else WIRE,3)
    for x in(-.18,-.05,.08,.2): lathe([(.017,-.006),(.018,0),(.017,.006)],mat('clamp',(.5,.5,.48),.4,.6),B@T(x,-.1,-.09)@M.Rotation(math.pi/2,4,'Y'),16)
console(1,True,0); console(-1,False,1)
def stickc(x,y,z,yaw=0):   # attitude controller grip
    Q=T(x,y,z)@M.Rotation(yaw,4,'Z'); box(Q,0,0,-.05,.11,.13,.05,GRAYD,.01); lathe([(.045,-.028),(.044,-.018),(.03,-.012),(.028,.0)],IVORY,Q,32)
    if x<CX: ctl['aca']=dirof(V((x,y,z+.07)))
    n0=set(bpy.data.objects); lathe([(.013,0),(.0145,.02),(.0165,.05),(.0175,.08),(.016,.108),(.011,.122),(.004,.127),(0,.1272)],IVORY,Q@M.Rotation(-.12,4,'X')@M.Scale(1.25,4,(0,1,0)),32); box(Q,0,-.021,.095,.008,.006,.022,RED,.002)
    if x<CX:
        for o in set(bpy.data.objects)-n0: o.visible_camera=False; o.hide_render=bool('probe' in A)
stickc(.375,.20,-.50); stickc(2*CX-.375,.20,-.50)
box(I,.375,.245,-.60,.16,.2,.06,WHITE,.008)
def thrust(x,s):   # throttle: blue bellows and T handle
    Q=T(x,.10,-.50)@M.Rotation(dg(78),4,'X')@M.Rotation(s*.35,4,'Y'); box(Q,0,0,-.05,.14,.14,.08,GRAY,.01); pr=[]
    for i in range(12): r=.052-i*.0026; pr+=[(r,.0+i*.0055),(r-.006,.00275+i*.0055)]
    n0=set(bpy.data.objects); lathe(pr+[(.01,.066),(.0085,.09)],BLUE,Q,36); box(Q,0,0,.1,.024,.095,.026,IVORY,.012)
    if s>0:
        ctl['ttca']=dirof(Q@V((0,0,.07))); ctl['ttcaQ']=[list(r) for r in Q]
        for o in set(bpy.data.objects)-n0: o.visible_camera=False; o.hide_render=bool('probe' in A)
thrust(-.36,1); thrust(2*CX+.36,-1); box(I,2*CX-.375,.1,-.37,.17,.03,.11,IVORY,.008)
for s in(-1,1): tube([(2*CX-.375+s*.07,.11,-.41),(2*CX-.375+s*.07,.13,-.5)],.007,STEEL,smooth=False)
# ---------- side walls: circuit breakers (five tiers) and lower side panel
def side(s):
    for r in range(5):
        t=dg(8+r*11); z=-.285+r*.086; rad=R-.15; xw=CX-s*(math.sqrt(max(0,rad**2-(z-CZ)**2))+.0); w,h=900*U*1.02,.078
        n=V((s*math.cos(dg(-14+r*12)),0,-math.sin(dg(-14+r*12)))); dn=V((0,1,0)).cross(n); dn=dn if dn.z<0 else -dn
        org=V((xw,.17,z+.04)) if s<0 else V((xw,-.17-w+.34-.0,z+.04))
        u=V((0,1,0)) if s>0 else V((0,-1,0)); 
        if s>0: org=V((xw,-.52,z+.04))
        else: org=V((xw,-.52+w,z+.04))
        Q=basis(org,u,dn)
        if (Q.to_3x3()@V((0,0,1))).x*s<0: Q=Q@M.Identity(4)
        box(Q,w/2,-h/2,-.012,w+.006,h+.004,.022,GRAY,.002); quad(Q,0,-h+.002,w,0,.0002,mat(f'cb{r}{s}',img=f'cb{r}.png',bump=f'cb{r}_b.png',rough=.5,noise_=.1,scale=26))
        for i in range(18): x=(26+i*50)*w/900; put(CB if random.random()<.82 else CBW,Q,x,-50/74*h,.0004)
        for i in range(8): put(SCREW,Q,.012+i*(w-.024)/7,-.004,.0003)
    w,h=.62,.245; Q=basis((CX-s*(R-.10),-.50 if s>0 else -.50+w,-.40),(0,s,0),(s*.12,0,-.99)); box(Q,w/2,-h/2,-.02,w+.01,h+.01,.04,GRAY,.004); quad(Q,0,-h,w,0,.0004,mat(f'p8{s}',img='p8.png',bump='p8_b.png',rough=.5,noise_=.1,scale=26))
    for i8,(x,y) in enumerate(lay['p8']): optog('masterArm',Q,x*w/760,-y*h/300) if s>0 and i8==3 else (put(KN,Q,x*w/760,-y*h/300,.0004,random.uniform(-1,1),.95) if y>200 else jput(TOGU,Q,x*w/760,-y*h/300,.0004))
    # suit hoses: ribbed, one with a blue and one with a red fitting
    for k in(0,1):
        x0=CX-s*(R-.12-k*.0); pts=[(x0,-.62-k*.09,-.5),(x0+s*.1,-.55-k*.1,-.62),(x0+s*.17,-.4-k*.1,-.85),(x0+s*.1,-.3-k*.12,-1.1),(x0+s*.12,-.5-k*.1,-1.3)]; tube(pts,.021,HOSE,8)
        lathe([(.0,.0),(.026,0),(.03,.01),(.03,.035),(.022,.045)],BLUEL if k else mat('redf',(.4,.02,.02),.35,coat=.3),T(x0,-.62-k*.09,-.52),24)
    # netting bags and stowed cloth
    for yy,zz,sy,sz in((-.05,-1.12,.42,.34),(-.52,-.92,.26,.4)):
        me=cube(.12,sy,sz,.04,4); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=5,use_grid_fill=True)
        for v in bm.verts: v.co+=noise.noise_vector(v.co*9+V((s,yy,0)))*.016
        bm.to_mesh(me); bm.free(); link(me,CLOTH,T(CX-s*(R-.28),yy,zz),True)
side(1); side(-1)
# ---------- forward hatch
Hc=T(CX,.585,-1.02); o=[V(p) for p in((-.40,-.40),(.40,-.40),(.40,.36),(-.40,.36))]; FQ=Hc@M.Rotation(math.pi/2,4,'X')
sheet([rnd(o,.07)],FQ,GRAY,.008,.004,.012); sheet([rnd(off(o,.03),.09),rnd(off(o,.012),.075)],FQ,GRAYD,.012,.003,.01); sheet([rnd([V(p) for p in((-.13,-.13),(.13,-.13),(.13,.12),(-.13,.12))],.01)],FQ,GRAY,.004,.001,.024)
for x in(-.3,-.2,.2,.3): box(FQ,x,0,.028,.006,.7,.02,GRAY,.002)
for y in(-.24,-.15,.17,.27): box(FQ,0,y,.028,.72,.006,.02,GRAY,.002)
for x in(-.3,.3): lathe([(0,.05),(.02,.05),(.045,.044),(.055,.03),(.058,.01)],GRAY,FQ@T(x,-.08,.012),32); box(FQ,x,-.14,.05,.02,.13,.012,GRAY,.004)
for i in range(11):
    for y in(-.122,.112): put(RIVET,FQ,-.12+i*.024,y,.0285)
# ---------- behind the crew: engine cover, equipment, stowage
link(cube(1.5,1.3,.04,.004),GRAYD,T(CX,-1.36,-1.05)); link(cube(1.75,.03,2.2,.004),SHELL,T(CX,-2.0,-.5))
for s in(-1,1): link(cube(.03,1.3,2.2,.004),SHELL,T(CX+s*.86,-1.36,-.45)); link(cube(.34,.03,2.3,.004),GRAY,T(CX+s*1.02,-.72,-.45))
link(cube(1.75,1.3,.03,.004),CREAM,T(CX,-1.36,.62)); link(cube(1.7,.03,.45,.004),GRAY,T(CX,-.70,-1.28))
lathe([(0,.62),(.30,.62),(.37,.58),(.39,.5),(.39,0)],CREAMP,T(CX,-1.30,-1.05),64)
for i in range(16): t=i*math.tau/16; link(cube(.02,.05,.5,.003),CREAMP,T(CX+.392*math.cos(t),-1.30+.392*math.sin(t),-.8)@M.Rotation(t,4,'Z'))
lathe([(0,0),(.36,0),(.38,.02),(.38,.05)],GRAY,T(CX,-1.25,.56),48)   # overhead hatch
for i in range(8): t=i*math.tau/8; link(cube(.3,.012,.02,.003),GRAY,T(CX+.2*math.cos(t),-1.25+.2*math.sin(t),.55)@M.Rotation(t,4,'Z'))
box(I,CX+.62,-1.45,-.35,.42,.75,.95,GRAY,.012); box(I,CX-.66,-1.5,-.55,.36,.7,.7,WHITE,.012); box(I,CX-.62,-1.9,.1,.5,.18,.6,GRAY,.01)
for i in range(3): lathe([(0,0),(.085,0),(.09,.01),(.09,.24),(.08,.25),(0,.25)],WHITE if i%2 else GRAY,T(CX+.40,-1.75+i*.2,-.1)@M.Rotation(math.pi/2,4,'Y')@M.Scale(.8,4),32)
for i in range(14): x=CX+.38; tube([(x,-1.9+i*.07,.35),(x-.04,-1.85+i*.06,.1),(x-.05-.01*(i%3),-1.7+i*.05,-.2),(x-.03,-1.75+i*.05,-.7)],.006+.004*(i%3==0),[KAP,HOSE,WIRE,STEEL][i%4],4)
for x,y,z,a,b,c in((CX-.55,-1.0,-.86,.38,.3,.3),(CX+.1,-1.92,-.25,.5,.18,.5),(CX-.35,-1.9,-.7,.4,.2,.35),(CX+.55,-.95,-.95,.35,.28,.2)):
    me=cube(a,b,c,.05,4); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=6,use_grid_fill=True)
    for v in bm.verts: v.co+=noise.noise_vector(v.co*8+V((x,y,z)))*.022
    bm.to_mesh(me); bm.free(); link(me,CLOTH,T(x,y,z),True)
for a0,a1 in((45,63),(117,135)): shell(.35,.48,R-.036,dg(a0),dg(a1),CREAM,20,1)
# light-tight outer hull, open only where the windows look out
shell(-2.3,.28,1.62,0,math.tau,GRAYD,64,2)
for a0,a1 in((45,135),(225,315)): shell(.28,.68,1.62,dg(a0),dg(a1),GRAYD,24,1)
link(cube(3.4,.02,3.4,0),GRAYD,T(CX,-2.3,CZ))
rc=lambda x0,x1:[V((x0,-.62)),V((x1,-.62)),V((x1,.56)),V((x0,.56))]
HL=[V(p) for p in((-1.75,.52),(.39,.52),(.39,.40),(.22,-.62),(-.93,-.62))]; HR=[V((2*CX-p.x,p.y)) for p in HL]
sheet([[V((CX-2.6,-2.3)),V((CX+2.6,-2.3)),V((CX+2.6,1.4)),V((CX-2.6,1.4))],HL,HR],T(0,.67,0)@M.Rotation(math.pi/2,4,'X'),MATTE,.004,0)
for a,b in((-1.55,.385),(1.2,2.95)): link(cube(b-a,.32,.004,0),MATTE,T((a+b)/2,.51,-.65))
link(cube(1.4,.004,1.5,0),MATTE,T(-1.04,.47,-.95)); link(cube(1.2,.004,1.2,0),MATTE,T(2*CX+.96,.47,-1.0)); link(cube(.004,.24,1.3,0),MATTE,T(.30,.56,-1.15))
# loose wiring along the wall and front
for s in(1,-1):
    for k in range(5): X=CX-s*(R-.13); tube([(X,.3,-.32-k*.008),(X+s*.02,.2,-.345-k*.007),(X+s*.01,0,-.335-k*.008),(X+s*.02,-.3,-.35-k*.006),(X,-.6,-.34-k*.008)],.0042,KAP if k%2 else WIRE,3)
    G,L=(GL,LnL) if s>0 else (GR_,LnR); e=G@V((L*.74,.075,-.01)); b=P3@V((0 if s>0 else W3,-H3*.75,-.01)); tube([e,e+V((0,-.03,-.06)),(e+b)/2+V((0,-.06,-.05)),b+V((-.02*s,-.03,.0)),b],.0075,CLOTH,5); tube([e+V((-.05*s,0,.01)),e+V((-.03*s,-.05,-.06)),b+V((-.05*s,-.06,-.05))],.0028,WRED,3)
json.dump(live,open(f'{HERE}/live.json','w')); json.dump(ctl,open(f'{HERE}/ctl.json','w'))
if 'dry' in A and not LOD: sys.exit()
if LOD:
    import numpy as np, zlib, base64
    dg_=bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update(); V_={}; F=[[],[]]; P_=[]; stat={}; panes=0
    for o in list(bpy.data.objects):
        if o.type not in('MESH','CURVE') or not o.visible_camera: continue
        mt=(o.data.materials[0].name if o.data.materials else '')
        if mt in('ig','ink','flood'): continue
        g=mt=='glass'
        if g:
            panes+=1
            if panes%2==0: continue
        e=o.evaluated_get(dg_)
        try: me=e.to_mesh()
        except Exception: continue
        if me is None: continue
        me.calc_loop_triangles(); W=np.array(o.matrix_world); co_=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co_); co_=co_.reshape(-1,3)@W[:3,:3].T+W[:3,3]
        tr=np.empty(len(me.loop_triangles)*3,dtype=np.int64); me.loop_triangles.foreach_get('vertices',tr)
        if len(co_)==0 or len(tr)==0: e.to_mesh_clear(); continue
        sz=np.sort(co_.max(0)-co_.min(0))
        if sz[2]<.014 and sz[1]<.012: e.to_mesh_clear(); continue
        q=np.round(co_/.00025).astype(np.int64); ids=[]
        for v in map(tuple,q):
            if v not in V_: V_[v]=len(P_); P_.append(v)
            ids.append(V_[v])
        ids=np.array(ids); t3_=ids[tr].reshape(-1,3); t3_=t3_[(t3_[:,0]!=t3_[:,1])&(t3_[:,1]!=t3_[:,2])&(t3_[:,0]!=t3_[:,2])]; F[g].append(t3_); stat[o.data.name.split('.')[0]]=stat.get(o.data.name.split('.')[0],0)+len(t3_); e.to_mesh_clear()
    P_=np.array(P_); a,b=np.concatenate(F[0]),np.concatenate(F[1]); print('verts',len(P_),'tris',len(a),'glass',len(b),sorted(stat.items(),key=lambda x:-x[1])[:12])
    lo=P_.min(0); q=(P_-lo); assert q.max()<65536
    # cabin axes: x forward, y up, z right.  delta-coded so it packs small
    order=np.argsort(np.concatenate([a.ravel(),b.ravel()]),kind='stable')
    pos=q[:,[1,2,0]].astype(np.int32); d=np.diff(pos,axis=0,prepend=0).astype(np.int16); idx=np.concatenate([a.ravel(),b.ravel()]).astype(np.int32); di=np.diff(idx,prepend=0).astype(np.int32)
    raw_=d.T.tobytes()+di.tobytes(); z_=zlib.compress(raw_,9)[2:-4]
    json.dump(dict(n=len(P_),i=len(idx),g=int(a.size),s=.00025,o=[float(lo[1]*.00025),float(lo[2]*.00025),float(lo[0]*.00025)],d=base64.b64encode(z_).decode()),open(f'{HERE}/mesh.json','w'))
    print('bytes',len(z_)); sys.exit()
# ---------- light
mode=A.get('light','day'); w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']
if mode=='day':   # sunlit ground below the horizon, black sky above
    tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-.2; mr.inputs[2].default_value=-.16; mr.inputs[3].default_value=1; mr.inputs[4].default_value=0; mx=nt.nodes.new('ShaderNodeMath'); mx.operation='MULTIPLY'; mx.inputs[1].default_value=9; nt.links.new(tc.outputs['Generated'],sx.inputs[0]); nt.links.new(sx.outputs[2],mr.inputs[0]); nt.links.new(mr.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[0],bg.inputs[1]); bg.inputs[0].default_value=(1,.965,.91,1)
    for cx in(-.06,2*CX+.06):
        ld=bpy.data.lights.new('portal','AREA'); ld.shape='RECTANGLE'; ld.size=.75; ld.size_y=.75; ld.cycles.is_portal=True; o=bpy.data.objects.new('portal',ld); col.objects.link(o); o.matrix_world=T(cx,.52,0)@M.Rotation(math.pi/2,4,'X')@M.Rotation(math.pi,4,'X')@M.Rotation(0,4,'Z')
        o.rotation_euler=(-math.pi/2,0,0) ; o.location=(cx,.56,0)
else:
    bg.inputs[1].default_value=0
    def area(loc,to,sx,sy,p,c=(1,.9,.76)):
        ld=bpy.data.lights.new('a','AREA'); ld.shape='RECTANGLE'; ld.size=sx; ld.size_y=sy; ld.energy=p; ld.color=c; o=bpy.data.objects.new('a',ld); o.visible_glossy=False; col.objects.link(o); d=V(to)-V(loc); o.matrix_world=M.Translation(loc)@d.to_track_quat('-Z','Y').to_matrix().to_4x4()
    for a in(72,108,54,126):
        a=dg(a); p=V((CX+(R-.06)*math.cos(a),.30,CZ+(R-.06)*math.sin(a))); area(p,(CX+(p.x-CX)*.3,.42,-.35),.12,.035,4.0)
    area((CX,-1.0,.5),(CX,-1.3,-1),.3,.1,3.0)
    area((CX-.35,-.35,.45),(.45,.5,-.2),.12,.12,.45,(1,.94,.86))
# ---------- camera and render
cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); col.objects.link(co); sc.camera=co; co.matrix_world=M.Rotation(math.pi/2,4,'X'); cd.clip_start=.01
r=sc.render; r.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=int(A.get('spp',48)); cy.use_adaptive_sampling=True; cy.adaptive_threshold=.02; cy.use_denoising=True; cy.max_bounces=7; cy.transparent_max_bounces=12; cy.sample_clamp_indirect=4; cy.caustics_reflective=False; cy.caustics_refractive=False
r.film_transparent=True; cy.film_transparent_glass=True
try: cy.denoising_use_gpu=False
except Exception: pass
if 'yaw' in A:  # test view
    co.matrix_world=M.Rotation(-dg(float(A['yaw'])),4,'Z')@M.Rotation(dg(90+float(A.get('pitch',0))),4,'X'); cd.sensor_fit='VERTICAL'; cd.angle=dg(float(A.get('fov',75))); r.resolution_x=int(A.get('w',402)); r.resolution_y=int(A.get('h',874))
else:
    cd.type='PANO'
    for ob in(cd,getattr(cd,'cycles',None)):
        if ob is None: continue
        try:
            ob.panorama_type='EQUIRECTANGULAR'; ob.longitude_min=dg(float(A.get('lo0',-180))); ob.longitude_max=dg(float(A.get('lo1',180))); ob.latitude_min=dg(float(A.get('la0',-90))); ob.latitude_max=dg(float(A.get('la1',90))); print('pano ok',ob)
        except Exception as e: print('pano',e)
    r.resolution_x=int(A['w']); r.resolution_y=int(A['h'])
r.image_settings.file_format='OPEN_EXR' if A['out'].endswith('exr') else 'PNG'; r.image_settings.color_mode='RGBA'
sc.view_settings.view_transform='AgX' if 0 else 'Standard'; sc.view_settings.exposure=float(A.get('exp',0)); r.filepath=os.path.join(HERE,A['out'])
if 'eye' in A: co.matrix_world=M.Translation([float(v) for v in A['eye'].split(',')])@co.matrix_world
if 'probe' in A:   # light arriving at a hand controller, as nine numbers per colour
    import numpy as np
    pp={'aca':(.375,.18,-.42),'ttca':(-.36,.03,-.47)}[A['probe']]; co.matrix_world=M.Translation(pp)@co.matrix_world; cy.use_denoising=False
bpy.ops.render.render(write_still=True)
if 'probe' in A:
    im=bpy.data.images.load(r.filepath); W_,H_=im.size; px=np.array(im.pixels[:]).reshape(H_,W_,4)[...,:3]; la=(np.arange(H_)+.5)/H_*math.pi-math.pi/2; lo=(np.arange(W_)+.5)/W_*math.tau-math.pi; LO,LA=np.meshgrid(lo,la)
    X,Y,Z=np.cos(LO)*np.cos(LA),np.sin(LA),np.sin(LO)*np.cos(LA); w_=np.cos(LA)*(math.pi/H_)*(math.tau/W_); px=np.minimum(px,30)
    B=[.282095+0*X,.488603*Y,.488603*Z,.488603*X,1.092548*X*Y,1.092548*Y*Z,.315392*(3*Z*Z-1),1.092548*X*Z,.546274*(X*X-Y*Y)]
    json.dump([[round(float((px[...,c]*b*w_).sum()),5) for c in range(3)] for b in B],open(f"{HERE}/sh_{A['probe']}_{mode}.json",'w'))
