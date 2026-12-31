from model import *
def lmats():
    mats()
    mk('gold',(.78,.46,.115),.27,1,('foil',6.5,.020),.16,.10)
    mk('gold2',(.62,.33,.085),.32,1,('foil',8,.016),.2,.12)
    mk('silverf',(.70,.69,.67),.24,1,('foil',7,.016),.06,.10)
    mk('blackf',(.030,.028,.027),.36,.25,('foil',7,.014),.2,.08)
    mk('inco',(.30,.29,.28),.38,.85,('foil',4,.007),.14,.10)
    mk('skin',(.47,.47,.46),.40,.62,None,.03,.015)
    mk('skin2',(.34,.345,.345),.44,.58,None,.03,.015)
    mk('blackp',(.032,.032,.034),.55,0,None,.06,.02)
    mk('tape',(.70,.44,.13),.5,.3,None,.1,.10)
    mk('wglass',(.02,.028,.035),.05,.0,None,.02,0)
    mk('usa',(.5,.5,.5),.5,.2,None,.02,.03,None,'/home/claude/rover/usa.png')
def hull(P,mat,bev=.012,seg=2,smooth=False):
    bm=bmesh.new()
    for p in P:bm.verts.new(CP(p))
    bmesh.ops.convex_hull(bm,input=list(bm.verts));bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    bmesh.ops.dissolve_limit(bm,angle_limit=math.radians(2),verts=list(bm.verts),edges=list(bm.edges))
    if bev:bmesh.ops.bevel(bm,geom=list(bm.edges),offset=bev,segments=seg,affect='EDGES',profile=.5)
    o=fin(bm,'hull',mat,True);wn(o);return o
def quadp(a,b,c,d,mat,puff=.02,n=14,amp=.02,seed=0,th=.02,out=None):
    """a crinkled blanket stretched over four corners (app axes), bulging outwards"""
    A,B,Cc,D=[CP(q) for q in(a,b,c,d)];N=(B-A).cross(D-A).normalized()
    if out is not None and N.dot(CP(out))<0:N=-N
    vs=[];fs=[]
    for j in range(n+1):
        for i in range(n+1):
            u,v=i/n,j/n;p=(A*(1-u)+B*u)*(1-v)+(D*(1-u)+Cc*u)*v;e=min(u,1-u,v,1-v);k=1-(1-min(1,e*6))**2;q=p*3.1+V((seed*3.3,seed,0));h=puff*k*(math.sin(math.pi*u)*math.sin(math.pi*v))**.4+amp*k*(noise.noise(q)+.6*noise.noise(q*2.7)+.35*noise.noise(q*6.1));vs.append(p+N*(h+th*k**.3))
    for j in range(n):
        for i in range(n):k=j*(n+1)+i;fs.append((k,k+1,k+n+2,k+n+1))
    o=obj('blanket',vs,fs,mat)
    if sum((p.normal for p in o.data.polygons),V((0,0,0))).dot(N)<0:o.data.flip_normals()
    return o
def seam(P,mat='tape',w=.03):tube(P,w*.32,mat,6,0)
def rivets(a,b,n,d,r=.007,mat='steel'):
    for i in range(n):t=(i+.5)/n;bolt(tuple(V(a)*(1-t)+V(b)*t),d,r,mat)
def descent():
    r,ap=2.2,2.2*math.cos(pi/8);y0,y1=1.52,3.14
    K=lambda i,rr,y:(math.cos(pi/8+i*pi/4)*rr,y,math.sin(pi/8+i*pi/4)*rr)
    # inner body, base heat shield, top deck
    hull([K(i,r-.05,y) for i in range(8) for y in(y0+.02,y1-.02)],'blackp',.02)
    for i in range(8):quadp((0,y0-.005,0),K(i,r-.02,y0),K(i+1,r-.02,y0),(0,y0-.005,0),'inco',.0,8,.02,i,.012,(0,-1,0))
    for i in range(8):quadp((0,y1,0),K(i,r-.02,y1),K(i+1,r-.02,y1),(0,y1,0),'blackf' if i%2 else 'silverf',.0,8,.015,i+20,.012,(0,1,0))
    # sides: gold, black and bare blankets, each sheet its own piece with taped edges
    for i in range(8):
        a=(i+1)*pi/4;out=(math.cos(a),0,math.sin(a));k=(i+1)%8;L=lambda t,y,i=i:tuple(V(K(i,r,y))*(1-t)+V(K(i+1,r,y))*t)
        if k%2==0:    # the faces that carry the legs
            cuts=[(0,.5,y0,2.30,'gold'),(.5,1,y0,2.30,'gold'),(0,1,2.30,y1,'gold2' if k==4 else 'gold')] if k!=0 else [(0,.34,y0,y1,'gold'),(.66,1,y0,y1,'gold'),(.34,.66,y0,2.5,'gold2'),(.34,.66,2.5,y1,'blackf')]
        elif k in(1,7):cuts=[(0,.52,y0,2.36,'blackf'),(.52,1,y0,2.36,'gold2'),(0,1,2.36,y1,'gold')]
        else:cuts=[(0,1,y0,1.98,'gold2'),(0,.45,1.98,y1,'blackf'),(.45,1,1.98,y1,'inco')] if k==3 else [(0,.6,y0,2.5,'blackf'),(.6,1,y0,2.5,'gold'),(0,1,2.5,y1,'gold2')]
        for j,(t0,t1,a0,a1,m) in enumerate(cuts):
            quadp(L(t0+.004,a0),L(t1-.004,a0),L(t1-.004,a1),L(t0+.004,a1),m,.028,22,.034,i*7+j,.016,out)
            o_=V(out)*.028
            for P in((L(t0,a0),L(t0,a1)),(L(t0,a1),L(t1,a1))):seam([tuple(V(q)+o_) for q in P],'tape',.034)
            for q in range(5):t=t0+(t1-t0)*(q+.5)/5;bolt(tuple(V(L(t,a1-.05))+V(out)*.034),out,.012,'steel')
        seam([tuple(V(K(i,r+.022,y0))),tuple(V(K(i,r+.022,y1)))],'tape',.05)
    tube([K(i,r-.01,y1+.01) for i in range(8)],.028,'silverf',8,.05,closed=True);tube([K(i,r-.01,y0-.01) for i in range(8)],.026,'gold2',8,.05,closed=True)
    # flag and name on the front quad
    for sgn,(a0,a1) in((1,(.10,.90)),):
        i=6;L=lambda t,y:tuple(V(K(i,r,y))*(1-t)+V(K(i+1,r,y))*t);out=(math.cos(7*pi/4)*.075,0,math.sin(7*pi/4)*.075);P=[tuple(V(q)+V(out)) for q in(L(.88,2.93),L(.12,2.93),L(.12,2.93-1.28*.158),L(.88,2.93-1.28*.158))]
        o=obj('usa',[CP(q) for q in P],[(0,1,2,3)],'usa',False);face(o,out);art(o,P[0],P[1],P[3])
    # descent engine
    lathe([(.30,1.62),(.33,1.55),(.30,1.46),(.35,1.36),(.47,1.16),(.60,.92),(.71,.70),(.765,.58),(.775,.58),(.72,.71),(.61,.93),(.48,1.17),(.36,1.37),(.31,1.47)],(0,0,0),(0,1,0),'inco',64,35);lathe([(.755,.585),(.70,.70),(.59,.92),(.46,1.16),(.34,1.36),(.05,1.45)],(0,0,0),(0,1,0),'burn',64,60)
    for y in(1.30,1.06,.82):R={1.30:.385,1.06:.535,.82:.66}[y];lathe([(R,-.008),(R+.012,-.004),(R+.012,.004),(R,.008)],(0,y,0),(0,1,0),'steel',64)
    lathe([(.80,1.515),(.78,1.47),(.60,1.44),(.38,1.43)],(0,0,0),(0,1,0),'inco',48)
    for i in range(4):leg(i*pi/2,i==0)
    # ladder, porch and rails on the front leg
    for z in(-.24,.24):tube([(2.42,3.02,z),(4.25,.86,z)],.018,'alu',12,0)
    for i in range(9):tube([(2.42+i*.229,3.0-i*.2675,-.24),(2.42+i*.229,3.0-i*.2675,.24)],.0155,'alu',12,0)
    for i in(1,4,7):tube([(2.42+i*.229,3.0-i*.2675,-.24),(2.42+i*.229+.10,2.92-i*.2675-.10,-.06)],.010,'alu',8,0);tube([(2.42+i*.229,3.0-i*.2675,.24),(2.42+i*.229+.10,2.92-i*.2675-.10,.06)],.010,'alu',8,0)
    box(2.52,3.09,0,.98,.022,1.02,'skin',bev=.006)
    for i in range(11):box(2.09+i*.086,3.108,0,.03,.014,.98,'alu',bev=.004)
    for z in(-.5,.5):tube([(2.10,3.09,z),(2.10,3.48,z),(2.86,3.44,z),(2.98,3.09,z)],.017,'alu',12,.09);tube([(2.48,3.09,z),(2.48,3.46,z)],.012,'alu',10,0);tube([(2.9,3.06,z*.9),(2.12,2.60,z*.8)],.016,'alu',10,0)
    # equipment tray folded down beside the ladder
    c=(2.62,1.42,-1.66);rr=(0,.72,-.18);pillow(*c,.72,.22,.92,'gold',rr,puff=.03,seed=3,n=14,amp=.02);M=rot(rr)
    P=lambda x,y,z:tuple((lambda q:(q.x,q.z,-q.y))(CP(c)+M@C(x,y,z)))
    for x,z,w,h,d,m in((-.15,-.25,.28,.16,.30,'beta'),(.16,-.24,.22,.22,.26,'bag'),(-.12,.16,.32,.12,.34,'alu'),(.20,.20,.18,.26,.22,'beta')):pillow(*P(x,.11+h/2,z),w,h,d,m,rr,puff=.01,seed=x*9+z,n=8,amp=.006) if m!='alu' else box(*P(x,.11+h/2,z),w,h,d,m,rr,bev=.012)
    for z in(-.40,.40):tube([P(.30,.08,z),(1.72+(.35 if z>0 else 0),2.42,-1.62-(.0 if z>0 else .35))],.008,'web',6,0)
    # thruster plume deflectors
    for x in(-1.35,1.25):
        for s in(-1,1):
            z=s*2.05;vs=[];fs=[];n=9
            for i in range(n+1):
                t=i/n;yy=3.52-.62*t-.10*t*t;o=.05+.50*t**2.2
                for j in range(5):w=(j/4-.5)*(.36+.18*t);vs.append(C(x*(1+.02*t)+w,yy,z*1.0+s*o))
            for i in range(n):
                for j in range(4):k=i*5+j;fs.append((k,k+1,k+6,k+5))
            q=obj('defl',vs,fs,'silverf');m=q.modifiers.new('t','SOLIDIFY');m.thickness=.012
            for dx in(-.16,.16):tube([(x+dx,3.40,z+s*.05),(x*.86+dx*.5,3.02,s*1.52)],.013,'alu',8,0);tube([(x+dx,2.86,z+s*.42),(x*.86+dx*.5,2.62,s*1.60)],.013,'alu',8,0)
def leg(a,front):
    c,s=math.cos(a),math.sin(a);q=lambda r,y,w=0:(c*r-s*w,y,s*r+c*w)
    P0,P1=V(q(2.18,3.02)),V(q(4.55,.30));d=(P1-P0).normalized();at=lambda t:tuple(P0*(1-t)+P1*t)
    cyl(at(-.02),at(.46),.098,.098,'blackf',28);cyl(at(.44),at(.985),.078,.078,'gold',28,.006);lathe([(.10,-.03),(.112,-.02),(.112,.02),(.10,.03)],at(.455),tuple(d),'steel',28);lathe([(.10,-.03),(.112,-.02),(.112,.02),(.10,.03)],at(.02),tuple(d),'alu',28)
    # crinkled wrap on the lower strut
    n=20;m=26;vs=[];fs=[];O=CP(at(.50));D=(CP(at(.95))-O);u,w=frame(D)
    for i in range(m+1):
        for j in range(n):
            t=i/m;b=j/n*2*pi;p=O+D*t;R=.092+.012*noise.noise(V((math.cos(b)*2+a,math.sin(b)*2,t*13)))+.008*noise.noise(V((math.cos(b)*5,math.sin(b)*5+a,t*37)));vs.append(p+(u*math.cos(b)+w*math.sin(b))*R)
    for i in range(m):
        for j in range(n):fs.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    obj('wrap',vs,fs,'gold');b=bmesh.new();b.from_mesh(OB[-1].data);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(OB[-1].data);b.free()
    for w in(-.85,.85):
        A,B=V(q(2.12,1.62,w)),V(q(3.62,1.38,w*.06));e=(B-A).normalized();cyl(tuple(A),tuple(A*.45+B*.55),.058,.058,'gold2',22);cyl(tuple(A*.5+B*.5),tuple(B),.044,.044,'gold',20);ball(tuple(A),.075,'steel',n=16)
        A2,B2=V(q(2.14,3.0,w)),V(q(3.30,1.78,w*.07));cyl(tuple(A2),tuple(B2),.036,.036,'blackf',18);tube([tuple(A2*.55+B2*.45),tuple(A*.55+B*.45)],.017,'steel',10,0);ball(tuple(A2),.055,'steel',n=14)
        tube([q(2.13,3.05,w),q(2.13,3.05,0)],.03,'gold2',12,0)
    box(*q(3.60,1.42),.18,.15,.16,'steel',(0,-a,0),bev=.02);tube([q(2.13,1.62,-.85),q(2.13,1.62,.85)],.028,'gold2',12,0)
    # footpad
    p=q(4.55,0);lathe([(0,.045),(.30,.045),(.385,.062),(.455,.13),(.472,.205),(.462,.212),(.44,.15),(.375,.092),(.28,.078),(.10,.082),(.085,.20),(.0,.205)],p,(0,1,0),'silverf' if front else 'gold2',56,45);lathe([(.0,.33),(.075,.32),(.115,.26),(.125,.20),(.105,.16),(0,.16)],p,(0,1,0),'steel',32,50)
    for i in range(12):b=i*pi/6;cyl((p[0]+math.cos(b)*.09,.10,p[2]+math.sin(b)*.09),(p[0]+math.cos(b)*.40,.108,p[2]+math.sin(b)*.40),.008,.008,'steel',6,0)
def probes(down):
    for i in(1,2,3):
        a=i*pi/2;c,s=math.cos(a),math.sin(a)
        if down:tube([(c*4.72,.10,s*4.72),(c*4.74,-1.66,s*4.74)],.013,'steel',8,0);cyl((c*4.74,-1.66,s*4.74),(c*4.74,-1.73,s*4.74),.05,.05,'steel',16)
        else:tube([(c*4.74,.10,s*4.74),(c*4.86,.05,s*4.86),(c*5.4-s*.35,.055,s*5.4+c*.35),(c*6.15-s*.95,.035,s*6.15+c*.95)],.013,'steel',8,.12);cyl((c*6.15-s*.95,.035,s*6.15+c*.95),(c*6.21-s*1.0,.035,s*6.21+c*1.0),.05,.05,'steel',16)
def panel(P,out,mat,th=.012,riv=True,gap=.012):
    """a flat skin panel standing just proud of the hull, with fasteners along its edge"""
    Q=[V(p) for p in P];m=sum(Q,V((0,0,0)))/len(Q);N=V(out).normalized();Q=[q+(m-q).normalized()*gap for q in Q];vs=[CP(q+N*h) for h in(0,th) for q in Q];n=len(Q);fs=[tuple(range(n))[::-1],tuple(n+i for i in range(n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    o=obj('panel_',vs,fs,mat,True);b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);bmesh.ops.bevel(b,geom=[e for e in b.edges if all(CP(N).dot(v.co-CP(m))>th*.5 for v in e.verts)],offset=.004,segments=1,affect='EDGES');b.to_mesh(o.data);b.free();wn(o)
    if riv:
        for i in range(n):
            A=Q[i]+(m-Q[i]).normalized()*.03;B=Q[(i+1)%n]+(m-Q[(i+1)%n]).normalized()*.03;k=max(2,int((B-A).length/.13))
            for j in range(k):t=j/k;bolt(tuple(A*(1-t)+B*t+N*th),tuple(N),.0055,'steel')
    return o
def ascent():
    # crew cabin: a drum lying fore and aft under flat skin panels
    n=16;R=1.19;cy=1.5;K=lambda i,r,x:(x,cy+math.cos((i+.5)*2*pi/n)*r,math.sin((i+.5)*2*pi/n)*r)
    hull([K(i,R-.02,x) for i in range(n) for x in(.36,1.40)],'blackp',.01)
    for i in range(n):
        a=(i+1)*2*pi/n;N=(0,math.cos(a),math.sin(a));top=math.cos(a)
        for x0,x1 in((.37,.88),(.88,1.40)):panel([K(i,R-.02,x0),K(i,R-.02,x1),K(i+1,R-.02,x1),K(i+1,R-.02,x0)],N,'blackp' if top<-.25 or abs(top)<.1 and x0<.5 else 'skin' if (i+(x0>.5))%3 else 'skin2')
    # front face: sloping cheeks, recessed windows, brow, square hatch
    hull([K(i,r_,x) for i in range(n) for r_,x in((R-.03,1.38),(R-.16,1.50))],'skin2',.012)
    for s in(-1,1):
        w=[(1.54,2.15,s*.99),(1.54,2.15,s*.29),(1.54,1.47,s*.37)];g=[(1.525,2.12,s*.95),(1.525,2.12,s*.33),(1.525,1.52,s*.40)]
        G=[CP(p) for p in g];o=obj('glass_',G,[(0,1,2)],'wglass',False);face(o,(1,0,0))
        W=[V(p) for p in w];I=[V(p) for p in g]
        for i in range(3):
            A,B,a,b=W[i],W[(i+1)%3],I[i],I[(i+1)%3];hull([tuple(A),tuple(B),tuple(a+V((.0,0,0))),tuple(b),tuple(A+V((.035,0,0))),tuple(B+V((.035,0,0))),tuple(a+V((.018,0,0))),tuple(b+V((.018,0,0)))],'blackp',.004,1)
        # cheeks below and beside the windows
        hull([(1.44,1.40,s*.46),(1.44,1.34,s*1.04),(1.44,.62,s*.92),(1.44,.50,s*.52),(1.62,1.30,s*.50),(1.60,1.24,s*.90),(1.62,.70,s*.80),(1.63,.62,s*.52)],'skin',.012);panel([(1.625,1.26,s*.53),(1.605,1.21,s*.86),(1.625,.74,s*.77),(1.633,.67,s*.55)],(1,.02,0),'skin2',.010)
        hull([(1.42,2.20,s*.10),(1.42,2.20,s*.92),(1.42,2.44,s*.62),(1.42,2.52,s*.10),(1.585,2.19,s*.12),(1.57,2.19,s*.86),(1.50,2.40,s*.55),(1.50,2.46,s*.12)],'blackp',.012)
        hull([(1.42,1.98,s*1.02),(1.42,1.45,s*1.12),(1.42,1.42,s*.55),(1.54,1.95,s*1.01),(1.55,1.48,s*1.02),(1.56,1.44,s*.52)],'skin2',.010)
        tube([(1.60,1.50,s*.18),(1.68,1.52,s*.18),(1.68,2.02,s*.18),(1.60,2.05,s*.18)],.012,'alu',10,.05)
    hull([(1.42,2.18,-.24),(1.42,2.18,.24),(1.42,1.30,-.34),(1.42,1.30,.34),(1.60,2.16,-.20),(1.60,2.16,.20),(1.62,1.34,-.32),(1.62,1.34,.32)],'skin',.012);panel([(1.612,2.08,-.15),(1.612,2.08,.15),(1.628,1.42,.26),(1.628,1.42,-.26)],(1,.02,0),'skin2',.010)
    hull([(1.42,1.28,-.46),(1.42,1.28,.46),(1.42,.38,-.46),(1.42,.38,.46),(1.50,1.27,-.45),(1.50,1.27,.45),(1.50,.39,-.45),(1.50,.39,.45)],'blackp',.01)
    box(1.525,.82,0,.05,.80,.80,'skin',bev=.022,seg=3);box(1.553,.82,0,.012,.68,.68,'inco',bev=.005);lathe([(0,0),(.055,0),(.055,.014),(.03,.022),(0,.022)],(1.558,.98,-.0),(1,0,0),'steel',26);tube([(1.56,.66,-.26),(1.60,.66,-.26),(1.60,.66,-.08),(1.56,.66,-.08)],.011,'alu',10,.02);
    for y in(.55,.82,1.09):cyl((1.545,y-.05,.41),(1.545,y+.05,.41),.018,.018,'steel',14)
    # midsection
    hull([(x,y,s*z) for s in(-1,1) for x in(-1.08,.40) for y,z in((.34,1.02),(.62,1.17),(1.95,1.17),(2.40,.80),(2.44,.3))],'blackp',.015)
    for s in(-1,1):
        for x0,x1 in((-1.06,-.36),(-.36,.38)):panel([(x0,1.60,s*1.17),(x1,1.60,s*1.17),(x1,1.94,s*1.17),(x0,1.94,s*1.17)],(0,0,s),'skin');panel([(x0,1.96,s*1.165),(x1,1.96,s*1.165),(x1,2.38,s*.815),(x0,2.38,s*.815)],(0,.6,s*.8),'skin2' if x0<-.5 else 'skin');panel([(x0,2.405,s*.79),(x1,2.405,s*.79),(x1,2.442,s*.32),(x0,2.442,s*.32)],(0,1,0),'blackp' if x0<-.5 else 'skin2')
        # propellant tank housings: faceted black and grey boxes either side
        F=[(-.95,.42,1.08),(.62,.42,1.08),(.72,1.02,1.12),(.40,1.62,1.12),(-.80,1.62,1.12),(-1.02,1.05,1.12)];Gx=[(-.62,.56,1.78),(.34,.56,1.78),(.46,.98,1.92),(.18,1.40,1.80),(-.52,1.40,1.80),(-.72,.98,1.92)];z_=1.10 if s>0 else .92
        F=[(x,y,s*z) for x,y,z in F];Gz=[(x,y,s*(1.1+(z-1.1)*z_)) for x,y,z in Gx];hull(F+Gz,'blackp',.014)
        cc=V((-.15,.98,s*1.3))
        for i in range(6):
            q=[F[i],F[(i+1)%6],Gz[(i+1)%6],Gz[i]];Nn=(V(q[1])-V(q[0])).cross(V(q[3])-V(q[0]));Nn=Nn if Nn.dot(sum((V(p) for p in q),V((0,0,0)))/4-cc)>0 else -Nn;panel(q,tuple(Nn),['blackp','blackp','skin2','skin','skin2','blackp'][i],.010)
        panel([Gz[0],Gz[1],Gz[2],Gz[5]],(0,-.30,s),'blackp',.010);panel([Gz[5],Gz[2],Gz[3],Gz[4]],(0,.28,s),'skin' if s>0 else 'skin2',.010)
    # equipment bay at the back, wrapped in blankets
    hull([(x,y,z) for x in(-1.06,-1.90) for y in(.62,2.26) for z in(-1.10,1.10)]+[(-2.0,y,z) for y in(.74,2.12) for z in(-.98,.98)],'blackp',.03,3)
    for j,(z0,z1,m) in enumerate(((-.97,-.02,'gold2'),(.02,.97,'blackf'))):quadp((-2.0,.76,z0),(-2.0,.76,z1),(-2.0,2.10,z1),(-2.0,2.10,z0),m,.02,18,.026,40+j,.012,(-1,0,0))
    for s in(-1,1):quadp((-1.88,.66,s*1.10),(-1.10,.66,s*1.10),(-1.10,2.22,s*1.10),(-1.88,2.22,s*1.10),'blackf' if s<0 else 'gold2',.018,16,.022,50+s,.012,(0,0,s))
    quadp((-1.88,2.26,-1.06),(-1.08,2.26,-1.06),(-1.08,2.26,1.06),(-1.88,2.26,1.06),'silverf',.01,16,.02,55,.012,(0,1,0));quadp((-1.88,.62,-1.06),(-1.08,.62,-1.06),(-1.08,.62,1.06),(-1.88,.62,1.06),'inco',.01,12,.02,56,.012,(0,-1,0))
    seam([(-2.035,.76,0),(-2.035,2.10,0)],'tape',.05)
    for s in(-1,1):ball((-1.42,2.44,s*.62),.26,'silverf',(1,.9,1),28);tube([(-1.42,2.30,s*.36),(-1.42,2.42,0)],.02,'steel',10,0)
    # belly blankets and ascent engine
    quadp((-1.06,.33,-1.0),(1.36,.36,-1.0),(1.36,.36,1.0),(-1.06,.33,1.0),'inco',.0,16,.03,60,.02,(0,-1,0))
    lathe([(.20,.40),(.22,.30),(.17,.22),(.21,.12),(.30,-.06),(.39,-.27),(.40,-.27),(.31,-.05),(.22,.13)],(-.1,0,0),(0,1,0),'inco',48,40);lathe([(.385,-.268),(.295,-.05),(.205,.12),(.03,.20)],(-.1,0,0),(0,1,0),'burn',48,60)
    # docking tunnel with its drogue, top deck
    lathe([(.46,2.40),(.46,3.06),(.485,3.07),(.485,3.13),(.46,3.15),(.42,3.15),(.40,3.12),(.40,3.04)],(-.1,0,0),(0,1,0),'skin',64,35);lathe([(.415,3.10),(.36,3.05),(.05,2.80),(0,2.80)],(-.1,0,0),(0,1,0),'steel',64,50)
    for i in range(12):a=i*pi/6;box(-.1+math.cos(a)*.47,3.0,math.sin(a)*.47,.03,.07,.05,'steel',(0,-a,0),bev=.004)
    lathe([(.60,2.40),(.58,2.50),(.47,2.54)],(-.1,0,0),(0,1,0),'silverf',48);box(.86,2.70,-.62,.34,.02,.14,'wglass',bev=.004);box(.86,2.68,-.62,.42,.03,.22,'blackp',bev=.006)
    cyl((-.9,2.42,.35),(-.9,2.75,.35),.012,.012,'alu',10);box(-.9,2.78,.35,.02,.20,.20,'beta',bev=.004)
    # thruster clusters on their outriggers
    for x in(-1.35,1.25):
        for s in(-1,1):quad(x,1.55,s*2.05,s)
    # antennas: rendezvous radar, steerable S-band, whips, cones
    tube([(1.16,2.46,-.16),(1.24,2.78,0),(1.16,2.46,.16)],.022,'alu',12,.03);tube([(1.42,2.40,0),(1.26,2.78,0)],.020,'alu',12,0);cyl((1.22,2.78,-.16),(1.22,2.78,.16),.06,.06,'skin2',24);box(1.22,2.90,0,.14,.18,.20,'skin2',bev=.02)
    dsh((1.30,2.93,0),(.80,.60,0),.31,.10,'beta',4);dsh((.2,3.02,1.36),(0,.80,.60),.33,.10,'beta',0);tube([(.2,2.30,.92),(.2,2.62,1.24),(.2,2.96,1.33)],.026,'alu',14,.08);cyl((.2,2.86,1.24),(.2,2.86,1.42),.055,.055,'skin2',22)
    for x,z,t in((-1.55,.55,(-1.72,3.32,.72)),(.5,-1.02,(.62,3.28,-1.25))):b=(x,2.28,z) if x<0 else (x,2.20,z);lathe([(0,0),(.05,0),(.05,.02),(.02,.05),(0,.05)],b,(0,1,0),'beta',20);tube([b,t],.0075,'alu',8,0);m_=tuple(V(b)*.45+V(t)*.55);[tube([tuple(V(m_)-V(d)*.16),tuple(V(m_)+V(d)*.16)],.0045,'alu',6,0) for d in((1,0,0),(0,0,1))]
    for p,d in(((1.46,2.30,-.80),(1,.5,-.3)),((-1.98,2.18,.86),(-1,.4,.3))):cyl(p,tuple(V(p)+V(d).normalized()*.16),.03,.05,'beta',22)
    cyl((1.50,1.36,0),(1.70,1.36,0),.0,.0,'steel',6) if 0 else None;lathe([(0,0),(.05,0),(.06,.03),(.05,.05),(0,.05)],(1.63,1.24,.0),(1,0,0),'glass',28)
def dsh(p,d,q,h,mat,legs):
    D=V(d).normalized();n0=len(OB);lathe([(q*i/8,h*(i/8)**2) for i in range(9)]+[(q*1.012,h),(q*(7/8),h*(7/8)**2-.012),(q*.5,h*.25-.014),(0,-.014)],p,d,mat,48,60)
    lathe([(.035,0),(.035,q*.62),(.05,q*.64),(.05,q*.74),(0,q*.76)],p,d,'skin2',20);O=CP(p);u,w=frame(CP(d).normalized())
    for i in range(legs):a=i*pi/2;A=O+CP(d).normalized()*h*.55+(u*math.cos(a)+w*math.sin(a))*q*.74;B=O+CP(d).normalized()*q*.70;tube([A,B],.006,'alu',6,0,app=False)
def quad(x,y,z,s):
    for dy in(-.16,.18):
        for dx in(-.24,.24):tube([(x*.80+dx,y+dy,s*1.12),(x+dx*.25,y+dy*.35,z-s*.10)],.021,'alu',12,0)
    pillow(x,y,z,.25,.25,.25,'silverf',puff=.012,seed=x*3+z,n=10,amp=.010);f=1 if x>0 else -1
    for d in((0,1,0),(0,-1,0),(0,0,s),(f,0,0)):
        D=V(d);p=tuple(V((x,y,z))+D*.12);lathe([(.032,0),(.036,.02),(.028,.05),(.040,.09),(.058,.15),(.070,.21),(.072,.21),(.060,.15),(.043,.09)],p,d,'inco',30,40);lathe([(.069,.209),(.056,.15),(.038,.09),(.02,.055),(0,.055)],p,d,'burn',30,60);cyl(tuple(V((x,y,z))+D*.09),tuple(V((x,y,z))+D*.135),.062,.055,'gold2',24)
