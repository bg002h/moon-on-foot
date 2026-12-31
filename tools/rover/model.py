from lib import *
pi=math.pi
def mats():
    mk('alu',(.56,.565,.56),.46,.42,('brushed',14,.00012),.07,.26,(.75,.75,.74))
    mk('paint',(.60,.60,.585),.55,0,('paint',90,.0003),.05,.36,(.55,.55,.54))
    mk('grey',(.21,.215,.22),.6,0,('paint',120,.0004),.08,.36,(.5,.5,.5))
    mk('dark',(.028,.029,.031),.5,0,('paint',120,.0003),.1,.26,(.3,.3,.3))
    mk('steel',(.46,.46,.45),.34,.7,None,.08,.22)
    mk('foil',(.86,.62,.29),.24,1,('foil',15,.010),.1,.22)
    mk('mylar',(.78,.78,.79),.2,1,('foil',13,.009),.05,.2)
    mk('beta',(.74,.735,.715),.92,0,('cloth',170,.010),.05,.34)
    mk('fender',(.50,.205,.062),.5,0,('paint',60,.00022),.12,.40,(.62,.42,.25))
    mk('web',(.50,.45,.33),.85,0,('cloth',230,.0022),.14,.30)
    mk('blue',(.018,.13,.58),.3,.55,('paint',70,.0003),.08,.2,(.62,.63,.64))
    mk('burn',(.075,.068,.068),.45,.9,('ribs',34,.0008),.25,.05)
    mk('ti',(.40,.385,.365),.42,.6,('brushed',22,.0002),.12,.40,(.6,.6,.58))
    mk('spun',(.60,.605,.61),.34,.5,None,.06,.32)
    mk('mirror',(.90,.91,.93),.06,1,None,.02,.10)
    mk('glass',(.012,.013,.016),.07,0,None,.02,.04)
    mk('goldmesh',(.72,.52,.22),.45,.7,('cloth',330,.0016),.06,.10)
    mk('panel',(.25,.26,.265),.5,0,None,.03,.06,None,'/home/claude/rover/panel.png')
    mk('sign',(.1,.3,.6),.45,0,None,.03,.10,None,'/home/claude/rover/sign.png')
    mk('bag',(.80,.80,.78),.55,0,('foil',11,.007),.05,.30)
    mk('suit',(.76,.755,.735),.93,0,('cloth',210,.013),.05,.36)
    mk('visor',(.86,.52,.13),.09,1,None,.03,.04)
    mk('rubber',(.09,.10,.13),.75,0,('paint',150,.0006),.1,.36)
    mk('red',(.52,.035,.03),.75,0,('cloth',230,.0015),.1,.22)
def art(o,a,b,c):  # planar art mapping: corners top-left, top-right, bottom-left in app axes
    A,Bv,Cv=CP(a),CP(b),CP(c);u=o.data.uv_layers.new(name='art');X=Bv-A;Y=Cv-A
    for l in o.data.loops:
        p=o.data.vertices[l.vertex_index].co-A;u.data[l.index].uv=(p.dot(X)/X.length_squared,1-p.dot(Y)/Y.length_squared)
def face(o,d):
    p=o.data.polygons[0]
    if p.normal.dot(CP(d))<0:
        o.data.flip_normals()
    print(o.name,'faces',tuple(round(x,2) for x in o.data.polygons[0].normal))
def body():
    # chassis: welded square tube with a folded-seam forward, centre and aft section
    for z in(-.5,.5):
        for a,b in((-1.52,-.79),(-.77,.75),(.77,1.52)):box((a+b)/2,.5,z,b-a,.055,.05,'alu',bev=.007)
        for x in(-.78,.76):box(x,.5,z,.07,.085,.07,'alu',bev=.01);[bolt((x+s*.018,.53,z+math.copysign(.036,z)),(0,0,z),.007,'steel') for s in(-1,1)]
    for x in(-1.5,-1.02,-.83,-.70,0,.70,.83,1.02,1.5):box(x,.5,0,.045,.05,.97,'alu',bev=.006)
    for z in(-.17,.17):box(0,.497,z,1.4,.035,.035,'alu',bev=.005)
    for i in range(9):  # beaded floor panels
        x=-.62+i*.155;box(x,.531,0,.148,.012,.96,'alu',bev=.004);
        for z in(-.33,-.11,.11,.33):tube([(x-.055,.539,z),(x+.055,.539,z)],.007,'alu',6,0)
    # suspension, dampers, drive units
    for sx in(-1,1):
        for sz in(-1,1):
            X=sx*1.145;I=sx*.98
            for y0,y1 in((.545,.50),(.455,.345)):
                for dx in(-.10,.10):tube([(I+dx,y0,sz*.51),(X+dx*.35,y1,sz*.775)],.014,'alu',10,0)
                cyl((I-.13,y0,sz*.51),(I+.13,y0,sz*.51),.021,.021,'steel',14);tube([(X-.03,y1,sz*.775),(X+.03,y1,sz*.775)],.02,'steel',12,0)
            cyl((I+.015,.60,sz*.47),(X+.01,.43,sz*.73),.02,.02,'steel',14);cyl((I+.015,.60,sz*.47),(X-.02,.50,sz*.63),.03,.03,'dark',16)
            box(X,.42,sz*.772,.10,.21,.05,'alu',bev=.014);lathe([(0,0),(.075,0),(.092,.012),(.092,.05),(.105,.055),(.105,.082),(.08,.09),(0,.09)],(X,.41,sz*.79),(0,0,sz),'grey',32)
            for k in range(8):a=k*pi/4;bolt((X+math.cos(a)*.083,.41+math.sin(a)*.083,sz*.845),(0,0,-sz),.006,'steel')
            tube([(X,.50,sz*.80),(X-.05*sx,.60,sz*.72),(I,.57,sz*.56),(I-.12*sx,.535,sz*.47)],.007,'dark',8,.05);tube([(I-.2*sx,.56,sz*.45),(X-.09*sx,.47,sz*.755)],.011,'steel',8,0)
            fender(X,sx,sz)
    batteries();seats();console();front();aft();thrusters()
def fender(X,sx,sz):
    R=.487;n=30;W=.168;a0,a1=(.10,2.86) if sx>0 else (.28,3.04);vs=[];fs=[];prof=[(-W,-.030),(-W-.002,-.012),(-W+.012,0),(-.09,.006),(0,.009),(.09,.006),(W-.012,0),(W+.002,-.012),(W,-.030)];m=len(prof)
    for t,off in((0,0),(1,-.004)):
        for i in range(n+1):
            a=a0+(a1-a0)*i/n;q=.012*math.exp(-((i-n*.76)/1.2)**2)
            for z,h in prof:r=R+h+off+(q if abs(z)<W else 0);vs.append(C(X+math.cos(a)*r,.415+math.sin(a)*r,sz*.92+z))
    N=(n+1)*m
    for s in(0,N):
        for i in range(n):
            for j in range(m-1):k=s+i*m+j;fs.append((k,k+1,k+m+1,k+m) if s==0 else (k,k+m,k+m+1,k+1))
    for i in range(n):
        for j in(0,m-1):k=i*m+j;fs.append((k,k+m,k+m+N,k+N))
    for i in(0,n):
        for j in range(m-1):k=i*m+j;fs.append((k,k+1,k+1+N,k+N))
    obj('fender',vs,fs,'fender');b=bmesh.new();b.from_mesh(OB[-1].data);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(OB[-1].data);b.free()
    for a in(a0+.5,1.57,a1-.5):
        p=(X+math.cos(a)*(R-.008),.415+math.sin(a)*(R-.008),sz*.80);tube([p,(X+math.cos(a)*.3,.415+math.sin(a)*.27,sz*.765),(X,.50,sz*.772)],.008,'alu',8,.03)
        for z in(-.1,.1):bolt((X+math.cos(a)*(R+.006),.415+math.sin(a)*(R+.006),sz*.92+z),(math.cos(a),math.sin(a),0),.008,'steel')
def batteries():
    for z in(-.255,.255):
        pillow(1.09,.62,z,.50,.18,.46,'foil',puff=.012,seed=z*9,n=14);box(1.09,.722,z,.42,.012,.38,'mirror',bev=.003);box(1.09,.717,z,.45,.012,.41,'dark',bev=.003)
        for x in(.88,1.30):box(x,.728,z,.03,.012,.43,'beta',bev=.004)
        pillow(.875,.775,z,.035,.11,.42,'foil',(0,0,.35),puff=.006,seed=z*4+2,n=8,rnd=.012,amp=.006)
    pillow(1.40,.62,0,.13,.17,.95,'beta',puff=.012,seed=5,n=12)
    for z in(-.3,-.1,.1,.3):tube([(1.34,.69,z),(1.36,.735,z*.8),(1.44,.72,z*.6)],.008,'dark',8,.03)
def seats():
    for z in(-.42,.42):
        x0,x1,y,h=-.585,-.115,.835,.235
        tube([(x0,y,z-h),(x1,y-.004,z-h),(x1+.02,y-.03,z-h*.9),(x1+.02,y-.03,z+h*.9),(x1,y-.004,z+h),(x0,y,z+h)],.0135,'alu',12,.05)
        bx=lambda t:(x0-.015-.11*t,y+.03+.49*t);t=1
        tube([(x0+.01,y,z-h)]+[(*bx(.05),z-h),(*bx(1),z-h),(*bx(1),z+h),(*bx(.05),z+h)]+[(x0+.01,y,z+h)],.0135,'alu',12,.06)
        for x in(x0+.03,x1-.03):
            for s in(-1,1):tube([(x,y,z+s*h),(x-.01,.54,z+s*(h-.02))],.011,'alu',10,0);lathe([(0,0),(.022,0),(.018,.008),(0,.01)],(x-.01,.537,z+s*(h-.02)),(0,1,0),'alu',14)
            tube([(x-.004,.62,z-h+.01),(x-.004,.62,z+h-.01)],.007,'alu',8,0)
        web(lambda u,v:(x0+.012+(x1-x0-.02)*u,y+.002-.022*math.sin(pi*u)*math.sin(pi*v),z-h+2*h*v),(0,1,0),9,8)
        web(lambda u,v:(bx(.07+.88*u)[0]+.0-.018*math.sin(pi*u)*math.sin(pi*v)*1,bx(.07+.88*u)[1],z-h+2*h*v),(1,.22,0),10,8)
        pillow(-.70,1.06,z,.055,.36,.40,'beta',(0,0,.22),puff=.02,seed=z*3,n=10)
        for s in(-1,1):tube([(x0+.05,y+.01,z+s*.17),(x0+.18,y+.028,z+s*.09),(x0+.30,y+.03,z+s*.03)],.006,'web',6,.05)
        box(x0+.31,y+.034,z,.05,.012,.06,'steel',bev=.004)
        # footrest and toe hold
        for s in(-1,1):tube([(.30,.545,z+s*.16),(.47,.62,z+s*.16)],.010,'alu',10,0)
        box(.40,.60,z,.24,.012,.34,'alu',(0,0,.42),bev=.004)
        for k in range(5):tube([(.31+k*.045,.572+k*.020,z-.15),(.31+k*.045,.572+k*.020,z+.15)],.005,'alu',6,0)
        tube([(.52,.55,z-.13),(.50,.70,z-.13),(.50,.70,z+.13),(.52,.55,z+.13)],.010,'alu',10,.05)
        o=1 if z>0 else -1;tube([(.12,.53,o*.50),(.12,.92,o*.60),(-.02,.99,o*.61),(-.28,.99,o*.61),(-.36,.93,o*.61),(-.36,.54,o*.5)],.0125,'alu',12,.07);cyl((-.22,.99,o*.61),(-.04,.99,o*.61),.02,.02,'rubber',16)
    box(-.35,1.0,0,.33,.035,.115,'beta',bev=.014,seg=3);tube([(-.47,.54,0),(-.47,.99,0)],.013,'alu',10,0);tube([(-.24,.54,0),(-.24,.99,0)],.013,'alu',10,0)
def web(f,nrm,nu,nv):
    N=CP(nrm).normalized()
    def strip(P,Q,wd,ph,cnt):
        k=cnt*2;vs=[];fs=[]
        for i in range(k+1):
            p=P(i/k);q=P(min(1,(i+.5)/k)) if i<k else p;d=(CP(P(min(1,i/k+.02)))-CP(P(max(0,i/k-.02)))).normalized();s=d.cross(N).normalized();h=.0028*math.cos((i/2+ph)*pi)*1.0
            c=CP(p)+N*h
            for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):vs.append(c+s*a*wd+N*b*.0011)
        for i in range(k):
            for j in range(4):fs.append((i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j))
        obj('web',vs,fs,'web',False);bm=bmesh.new();bm.from_mesh(OB[-1].data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(OB[-1].data);bm.free()
    for j in range(nv):v=(j+.5)/nv;strip(lambda t,v=v:f(t,v),0,.0215,j,nu)
    for i in range(nu):u=(i+.5)/nu;strip(lambda t,u=u:f(u,t),0,.0195,i+1,nv)
def console():
    tube([(.44,.55,-.06),(.40,.98,-.06)],.016,'alu',12,0);tube([(.44,.55,.06),(.40,.98,.06)],.016,'alu',12,0);tube([(.41,.80,-.06),(.41,.80,.06)],.012,'alu',10,0)
    c=(.40,1.09,0);w,h,d=.13,.26,.35;r=(0,0,.35);box(*c,w,h,d,'grey',r,bev=.01);R=rot(r)
    P=lambda x,y,z:tuple((lambda q:(q.x,q.z,-q.y))(C(*c)+R@C(x,y,z)))
    a,b,e,g=P(-w/2-.002,h/2-.008,-d/2+.008),P(-w/2-.002,h/2-.008,d/2-.008),P(-w/2-.002,-h/2+.008,d/2-.008),P(-w/2-.002,-h/2+.008,-d/2+.008)
    o=obj('panel',[CP(q) for q in(a,b,e,g)],[(3,2,1,0)],'panel',False);face(o,(-1,.3,0));art(o,a,b,g)
    for i in range(12):z=-d/2+.008+(70+i*80)/1024*(d-.016);y=h/2-.008-680/760*(h-.016);tube([P(-w/2,y,z),P(-w/2-.022,y+(.006 if i%4 else -.006),z)],.0028,'steel',8,0)
    for z in(-1,1):tube([P(-w/2-.006,h/2-.02,z*(d/2-.012)),P(-w/2-.03,h/2-.02,z*(d/2-.012)),P(-w/2-.03,-h/2+.02,z*(d/2-.012)),P(-w/2-.006,-h/2+.02,z*(d/2-.012))],.005,'alu',8,.02)
    pillow(.455,1.12,0,.06,.24,.37,'beta',r,puff=.012,seed=8,n=9,amp=.008);box(.36,1.245,0,.10,.012,.36,'beta',(0,0,.2),bev=.004)
    # T-shaped hand controller between the seats
    box(-.09,.80,0,.10,.09,.085,'grey',bev=.012);tube([(-.10,.54,0),(-.10,.79,0)],.018,'alu',12,0);lathe([(.034,0),(.034,.012),(.026,.022),(.030,.032),(.022,.042),(.026,.052),(.018,.062),(.014,.07)],(-.09,.843,0),(-.1,1,0),'rubber',20);cyl((-.096,.90,0),(-.11,.985,0),.011,.011,'steel',14);cyl((-.112,.99,-.062),(-.112,.99,.062),.0165,.0165,'rubber',18,.006)
    # hand holds with the low-gain antenna and the 16 mm camera
    for s in(-1,1):tube([(.50,.55,s*.20),(.52,1.02,s*.21),(.44,1.12,s*.21),(.37,1.12,s*.21)],.013,'alu',12,.05);cyl((.37,1.12,s*.21),(.45,1.12,s*.21),.019,.019,'rubber',16)
    box(.52,1.17,.26,.15,.09,.055,'dark',bev=.008);cyl((.595,1.175,.26),(.645,1.175,.26),.02,.022,'dark',18);cyl((.642,1.175,.26),(.647,1.175,.26),.018,.018,'glass',18);cyl((.52,1.21,.232),(.52,1.21,.202),.045,.045,'grey',26)
def front():
    # communications relay, its radiator mirrors and blankets
    pillow(1.52,.80,0,.20,.40,.44,'beta',puff=.014,seed=11,n=14);box(1.52,1.008,0,.17,.012,.40,'mirror',bev=.003);box(1.52,1.002,0,.19,.012,.42,'grey',bev=.003);pillow(1.60,1.05,0,.03,.12,.42,'foil',(0,0,-.5),puff=.006,seed=3,n=8,rnd=.01,amp=.006)
    box(1.405,.86,0,.02,.2,.3,'grey',bev=.004)
    for i in range(4):cyl((1.396,.80,-.10+i*.065),(1.375,.80,-.10+i*.065),.012,.012,'steel',14)
    # dish mast with its aiming handle
    tube([(1.42,.55,.32),(1.42,1.70,.32)],.0165,'alu',14,0);cyl((1.42,.95,.32),(1.42,1.05,.32),.026,.026,'dark',18);cyl((1.42,1.36,.32),(1.42,1.42,.32),.024,.024,'dark',18);cyl((1.42,1.68,.32),(1.42,1.80,.32),.028,.024,'grey',18);ball((1.42,1.82,.32),.034,'steel');tube([(1.40,1.72,.32),(1.28,1.70,.32),(1.20,1.66,.32)],.008,'alu',10,.04);cyl((1.20,1.66,.32),(1.12,1.62,.32),.015,.015,'rubber',14)
    tube([(1.44,1.66,.33),(1.48,1.35,.36),(1.47,1.05,.33),(1.50,.95,.24),(1.44,.86,.20)],.0065,'dark',8,.12);box(1.42,.60,.32,.07,.09,.07,'alu',bev=.01)
    # television camera on its remote-controlled mount
    tube([(1.5,.55,-.42),(1.5,1.13,-.42)],.0165,'alu',14,0);box(1.5,1.16,-.42,.10,.075,.10,'grey',bev=.012);cyl((1.5,1.19,-.42),(1.5,1.225,-.42),.035,.035,'steel',20)
    pillow(1.47,1.305,-.42,.34,.145,.155,'foil',puff=.007,seed=6,n=14,amp=.007,rnd=.015);box(1.47,1.392,-.42,.27,.012,.14,'mirror',bev=.003);cyl((1.64,1.30,-.42),(1.74,1.30,-.42),.043,.047,'dark',28);cyl((1.735,1.30,-.42),(1.742,1.30,-.42),.038,.038,'glass',28);box(1.72,1.365,-.42,.17,.006,.16,'foil',bev=.002);
    for s in(-1,1):box(1.72,1.33,-.42+s*.08,.17,.07,.005,'foil',bev=.002)
    tube([(1.32,1.29,-.42),(1.24,1.22,-.40),(1.27,1.0,-.36),(1.36,.86,-.18),(1.40,.82,-.10)],.0075,'dark',8,.10);box(1.5,.60,-.42,.07,.09,.07,'alu',bev=.01)
    # low-gain antenna
    tube([(.90,.55,-.60),(.90,.62,-.98),(.90,1.58,-.98)],.0085,'alu',10,.06);lathe([(0,0),(.02,0),(.028,.02),(.042,.13),(.040,.14),(0,.145)],(.90,1.575,-.98),(0,1,0),'beta',22)
    # maps, clips and cables along the frame
    box(.475,.95,-.12,.012,.20,.15,'beta',(0,0,.35),bev=.003);tube([(.76,.545,-.46),(.3,.555,-.47),(-.3,.55,-.47),(-.8,.555,-.46),(-1.1,.555,-.45)],.008,'dark',8,.05);tube([(.76,.545,.46),(.2,.558,.47),(-.4,.55,.465),(-1.2,.555,.45)],.0065,'dark',8,.05);tube([(1.36,.72,-.1),(1.2,.75,-.02),(.80,.62,.0),(.50,.60,.02),(.45,.75,.0)],.011,'dark',10,.12)
def aft():
    box(-1.2,.548,0,.60,.02,1.0,'alu',bev=.005)
    for z in(-.45,-.15,.15,.45):box(-1.2,.563,z,.60,.012,.03,'alu',bev=.004)
    # tool gate
    for z in(-.42,0,.42):tube([(-1.47,.56,z),(-1.47,1.30,z)],.012,'alu',12,0)
    for y in(.78,1.05,1.30):tube([(-1.47,y,-.42),(-1.47,y,.42)],.011,'alu',12,0)
    for z,y0,y1 in((-.33,.60,1.42),(-.22,.60,1.36),(.10,.60,1.45),(.21,.60,1.39),(.33,.60,1.48)):tube([(-1.505,y0,z),(-1.505,y1,z)],.0105,'alu',12,0);cyl((-1.505,y1-.13,z),(-1.505,y1,z),.0155,.0155,'rubber',14);[box(-1.488,y,z,.035,.022,.035,'dark',bev=.004) for y in(.78,1.05)]
    box(-1.505,.66,-.33,.012,.15,.12,'steel',bev=.004);box(-1.505,.62,.10,.02,.10,.16,'steel',bev=.004);tube([(-1.505,.60,.33),(-1.505,.58,.29),(-1.505,.55,.33),(-1.505,.58,.37)],.006,'steel',8,.02,closed=True)
    # rock box, sample bags and the big fabric bag
    box(-1.22,.70,.24,.30,.26,.46,'alu',bev=.02,seg=3);box(-1.22,.835,.24,.315,.022,.475,'alu',bev=.008);tube([(-1.22,.85,.14),(-1.22,.895,.15),(-1.22,.895,.33),(-1.22,.85,.34)],.008,'steel',10,.03)
    for s in(-1,1):box(-1.062,.80,.24+s*.13,.012,.06,.04,'steel',bev=.004)
    pillow(-1.21,.75,-.25,.33,.37,.40,'bag',puff=.03,seed=2,n=16,amp=.022,rnd=.05);tube([(-1.35,.945,-.25),(-1.30,1.03,-.25),(-1.12,1.03,-.25),(-1.07,.945,-.25)],.008,'web',8,.06);tube([(-1.21,.955,-.45),(-1.21,.95,-.05)],.01,'web',8,0)
    for i in range(3):pillow(-1.415,.90+i*.0,-.27+i*.27,.07,.20,.20,'beta',puff=.014,seed=20+i,n=9)
    tube([(-1.5,.55,.35),(-1.5,1.52,.35)],.0085,'alu',10,0) if 0 else None
def nozzle(p,d,r,l,mat='blue'):
    lathe([(r*.32,0),(r*.36,l*.06),(r*.30,l*.16),(r*.42,l*.30),(r*.66,l*.56),(r*.86,l*.80),(r,l),(r*.985,l+.002),(r*.96,l*.99),(r*.82,l*.78),(r*.60,l*.52),(r*.36,l*.28),(r*.24,l*.18),(0,l*.17)],p,d,mat,36,35)
    lathe([(r*.955,l*.985),(r*.81,l*.775),(r*.59,l*.515),(r*.35,l*.275),(r*.23,l*.176),(0,l*.17)],p,d,'burn',36,50)
def thrusters():
    for z in(-.66,.66):
        R=.112;prof=[(0,-.41)]+[(R*math.sin(a),-.30-.11*math.cos(a)) for a in[i*pi/16 for i in range(1,9)]]+[(R,.30)]+[(R*math.cos(a),.30+.11*math.sin(a)) for a in[i*pi/16 for i in range(1,9)]];lathe(prof,(-.86,.72,z),(1,0,0),'blue',36)
        for x in(-1.08,-.64):lathe([(R+.001,-.016),(R+.006,-.014),(R+.006,.014),(R+.001,.016)],(x,.72,z),(1,0,0),'steel',36);box(x,.60,z*.93,.03,.09,.09,'alu',bev=.006);tube([(x,.60,z*.93),(x,.53,z*.77)],.013,'alu',10,0)
        cyl((-1.40,.72,z),(-1.26,.72,z),.05,.05,'steel',24);box(-1.33,.785,z,.07,.05,.06,'dark',bev=.008);nozzle((-1.40,.72,z),(-1,0,0),.14,.35)
        for s in(-1,1):tube([(-1.27,.72+s*.03,z+.04),(-1.20,.72+s*.07,z+.07),(-1.12,.72+s*.02,z+.10)],.006,'steel',8,.03)
        cyl((1.18,.72,z),(1.44,.72,z),.05,.05,'blue',26,.02);nozzle((1.46,.72,z),(1,0,0),.115,.33);cyl((1.42,.72,z),(1.48,.72,z),.042,.038,'steel',22);tube([(1.25,.70,z),(1.25,.55,z*.76)],.012,'alu',10,0);tube([(1.20,.76,z),(1.05,.80,z*.98),(.72,.66,z*.92),(.40,.665,z*.94)],.0065,'steel',8,.08)
        s=1 if z>0 else -1;tube([(-.44,.665,s*.62),(.44,.665,s*.62)],.036,'blue',18,0);[cyl((x,.665,s*.62),(x+.02,.665,s*.62),.041,.041,'steel',20) for x in(-.42,-.14,.12,.40)]
        for x in(-.27,.27):cyl((x,.66,s*.64),(x,.66,s*.79),.043,.043,'steel',20);nozzle((x,.66,s*.78),(0,0,s),.10,.25)
        for x in(-.40,.40):tube([(x,.64,s*.62),(x,.53,s*.52)],.011,'alu',10,0)
        tube([(-.46,.72,z*.90),(-.42,.70,s*.60)],.008,'steel',8,0)
def dish():
    # gold mesh umbrella, twelve ribs, feed on the axis; local axis is up
    q,h=.485,.135;n=48;prof=[(q*i/10,h*(i/10)**2) for i in range(11)];lathe(prof,(0,0,0),(0,1,0),'goldmesh',n,80)
    for i in range(12):
        a=i*pi/6;P=[(math.cos(a)*q*t,h*t*t-.006,math.sin(a)*q*t) for t in(.05,.3,.5,.7,.85,1)];tube(P,.0042,'steel',6,.02)
    tube([(math.cos(i*pi/18)*q,h,math.sin(i*pi/18)*q) for i in range(36)],.0045,'steel',6,.01,closed=True);cyl((0,-.10,0),(0,.02,0),.034,.05,'grey',24);cyl((0,0,0),(0,.20,0),.012,.012,'alu',14);lathe([(0,0),(.04,0),(.05,.02),(.046,.075),(.02,.09),(0,.092)],(0,.19,0),(0,1,0),'beta',26)
    for a in(0,2.09,4.19):tube([(math.cos(a)*.24,.034,math.sin(a)*.24),(math.cos(a)*.03,.21,math.sin(a)*.03)],.0035,'alu',6,0)
def wheel():
    # axle along x; woven wire carcass with titanium chevrons, bump stop, spun hub
    pr=[(.292,.088),(.322,.108),(.366,.116),(.396,.098),(.408,.060),(.4110,.0),(.408,-.060),(.396,-.098),(.366,-.116),(.322,-.108),(.292,-.088)]
    n=72;S=[V((r,x)) for r,x in pr];k=len(S)
    for dr in(-1,1):
        vs=[];fs=[]
        for w in range(n):
            f0=w/n*2*pi+(.5 if dr>0 else 0)*2*pi/n;b=len(vs)
            for i,(r,x) in enumerate(pr):
                a=f0+dr*(i/(k-1)-.5)*.62;a2=f0+dr*((i+.5)/(k-1)-.5)*.62;e=.0011*(1 if (i+w)%2 else -1);c=V((x,math.cos(a)*(r+e),math.sin(a)*(r+e)));o=V((0,math.cos(a),math.sin(a)));t=V((1,0,0))
                for j in range(3):q=j*2.0944;p=c+(o*math.cos(q)+t*math.sin(q)*.6+V((0,-math.sin(a),math.cos(a)))*math.sin(q)*.8)*.0015;vs.append(C(p.x,p.y,p.z))
            for i in range(k-1):
                for j in range(3):fs.append((b+i*3+j,b+i*3+(j+1)%3,b+i*3+3+(j+1)%3,b+i*3+3+j))
        obj('wire',vs,fs,'steel')
    m=36
    for i in range(m):
        for s in(-1,1):
            vs=[];fs=[];N=5
            for u in range(N+1):
                t=u/N;x=s*(.004+t*.094);r=.4135-.0125*max(0,(abs(x)-.05)/.05)**2;a=(i+.5*0)/m*2*pi+t*.17
                for w,h in((-.0175,0),(.0175,0),(.0175,.0022),(-.0175,.0022)):vs.append(C(x,math.cos(a+w/r)*(r+h),math.sin(a+w/r)*(r+h)))
            for u in range(N):
                for j in range(4):fs.append((u*4+j,u*4+(j+1)%4,u*4+4+(j+1)%4,u*4+4+j))
            fs+=[(0,1,2,3),(N*4+3,N*4+2,N*4+1,N*4)];obj('chev',vs,fs,'ti',False)
    J=OB[-m*2:];me=join(J,'chev')
    for x in(-1,1):lathe([(.286,0),(.300,0),(.304,.006),(.304,.026),(.290,.030),(.286,.026),(.286,0)],(x*.078 if x>0 else -.078,0,0),(x,0,0),'spun',64)
    lathe([(.318,-.05),(.324,-.052),(.326,-.046),(.3245,0),(.326,.046),(.324,.052),(.318,.05),(.316,0),(.318,-.05)],(0,0,0),(1,0,0),'ti',64)
    for i in range(12):a=i*pi/6;tube([(-.0,math.cos(a)*.20,math.sin(a)*.20),(0,math.cos(a+.12)*.318,math.sin(a+.12)*.318)],.006,'steel',6,0)
    lathe([(.0,.052),(.045,.052),(.05,.046),(.075,.044),(.10,.030),(.20,.012),(.27,.055),(.288,.085),(.291,.083),(.274,.050),(.205,.006),(.10,.022),(.06,.0),(0,0)],(0,0,0),(1,0,0),'spun',64);lathe([(.288,-.085),(.27,-.055),(.20,-.004),(.12,.004),(.10,-.02),(0,-.02)],(0,0,0),(1,0,0),'spun',64)
    for i in range(10):a=i*pi/5;bolt((.040,math.cos(a)*.085,math.sin(a)*.085),(1,0,0),.008,'steel')
    lathe([(0,0),(.05,0),(.05,.012),(.042,.02),(0,.02)],(.05,0,0),(1,0,0),'grey',32)
    for i in range(8):a=(i+.5)*pi/4;lathe([(.026,0),(.030,.003),(.026,.006)],(.030,math.cos(a)*.16,math.sin(a)*.16),(1,.0,0),'spun',20)
def join(L,name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:
        o.select_set(True);bpy.context.view_layer.objects.active=o
        for m in list(o.modifiers):bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();r=bpy.context.view_layer.objects.active;r.name=name
    for o in L[1:]:OB.remove(o)
    return r
def remesh(L,name,vox,tris,smooth=6):
    o=join(L,name);m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox;bpy.ops.object.modifier_apply(modifier='r');s=o.modifiers.new('s','SMOOTH');s.factor=.5;s.iterations=smooth;bpy.ops.object.modifier_apply(modifier='s');t=len(o.data.polygons)*2;d=o.modifiers.new('d','DECIMATE');d.ratio=min(1,tris/t);bpy.ops.object.modifier_apply(modifier='d')
    for p in o.data.polygons:p.use_smooth=True
    return o
def man():
    x,z=-.35,-.42
    def limb(P,mat='suit'):
        L=[]
        for (a,ra),(b,rb) in zip(P,P[1:]):L.append(cyl(a,b,ra,rb,mat,18,.0));L.append(ball(b,rb*1.01,mat,n=18))
        return L
    L=[]
    # torso, hips, limbs: overlapping volumes fused into one suit
    L+=[ball((x-.03,1.34,z),.215,'suit',(.92,1.02,1.12)),ball((x-.03,1.14,z),.205,'suit',(.95,1.05,1.08)),ball((x-.02,.98,z),.20,'suit',(1.05,.72,1.12)),cyl((x-.01,1.40,z),(x+.0,1.53,z),.15,.125,'suit',24,0)]
    for s in(-1,1):
        L+=limb([((x+.02,.965,z+s*.105),.118),((x+.27,.985,z+s*.12),.112),((x+.50,1.0,z+s*.13),.098),((x+.60,.84,z+s*.13),.088),((x+.70,.69,z+s*.13),.080)])
        L+=[ball((x+.50,1.0,z+s*.13),.106,'suit')]
        sh=(x-.02,1.42,z+s*.215);el=(x+.17,1.15,z+(.31 if s>0 else -.30));wr=(x+.36,1.045,z+(.40 if s>0 else -.19));L+=[ball(sh,.105,'suit')]+limb([(sh,.098),(el,.082),(wr,.062)])+[ball(el,.086,'suit')]
    suit=remesh(L,'suit',.011,13000)
    for i in range(3):pass
    # boots and gloves
    B=[]
    for s in(-1,1):
        zz=z+s*.13;a=(x+.70,.68,zz);b=[cyl((x+.715,.72,zz),(x+.75,.62,zz),.080,.078,'rubber',20,0),ball((x+.80,.625,zz),.075,'rubber',(1.7,.62,.95)),ball((x+.88,.625,zz),.068,'rubber',(1.1,.62,1.0))];o=remesh(b,'boot',.009,2200,4);B.append(o)
        lathe([(.086,0),(.092,.006),(.092,.03),(.086,.036)],(x+.703,.735,zz),(.33,-1,0),'steel',28);box(x+.835,.578,zz,.30,.022,.145,'dark',(0,0,0),bev=.010,seg=3)
        W=(x+.36,1.045,z+(.40 if s>0 else -.19));H=(x+.43,1.035,z+(.43 if s>0 else -.12)) if s>0 else (x+.41,1.01,z-.10)
        g=[ball(H,.052,'rubber',(1.25,.62,.95))]
        for k in range(4):
            o=(k-1.5)*.024;g+=[cyl((H[0]+.03,H[1]+.004,H[2]+o),(H[0]+.095,H[1]-.012-.004*abs(k-1.5),H[2]+o),.014,.013,'rubber',12,0),ball((H[0]+.095,H[1]-.012,H[2]+o),.0135,'rubber'),cyl((H[0]+.095,H[1]-.012,H[2]+o),(H[0]+.112,H[1]-.045,H[2]+o),.013,.011,'rubber',12,0),ball((H[0]+.112,H[1]-.045,H[2]+o),.012,'rubber')]
        g+=[cyl((H[0]+.0,H[1]-.01,H[2]-s*.045),(H[0]+.055,H[1]-.03,H[2]-s*.062),.016,.013,'rubber',12,0),ball((H[0]+.055,H[1]-.03,H[2]-s*.062),.014,'rubber')];remesh(g,'glove',.0065,1800,2);d=(V(H)-V(W)).normalized();lathe([(.060,0),(.066,.005),(.066,.024),(.060,.030)],W,tuple(d),'steel' if s>0 else 'steel',28)
    # life-support backpack and its emergency oxygen on top
    pillow(x-.33,1.24,z,.24,.62,.46,'suit',(0,0,.12),puff=.016,seed=4,n=16,rnd=.04,amp=.010);pillow(x-.385,1.63,z,.22,.17,.42,'suit',(0,0,.12),puff=.010,seed=9,n=12,rnd=.035,amp=.007)
    box(x-.455,1.24,z,.012,.42,.30,'suit',(0,0,.12),bev=.005);box(x-.33,1.735,z+.12,.012,.09,.03,'dark',bev=.003);tube([(x-.36,1.71,z+.15),(x-.36,1.98,z+.15)],.0025,'steel',6,0)
    # chest pack, hoses, connectors
    box(x+.21,1.27,z,.085,.15,.25,'suit',(0,0,.12),bev=.018,seg=3);box(x+.254,1.27,z,.012,.11,.20,'grey',(0,0,.12),bev=.004)
    for k in range(4):cyl((x+.255,1.30,z-.075+k*.05),(x+.275,1.30,z-.075+k*.05),.012,.011,'dark',14)
    for s in(-1,1):
        for k in range(2):
            y=1.18-k*.09;p=(x+.165-k*.005,y,z+s*(.085+.03*k));lathe([(0,0),(.03,0),(.03,.014),(.022,.02),(0,.022)],p,(1,.05,s*.35),'red' if (s>0)==(k==0) else 'blue',22);tube([(p[0]+.02,y,p[2]),(p[0]+.05,y-.03,p[2]+s*.07),(x+.0,y-.02,z+s*.25),(x-.2,1.15,z+s*.22)],.016,'suit',12,.09)
    # helmet: white shell, neck ring, gold visor
    lathe([(.138,0),(.146,.006),(.146,.030),(.138,.036)],(x+.0,1.505,z),(.1,1,0),'steel',40)
    r=.175;c=(x+.02,1.665,z);bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=56,v_segments=36,radius=r);bmesh.ops.scale(bm,vec=(1.04,.98,1.06),verts=bm.verts);dl=[v for v in bm.verts if v.co.x>.052 and v.co.z<.112 and v.co.z>-.115 or v.co.z<-.142];bmesh.ops.delete(bm,geom=dl,context='VERTS');bmesh.ops.translate(bm,vec=C(*c),verts=bm.verts);o=fin(bm,'shell','beta');m=o.modifiers.new('t','SOLIDIFY');m.thickness=.010;m.offset=1
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=56,v_segments=36,radius=r-.006);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.x<-.02],context='VERTS');bmesh.ops.translate(bm,vec=C(*c),verts=bm.verts);fin(bm,'visor','visor')
    box(x+.075,1.838,z,.155,.010,.24,'beta',(0,0,-.13),bev=.004)
    for s in(-1,1):cyl((x+.035,1.665,z+s*.172),(x+.035,1.665,z+s*.192),.030,.026,'beta',22)
    # commander's stripes
    for s in(-1,1):
        e=(x+.075,1.285,z+(.262 if s>0 else -.257));lathe([(.0935,-.017),(.0960,-.016),(.0960,.016),(.0935,.017)],e,(.57,-.81,.28*s),'red',30)
    lathe([(.112,-.018),(.1145,-.017),(.1145,.017),(.112,.018)],(x+.29,.987,z+.121),(1,.06,.05),'red',34)
def sign():
    box(-1.60,.93,0,.022,.42,.96,'blue',bev=.006);a,b,c,d=(-1.6125,1.135,-.475),(-1.6125,1.135,.475),(-1.6125,.725,.475),(-1.6125,.725,-.475);o=obj('sign',[CP(q) for q in(a,b,c,d)],[(0,1,2,3)],'sign',False);face(o,(-1,0,0));art(o,a,b,d)
    for z in(-.36,.36):tube([(-1.59,.80,z),(-1.48,.80,z*1.1)],.010,'alu',8,0)
