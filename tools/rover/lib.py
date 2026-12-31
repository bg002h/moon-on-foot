import bpy,bmesh,math,random
from mathutils import Vector as V,Matrix,Quaternion,noise
random.seed(4)
C=lambda x,y,z:V((x,-z,y))            # app axes (x forward, y up, z right) to Blender
CP=lambda p:C(*p)
MAT={}
OB=[]
def obj(name,vs,fs,mat,smooth=True):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(v) for v in vs],[],fs);me.update();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);o.data.materials.append(MAT[mat])
    for p in me.polygons:p.use_smooth=smooth
    OB.append(o);return o
def fin(bm,name,mat,smooth=True,recalc=True):
    if recalc:bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);o.data.materials.append(MAT[mat])
    for p in me.polygons:p.use_smooth=smooth
    OB.append(o);return o
def rot(r):  # app euler (three.js XYZ) -> matrix acting in app axes, moved to Blender axes
    x,y,z=r or (0,0,0);R=Matrix.Rotation(x,3,'X')@Matrix.Rotation(y,3,'Y')@Matrix.Rotation(z,3,'Z');B=Matrix(((1,0,0),(0,0,-1),(0,1,0)));return B@R@B.transposed()
def box(x,y,z,w,h,d,mat,r=None,bev=.006,seg=2):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(w,d,h),verts=bm.verts)
    if bev:bmesh.ops.bevel(bm,geom=list(bm.edges),offset=min(bev,min(w,h,d)*.45),segments=seg,affect='EDGES',profile=.5)
    M=rot(r).to_4x4();M.translation=C(x,y,z);bm.transform(M);o=fin(bm,'box',mat);wn(o);return o
def wn(o):
    m=o.modifiers.new('w','WEIGHTED_NORMAL');m.keep_sharp=False;return o
def pillow(x,y,z,w,h,d,mat,r=None,puff=.02,n=10,seed=0,rnd=.03,amp=.012):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.subdivide_edges(bm,edges=list(bm.edges),cuts=n,use_grid_fill=True);S=V((w,d,h))
    for v in bm.verts:
        p=v.co*2;q=V([math.copysign(min(1,abs(a)),a) for a in p]);e=1-max(0,(sorted(map(abs,q))[1]-.75)/.25)**2*.5
        s=V((q.x*S.x/2,q.y*S.y/2,q.z*S.z/2));lim=[S[i]/2-rnd for i in range(3)];c=V([max(-max(lim[i],0),min(max(lim[i],0),s[i])) for i in range(3)]);t=s-c
        if t.length>1e-6:s=c+t.normalized()*min(rnd,t.length if min(lim)>0 else rnd)
        nrm=V([q[i]**9 for i in range(3)]);nrm=nrm.normalized() if nrm.length>0 else V((0,0,1));pf=puff*(1-abs(q.x)**4 if abs(nrm.x)<.5 else 1)*(1-abs(q.y)**4 if abs(nrm.y)<.5 else 1)*(1-abs(q.z)**4 if abs(nrm.z)<.5 else 1)
        nn=noise.noise(s*9+V((seed*7.1,0,seed)))+.5*noise.noise(s*23+V((0,seed,3)));v.co=s+nrm*(pf+nn*amp)
    M=rot(r).to_4x4();M.translation=C(x,y,z);bm.transform(M);return fin(bm,'pillow',mat)
def frame(d):
    d=d.normalized();a=V((0,0,1)) if abs(d.z)<.9 else V((1,0,0));u=d.cross(a).normalized();return u,d.cross(u).normalized()
def tube(pts,r,mat,n=10,bend=.04,cap=True,app=True,closed=False):
    P=[CP(p) if app else V(p) for p in pts];Q=[P[0]] if not closed else []
    idx=range(1,len(P)-1) if not closed else range(len(P))
    for i in idx:
        a,b,c=P[i-1],P[i],P[(i+1)%len(P)];d1=(a-b);d2=(c-b);k=min(bend,d1.length*.45,d2.length*.45);s=b+d1.normalized()*k;e=b+d2.normalized()*k
        for t in range(5):
            u=t/4;Q.append((1-u)**2*s+2*u*(1-u)*b+u*u*e)
    if not closed:Q.append(P[-1])
    vs=[];fs=[];u=None;m=len(Q)
    for i,q in enumerate(Q):
        d=((Q[(i+1)%m]-q) if (i<m-1 or closed) else (q-Q[i-1]));
        if i>0 or closed:
            dd=(q-Q[i-1]);d=(d.normalized()+dd.normalized()) if dd.length>1e-9 and d.length>1e-9 else d
        d.normalize()
        if u is None:u,_=frame(d)
        u=(u-d*u.dot(d)).normalized();w=d.cross(u)
        for j in range(n):
            a=j/n*2*math.pi;vs.append(q+(u*math.cos(a)+w*math.sin(a))*r)
    for i in range(m if closed else m-1):
        for j in range(n):fs.append((i*n+j,i*n+(j+1)%n,((i+1)%m)*n+(j+1)%n,((i+1)%m)*n+j))
    if cap and not closed:fs.append(tuple(range(n))[::-1]);fs.append(tuple((m-1)*n+j for j in range(n)))
    o=obj('tube',vs,fs,mat);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
    for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
    return o
def lathe(prof,o,d,mat,n=32,sharp=40):
    """prof: (radius, height along d) pairs"""
    O=CP(o);D=CP(d).normalized();u,w=frame(D);vs=[];fs=[];m=len(prof)
    for r,h in prof:
        for j in range(n):
            a=j/n*2*math.pi;vs.append(O+D*h+(u*math.cos(a)+w*math.sin(a))*max(r,1e-5))
    for i in range(m-1):
        for j in range(n):fs.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    x=obj('lathe',vs,fs,mat);bm=bmesh.new();bm.from_mesh(x.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    for e in bm.edges:e.smooth=len(e.link_faces)<2 or e.calc_face_angle(0)<math.radians(sharp)
    bm.to_mesh(x.data);bm.free()
    for p in x.data.polygons:p.use_smooth=True
    return x
def cyl(a,b,r0,r1,mat,n=20,bev=.004):
    A=V(a);B=V(b);L=(B-A).length;d=B-A;k=min(bev,L*.3,max(r0,r1)*.4);return lathe([(0,0),(max(r0-k,0),0),(r0,k),(r1,L-k),(max(r1-k,0),L),(0,L)],a,d,mat,n)
def ball(p,r,mat,s=(1,1,1),n=24):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=n//2,radius=r);bmesh.ops.scale(bm,vec=(s[0],s[2],s[1]),verts=bm.verts);bmesh.ops.translate(bm,vec=C(*p),verts=bm.verts);return fin(bm,'ball',mat)
def bolt(p,d,r=.007,mat='alu'):return cyl(p,tuple(V(p)+V(d).normalized()*r*.8),r,r*.9,mat,6,.001)
# ---------- materials: each keeps colour, roughness and metalness sockets for baking ----------
def nodes(name):
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;t.nodes.clear();return m,t
def mk(name,col,rough,metal,bump=None,var=.08,dust=.35,wear=None,img=None,uvimg=False):
    m,t=nodes(name);N=t.nodes.new;L=t.links.new;geo=N('ShaderNodeNewGeometry');tc=N('ShaderNodeTexCoord')
    def nz(scale,det=4,vec=None,st=None):
        x=N('ShaderNodeTexNoise');x.inputs['Scale'].default_value=scale;x.inputs['Detail'].default_value=det;src=vec or geo.outputs['Position']
        if st:
            mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=st;L(src,mp.inputs['Vector']);src=mp.outputs[0]
        L(src,x.inputs['Vector']);return x.outputs['Fac']
    def ma(op,a,b=None,c=None,cl=False):
        x=N('ShaderNodeMath');x.operation=op;x.use_clamp=cl
        for i,v in enumerate((a,b,c)):
            if v is None:continue
            if isinstance(v,(int,float)):x.inputs[i].default_value=v
            else:L(v,x.inputs[i])
        return x.outputs[0]
    def mix(f,a,b):
        x=N('ShaderNodeMix');x.data_type='RGBA'
        if isinstance(f,(int,float)):x.inputs[0].default_value=f
        else:L(f,x.inputs[0])
        for i,v in((6,a),(7,b)):
            if isinstance(v,tuple):x.inputs[i].default_value=(*v,1)
            else:L(v,x.inputs[i])
        return x.outputs[2]
    if img:
        im=N('ShaderNodeTexImage');im.image=bpy.data.images.load(img);im.extension='EXTEND';uv=N('ShaderNodeUVMap');uv.uv_map='art';L(uv.outputs[0],im.inputs[0]);base=im.outputs[0]
    else:base=mix(nz(7,5),tuple(c*(1-var) for c in col),tuple(min(1,c*(1+var)) for c in col))
    r=ma('ADD',ma('MULTIPLY',ma('SUBTRACT',nz(31,3),.5),.25),rough,cl=True);me=metal;h=None
    if bump:
        kind,sc,st=bump
        if kind=='foil':  # crinkled film: sharp creases in several sizes
            def vo(s,f='DISTANCE_TO_EDGE'):
                v=N('ShaderNodeTexVoronoi');v.feature=f;v.inputs['Scale'].default_value=s;w=N('ShaderNodeVectorMath');w.operation='ADD';no=N('ShaderNodeTexNoise');no.inputs['Scale'].default_value=s*.6;L(geo.outputs['Position'],no.inputs['Vector']);sm=N('ShaderNodeVectorMath');sm.operation='SCALE';sm.inputs[3].default_value=.7/s;L(no.outputs['Color'],sm.inputs[0]);L(geo.outputs['Position'],w.inputs[0]);L(sm.outputs[0],w.inputs[1]);L(w.outputs[0],v.inputs['Vector']);return v.outputs['Distance']
            h=ma('ADD',ma('MULTIPLY',vo(sc),1.2),ma('ADD',ma('MULTIPLY',vo(sc*2.7),.5),ma('MULTIPLY',nz(sc*1.3,6),.7)))
        elif kind=='cloth':
            a=N('ShaderNodeTexWave');b=N('ShaderNodeTexWave');a.bands_direction='X';b.bands_direction='Z'
            for w in(a,b):w.inputs['Scale'].default_value=sc;L(geo.outputs['Position'],w.inputs['Vector'])
            c=N('ShaderNodeTexWave');c.bands_direction='Y';c.inputs['Scale'].default_value=sc;L(geo.outputs['Position'],c.inputs['Vector'])
            fold=ma('ADD',nz(8,3),ma('MULTIPLY',nz(22,3),.35));h=ma('ADD',ma('MULTIPLY',ma('ADD',a.outputs['Fac'],ma('ADD',b.outputs['Fac'],c.outputs['Fac'])),.018),ma('MULTIPLY',fold,1.0))
        elif kind=='ribs':
            a=N('ShaderNodeTexWave');a.bands_direction='X';a.wave_profile='SIN';a.inputs['Scale'].default_value=sc;L(geo.outputs['Position'],a.inputs['Vector']);h=a.outputs['Fac']
        elif kind=='brushed':h=nz(sc,3,st=(1,30,30))
        elif kind=='paint':h=nz(sc,5)
        bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=st;L(h,bp.inputs['Height'])
    if wear:  # bare metal and scuffs on raised edges
        po=geo.outputs['Pointiness'];e=ma('MULTIPLY',ma('SUBTRACT',po,.515),22,cl=True);e=ma('MULTIPLY',e,ma('MULTIPLY',ma('SUBTRACT',nz(24,5),.38),5,cl=True),cl=True);sc_=ma('MULTIPLY',ma('SUBTRACT',nz(60,2,st=(1,6,1)),.68),7,cl=True);e=ma('MAXIMUM',e,ma('MULTIPLY',sc_,.5));base=mix(e,base,wear);r=ma('ADD',ma('MULTIPLY',ma('SUBTRACT',.42,r),e),r)
    # Moon dust: settles on top faces, thickest low down
    sx=N('ShaderNodeSeparateXYZ');L(geo.outputs['Normal'],sx.inputs[0]);sp=N('ShaderNodeSeparateXYZ');L(geo.outputs['Position'],sp.inputs[0]);low=ma('MULTIPLY',ma('SUBTRACT',.95,sp.outputs[2]),.55,cl=True);d=ma('ADD',ma('MULTIPLY',nz(5,6),1.05),ma('MULTIPLY',nz(45,4),.45));d=ma('ADD',d,ma('ADD',ma('MULTIPLY',sx.outputs[2],.2),low));d=ma('MULTIPLY',ma('SUBTRACT',d,1.22-dust),2.0,cl=True);d=ma('MULTIPLY',d,.93)
    base=mix(d,base,(.27,.262,.25));r=ma('ADD',ma('MULTIPLY',ma('SUBTRACT',.97,r),d),r);me=ma('MULTIPLY',ma('SUBTRACT',1,d),metal)
    P=N('ShaderNodeBsdfPrincipled');O=N('ShaderNodeOutputMaterial');E=N('ShaderNodeEmission');L(base,P.inputs['Base Color']);L(r,P.inputs['Roughness']);L(me,P.inputs['Metallic'])
    if bump:L(bp.outputs[0],P.inputs['Normal'])
    L(P.outputs[0],O.inputs[0]);cm=N('ShaderNodeCombineColor');cm.inputs[0].default_value=1;L(r,cm.inputs[1]);L(me,cm.inputs[2])
    m['ok']=1;MAT[name]=m;m['base']=0;SOCK[name]=(base,cm.outputs[0],P.outputs[0],E,O,t);return m
SOCK={}
def mode(k):
    for b,rm,p,e,o,t in SOCK.values():
        for l in list(o.inputs[0].links):t.links.remove(l)
        for l in list(e.inputs[0].links):t.links.remove(l)
        if k=='pbr':t.links.new(p,o.inputs[0])
        else:t.links.new(b if k=='col' else rm,e.inputs[0]);t.links.new(e.outputs[0],o.inputs[0])
