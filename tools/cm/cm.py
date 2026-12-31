exec(open('/home/claude/cm/cmlib.py').read().replace('__file__','"/home/claude/cm/cm.py"'))
import numpy as np
from mathutils.geometry import tessellate_polygon
from PIL import Image,ImageDraw,ImageFont
dg=math.radians; EY=(-.6,.72,-.28)
def E(x,y,z): return V((x-EY[0],z-EY[2],y-EY[1]))     # reference axes (right, up, nose) to eye axes
POS=json.load(open(f'{HERE}/pos.json')); ST0=int(A.get('st',0))
BONE=mat('bone',(.60,.56,.49),.42,coat=.25,noise_=.07,scale=60); DRUM=mat('drum',(.72,.72,.70),.22,1,noise_=.08,scale=80); GUARD=mat('guard',(.50,.50,.49),.24,1); YEL=mat('yel',(.62,.36,.02),.5,noise_=.15,scale=60); VEL=mat('vel',(.60,.46,.40),1.0,nb=1.2,spec=.1); PAD=mat('pad',(.55,.53,.46),.9,noise_=.14,scale=50,nb=.9,spec=.2); INSU=mat('insu',(.36,.38,.35),.62,noise_=.2,scale=16,nb=.35); DARKW=mat('darkw',(.05,.028,.018),.35,noise_=.3,scale=30); LOCK=mat('lock',(.30,.315,.31),.5,noise_=.16,scale=18,nb=.3,worn=1); STRUT=mat('strut',(.62,.62,.60),.3,.85,noise_=.1,scale=40); NOMEX=mat('nomex',(.62,.61,.57),.95,noise_=.12,scale=60,nb=1.0,spec=.15)
# ---------- main display console
P=basis(E(-1.0659,.9982,.4612),(1,0,0),(0,-math.sin(dg(18.4)),-math.cos(dg(18.4)))); c0=lambda x,y:(x*U,-y*U)
OUT=[(0,1149),(0,880),(55,742),(395,330),(470,205),(640,20),(690,0),(862,0),(862,185),(1106,185),(1106,0),(1895,0),(1895,185),(2142,185),(2142,0),(2370,0),(2530,205),(2605,330),(2945,742),(3000,880),(3000,1149),(2020,1149),(1715,848),(1690,835),(1290,835),(1265,848),(980,1149)]
def artplate(mw,pts,w,h,mt,z=.0002):
    me=bpy.data.meshes.new('art'); tri=tessellate_polygon([[V((x,-y,0)) for x,y in pts]]); me.from_pydata([(x*w/3000,-y*w/3000,z) for x,y in pts],[],[tuple(reversed(t)) if 0 else t for t in tri]); me.update()
    if me.polygons[0].normal.z<0: me.flip_normals()
    uv=me.uv_layers.new()
    for lp in me.loops: x,y=pts[lp.vertex_index]; uv.data[lp.index].uv=(x/3000,1-y/1149)
    return link(me,mt,mw)
artplate(P,OUT,3000*U,0,mat('mdc',img='mdc.png',bump='mdc_b.png',rough=.52,noise_=.09,scale=26,nb=.2,bs=.5))
sheet([[V(c0(*p)) for p in OUT]],P,GRAY,.008,.0012,-.0100)
for a,b in zip(OUT,OUT[1:]+OUT[:1]):   # rounded edge trim
    tube([P@V((*c0(*a),.001)),P@V((*c0(*b),.001))],.0035,GRAYD,3,smooth=False)
q=[(975,1149),(1262,852),(1290,840),(1690,840),(1718,852),(2025,1149)]
for off_,r,m in((0,.011,BLACK),(-.016,.008,GRAYD)): tube([P@V((c0(*a)[0],c0(*a)[1]+off_,.006)) for a in q],r,m,4,smooth=False)
rs=random.Random(3)
def scr(x,y,s=1.25): put(SCREW,P,*c0(x,y),.0003,rs.random()*3,s)
for x,y in [(518,71),(638,97),(849,47),(848,160),(343,416),(413,407),(259,515),(249,537),(180,611),(167,637),(97,708),(70,759),(59,782),(41,887),(20,996),(70,1130),(182,1130),(291,1130),(400,1130),(511,1130),(622,1130),(733,1130),(806,1130),(95,840),(243,840),(477,737),(490,230),(805,230),(490,388),(805,463),(596,464),(570,463)]+[(849,215+54*i) for i in range(17)]+[(710,519),(706,543)]+[(704,632+33*i) for i in range(4)]+[(806,632+33*i) for i in range(4)]+[(909,484),(1029,484),(1151,484),(909,655),(1151,655),(909,766),(1151,766)]+[(1171,505+46*i) for i in range(6)]+[(1151,143),(1151,215),(1151,456),(1267,282),(1424,282),(1039,992),(1076,988),(967,1065),(1002,1062),(900,1112),(970,1135),(1150,915),(1114,922),(862,930),(882,1027)]+[(1313,69),(1390,69),(1466,69),(1313,183),(1390,183),(1466,183),(1530,69),(1605,69),(1682,69),(1530,183),(1605,183),(1682,183)]+[(1545,456),(1595,456),(1608,777),(1753,777),(1704,214),(1703,292),(1703,377),(1829,187),(1924,216),(2021,216),(2115,216),(2008,387),(2115,387),(2007,601),(2115,601),(1924,650),(2116,682),(2114,770)]+[(2155,47+54*i) for i in range(21)]+[(2184,122),(2300,122),(2381,175),(2478,247),(2322,226),(2370,393),(2515,380),(2627,434),(2650,421),(2690,434),(2588,253),(2710,516),(2810,612),(2633,643),(2606,650),(2191,528),(2349,528),(2191,718),(2349,718),(2355,496),(2208,496),(2885,1088),(2966,995),(2948,848),(2891,709),(2657,1104),(2766,1104),(2546,1104),(2436,1104),(2322,1104),(2185,1104)]+[(1816,857),(1856,883),(1846,911),(1920,985),(1932,957),(1993,1057),(2027,1130),(2061,1126),(2115,935),(2115,850),(2115,1035)]: scr(x,y)
for x,y in((312,463),(457,350),(459,455),(698,601),(760,601),(757,757),(816,502),(879,336),(884,541),(884,625),(884,710),(1156,196),(1262,184),(1310,455),(1207,555),(1310,555),(1492,243),(1515,284),(1188,837),(2113,628),(1995,670),(2110,705),(2303,151),(2304,205),(2387,205),(2335,400),(2542,457),(2540,512),(2607,480),(2495,278),(2495,348),(2189,495),(2335,495),(2183,584),(2176,689),(2765,613),(2837,718)): box(P,*c0(x,y),.0012,.0165,.0165,.0024,VEL,.0006)
box(P,*c0(1091,481),.0012,.072,.0085,.0024,VEL,.0006); box(P,*c0(1030,568),.0012,.0098,.105,.0024,VEL,.0006); box(P,*c0(1618,298),.0012,.100,.0135,.0024,VEL,.0006)
# toggles, with the wicket guards between them
CX_=lambda p:((p[0]+1.0659)*1410.1,(.9982-p[1])*1490.2)
NAMES={('P1',0):'emsMode',('P1',12):'transContr',('P1',17):'scCont',('P1',18):'cmcMode',('P1',22):'dvA',('P1',23):'dvB',('P1',26):'gmP1',('P1',27):'gmP2',('P1',28):'gmY1',('P1',29):'gmY2',('P1',44):'evtStart',('P2',0):'edsAuto',('P2',5):'sivbSep',('P2',6):'prpDump',('P2',7):'twoEng',('P2',8):'lvRates',('P2',9):'twr1',('P2',10):'twr2',('P2',11):'lvGuid',('P2',12):'lvStage',('P2',13):'xlunar',('P2',15):'probe',('P2',16):'probeRet',('P2',1):'finSep1',('P2',2):'finSep2',('P2',3):'cmsm1',('P2',4):'cmsm2',('P2',14):'mainRel',('P1',31):'elsLogic',('P1',32):'elsAuto',('P1',33):'rcsLogic',('P1',34):'cmDump'}
NEW9='finSep1 finSep2 cmsm1 cmsm2 mainRel elsLogic elsAuto rcsLogic cmDump'.split()
MOV={}   # objects that change with position
TG=(TOGU,TOGM,TOGD)
if LOD:
    PROXY[TOGM.name]=part([(cube(.003,.003,.017,0),T(0,0,.0125),0)],[STEEL])
bod=part([(lm([(.0125,0),(.0125,.0008),(.011,.0014),(.0085,.0014)],24),I,0)],[GUARD]); rows={}
for pn in('P1','P2','P3'):
    for i,p in enumerate(POS[pn+'_TOGGLE_POS']):
        if (pn,i) in(('P1',47),): continue
        x,y=CX_(p); nm=NAMES.get((pn,i)); 
        if pn=='P3' and abs(p[0]-.7212)<.002 and abs(p[1]-.2821)<.002: nm='sce'
        rows.setdefault((pn,round(y)),[]).append(x)
        box(P,*c0(x,y),-.0008,.0235,.034,.0042,GRAY,.001); put(bod,P,*c0(x,y),.0013)
        rc=None if nm and nm not in NEW9 else rs.choice((TOGM,TOGM,TOGU,TOGD) if pn!='P2' or y<500 else (TOGU,TOGU,TOGM)); o=put(TG[ST0] if nm else rc,P,*c0(x,y),.0017,0,1.12)
        if nm: ctl[nm]=dirof(P@V((*c0(x,y),.011))); MOV[nm]=('t',o,None)
def guard(x,y): a=c0(x,y); tube([P@V((a[0],a[1]+s*.0155,z)) for s,z in((-1,0),(-1,.012),(-.72,.0185),(.72,.0185),(1,.012),(1,0))],.0016,GUARD,3,smooth=False)
for (pn,y),xs in rows.items():
    xs.sort(); g=[]
    for i,x in enumerate(xs):
        if i==0 or x-xs[i-1]>60: g.append(x-18.5)
        if i+1<len(xs) and xs[i+1]-x<=60:
            d=xs[i+1]-x; g+=[x+d/2] if d<45 else [x+18.5,xs[i+1]-18.5]
        else: g.append(x+18.5)
    for x in g: guard(x,y)
# rotary knobs: bone-coloured pointers on a round skirt
RK=part([(lm([(.0275,0),(.0272,.004),(.0235,.0075),(.0215,.008)],44),I,0),(lm([(.0212,.008),(.0205,.0095),(0,.0095)],36),I,0),(cube(.0125,.047,.021,.0045,3),T(0,-.001,.0175),0),(cube(.0016,.013,.0006,0),T(0,.0165,.0281),1)],[BONE,BLACK])
if LOD: SKIP.add(bod.name); PROXY[RK.name]=part([(cube(.0125,.047,.024,.002,1),T(0,-.001,.014),0),(lm([(.027,0),(.0215,.008),(0,.0095)],10),I,0)],[BONE])
def rot_(x,y,a,s=1): return put(RK,P,*c0(x,y),.0004,dg(-a),s)
for pn,sel in(('P1',[200]),('P2',[8,-22,90,0]),('P3',[0,30,35,-62,-20])):
    for i,p in enumerate(POS[pn+'_ROT_POS']):
        x,y=CX_(p); o=rot_(x,y+(0 if pn!='P1' else 2),sel[i])
        if pn=='P1': ctl['emsFunc']=dirof(P@V((*c0(x,y),.02))); MOV['emsFunc']=('r',o,(180,212,-122+0))
if 1:
    a=c0(544,426); lathe([(.026,0),(.026,.004),(.0235,.0055)],DSTEEL,P@T(*a,0),40); lathe([(.0232,.003),(.023,.0065),(0,.0065)],BLACK,P@T(*a,0),40); box(P,*a,.0095,.009,.036,.008,WHITE,.004,M.Rotation(dg(0),4,'Z'))
# push buttons
def btnb(x,y,w,h,img,nm=None,fr=1,z=0):
    a=c0(x,y); w*=U;h*=U
    if fr: box(P,*a,.0022,w+.0034,h+.0034,.0050,BLACK,.001)
    o=link(cube(w,h,.007,.0016),BLACK,P@T(*a,.0062)); q=quad(P,a[0]-w*.46,a[1]-h*.46,a[0]+w*.46,a[1]+h*.46,.0099,mat('q'+img,img=img+'.png',rough=.4))
    if nm: ctl[nm]=dirof(P@V((*a,.0085))); MOV[nm]=('b',o,q)
for x,y,n,nm in((711,830,'b_les',None),(711,868,'b_can',None),(711,907,'b_sep','csmSep'),(801,793,'b_apx',None),(801,830,'b_drg',None),(801,868,'b_mnd',None),(801,907,'b_dmp',None),(328,890,'b_ull','ullage'),(328,935,'b_thr',None),(261,1002,'b_gdc','gdc')): btnb(x,y,30,30,n,nm)
btnb(410,434,42,34,'b_ma','alarm'); btnb(2519,565,42,34,'b_ma'); btnb(755,519,48,24,'b_ab')
box(P,*c0(268,908),.001,.040,.048,.0022,GRAYD,.001); lathe([(.012,.001),(.012,.005),(.009,.008),(.009,.013),(0,.014)],STEEL,P@T(*c0(268,908),.001),28)
for i in range(4): box(P,*c0(757,793+i*38.5),.0012,.028,.019,.003,MATTE,.001)
# live instruments: quads left for the app to draw
def spot(n,x,y,w,h,z=.0014): a=c0(x,y); quad(P,a[0]-w*U/2,a[1]-h*U/2,a[0]+w*U/2,a[1]+h*U/2,z-.0004,MATTE); mark(n,P,a[0],a[1],w*U,h*U,z)
def ringb(x,y,r,b=.0045,h=.006,m=None): lathe([(r*U,.0005),(r*U,h),(r*U+b*.4,h+.001),(r*U+b,h),(r*U+b+.0012,0)],m or DSTEEL,P@T(*c0(x,y),0),48)
def glassr(x,y,r,z=.0055): lathe([(0,z),(r*U,z)],IG,P@T(*c0(x,y),0),36)
for n,x,y,r in(('alt',765,130,55),('acc',374,545,37),('pc',460,815,38)): spot(n,x,y,2*r,2*r); ringb(x,y,r); glassr(x,y,r)
spot('dv',677,445,112,24); bezel(P,*c0(677,445),112*U,24*U,.004,.005); spot('evt',762,566,68,30); bezel(P,*c0(762,566),68*U,30*U,.0022,.003); spot('eng',755,680,80,118); bezel(P,*c0(755,680),80*U,118*U,.002,.0025); spot('lift',711,793,30,30,.0045); bezel(P,*c0(711,793),30*U,30*U,.0022,.005); spot('sps',678,391,96,15,.0065); spot('msn',1608,265,150,32); bezel(P,*c0(1608,265),150*U,32*U,.003,.004)
# entry monitor: white film behind glass in a heavy frame
bezel(P,*c0(678,315),118*U,126*U,.0135,.012,GRAYD,.006); quad(P,*c0(619,378),*c0(737,252),.0012,mat('film',(.72,.73,.70),.35,noise_=.04)); box(P,*c0(678,391),.003,.104,.017,.006,DSTEEL,.002)
box(P,*c0(789,398),.002,.034,.060,.005,BLACK,.002); lathe([(.0,-.0125),(.02,-.0125),(.02,.0125),(0,.0125)],DRUM,P@T(*c0(789,398),-.004)@M.Rotation(math.pi/2,4,'Y'),32); lathe([(.0205,-.002),(.0205,.002)],BLACK,P@T(*c0(789,398),-.004)@M.Rotation(math.pi/2,4,'Y'),32)
box(P,*c0(786,288),.001,.032,.060,.002,GRAYD,.001)
def drum(x,y,w,h,img,m='h'):   # curved-front tape meter between bright rollers
    a=c0(x,y); bezel(P,*a,w*U,h*U,.0035,.007,GRAYD); w_=w*U
    quad(P,a[0]-w_*.36,a[1]-h*U/2,a[0]+w_*.36,a[1]+h*U/2,.0012,mat('t_'+img,img=img+'.png',rough=.5))
    for s in(-1,1): o=lathe([(.0,-h*U/2),(w_*.13,-h*U/2),(w_*.13,h*U/2),(0,h*U/2)],DRUM,P@T(a[0]+s*w_*.40,a[1],-.001)@M.Rotation(math.pi/2,4,'X'),24)
    quad(P,a[0]-w_/2,a[1]-h*U/2,a[0]+w_/2,a[1]+h*U/2,.0062,IG)
for i in range(5): drum(551+i*24.6,824,23,98,'tp0' if i%2==0 else 'tp6')
for i,x in enumerate((1201,1280)): drum(x,377,68,112,f'tp{2+i}')
for i,x in enumerate((1862,1935,2010,2082)): drum(x,318,66,112,('tp2','tp3','tp4','tp4')[i])
drum(1951,554,68,112,'tp5'); drum(2036,554,68,112,'tp6'); drum(2098,554,44,112,'tp1')
for i,x in enumerate((2206,2282,2356,2432)): drum(x,320,66,112,('tp7','tp3','tp6','tp7')[i])
def rnd_(x,y,r,img): a=c0(x,y); ringb(x,y,r,.0045,.0055); quad(P,a[0]-r*U,a[1]-r*U,a[0]+r*U,a[1]+r*U,.0008,mat('r_'+img,img=img+'.png',rough=.6)); glassr(x,y,r,.0045)
for x,y,r,n in((1240,108,37,'xf0'),(1667,528,36,'xf1'),(1767,528,36,'xf2'),(1868,528,36,'xf3'),(1767,632,36,'xf4'),(1868,632,36,'xf5'),(1955,810,27,'xf6'),(2020,810,27,'xf7'),(2084,810,27,'xf8'),(2690,595,37,'dcA'),(2706,684,38,'dcV'),(2884,944,38,'acV'),(2238,615,26,'xf4')): rnd_(x,y,r,n)
for x in(2208,2248,2288,2330): ringb(x,457,14,.003,.004); lathe([(0,.0012),(.0095,.0012)],WHITE,P@T(*c0(x,457),0),20); box(P,*c0(x,457),.0016,.018,.004,.0006,MATTE,0)
def imq(x,y,w,h,img,z=.0012): a=c0(x,y); quad(P,a[0]-w*U/2,a[1]-h*U/2,a[0]+w*U/2,a[1]+h*U/2,z,mat('i_'+img,img=img+'.png',rough=.55))
for x,n in((1390,'cwl'),(1606,'cwr')): imq(x,126,185,96,n); bezel(P,*c0(x,126),185*U,96*U,.003,.004)
for y in(535,559): bezel(P,*c0(2266,y),38*U,12*U,.0015,.002,BLACK); imq(2266,y,38,12,'cnt')
# DSKY
box(P,*c0(1029,628),.0035,.180,.205,.009,GRAY,.002); Dz=.0082
imq(969,572,96,156,'ann',Dz+.0006); D=P@T(0,0,Dz); bezel(D,*c0(969,572),96*U,156*U,.004,.004); a=c0(1092,572); quad(D,a[0]-51*U,a[1]-78*U,a[0]+51*U,a[1]+78*U,.0004,mat('dskyg',(.022,.026,.024),.14,coat=1)); bezel(D,*a,102*U,156*U,.004,.004); mark('dsky',D,a[0],a[1],98*U,150*U,.0012)
KEYS={'VERB':(926,695),'NOUN':(926,729),'+':(960,679),'-':(960,712),'0':(960,746),'7':(995,679),'4':(995,712),'1':(995,746),'8':(1030,679),'5':(1030,712),'2':(1030,746),'9':(1064,679),'6':(1064,712),'3':(1064,746),'CLR':(1100,679),'PRO':(1100,712),'KEY REL':(1100,746),'ENTR':(1134,696),'RSET':(1134,729)}
for i,(k,(x,y)) in enumerate(KEYS.items()):
    a=c0(x,y); o=link(cube(.0212,.0212,.0085,.0022),BLACK,D@T(*a,.0042)); q=quad(D,a[0]-.0094,a[1]-.0094,a[0]+.0094,a[1]+.0094,.0086,mat(f'k{i}',img=f'k{i}.png',rough=.45)); ctl['k:'+k]=dirof(D@V((*a,.0085))); MOV['k:'+k]=('b',o,q)
# attitude balls
def fdai(n,x,y):
    a=c0(x,y); Q=P@T(*a,0); r=129*U; lathe([(r,0),(r,.010),(r*.97,.013),(r*.89,.0125),(r*.875,.010),(r*.875,.004)],GRAY,Q,72); lathe([(r*.875,.0045),(r*.60,.0035),(r*.56,.0035),(r*.52,-.03)],BLACK,Q,72); lathe([(0,-.022),(r*.53,-.022)],MATTE,Q,40)
    for i in range(72):
        t=i*math.tau/72; L_=.0075 if i%6==0 else .0042; box(Q@M.Rotation(t,4,'Z'),0,r*.60+L_/2,.0042,.0007,L_,.0004,WHITE,0)
    for ang in(0,math.pi,-math.pi/2):
        Q2=Q@M.Rotation(ang,4,'Z'); box(Q2,0,r*.80,.0055,r*.86,.0085,.0025,WHITE,.0006)
        for i in range(9): box(Q2,(i-4)*r*.1,r*.735,.0045,.0008,.005 if i%4 else .008,.0004,WHITE,0)
    lathe([(0,.010),(r*.87,.0095)],IG,Q,48); mark(n,P,a[0],a[1],r*1.08,r*1.08,-.001)
fdai('ball1',554,621); fdai('ball2',1025,343)
# thumbwheels and counters
def wheel(x,y,w=18,h=46,rz=0): a=c0(x,y); box(P,*a,.001,(w+8)*U,(h+8)*U,.003,GRAYD,.001,M.Rotation(rz,4,'Z')); q=quad(P@T(*a,0)@M.Rotation(rz,4,'Z'),-w*U/2,-h*U/2,w*U/2,h*U/2,.003,mat('i_tw',img='tw.png',rough=.4))
for y in(965,1018,1070):
    lathe([(.0165,0),(.0165,.003),(.0145,.004)],GRAYD,P@T(*c0(112,y),0),32)
    lathe([(0,-.0055),(.013,-.0055),(.013,.0055),(0,.0055)],BLACK,P@T(*c0(112,y),.0005)@M.Rotation(math.pi/2,4,'Y'),40)
    for i in range(14): t=math.pi*(i+.5)/14; box(P@T(*c0(112,y),.0005)@M.Rotation(t-math.pi/2,4,'X'),0,0,.0131,.011,.0009,.0008,GRAYD,0)
    bezel(P,*c0(180,y+2),34*U,14*U,.002,.0025,BLACK); imq(180,y+2,34,14,'cnt')
wheel(560,907,16,30); wheel(640,907,16,30,math.pi/2); wheel(2069,725); wheel(2326,986); wheel(2326,1068)
sheet([rnd([V(c0(*p)) for p in((74,1105),(211,1105),(211,930),(74,930))],.004)],P@T(0,0,0),GRAY,.0008,.0004,-.0002)
# striped flags
fl=part([(cube(.0165,.0165,.004,.0008),I,0),(cube(.0105,.0105,.0006,0),T(0,0,.0022),1)]+[(cube(.002,.0145,.0004,0),T(-.0035+i*.0037,0,.0026)@M.Rotation(dg(-45),4,'Z')@M.Scale(.62,4),2) for i in range(3)],[GRAYD,BLACK,WHITE])
for x,y in [(1188,162),(1188,186)]+[(1353+36.3*i,y) for i in range(4) for y in(322,453,567,679)]+[(1280,679),(1317,679),(2393,423),(2541,423)]+[(2394+36.3*i,y) for i in range(3) for y in(464,764)]+[(2505+36.3*i,y) for i in range(3) for y in(649,764)]+[(2205,767),(2241,767),(2644,889),(2645,932)]: put(fl,P,*c0(x,y),.0008)
for x,y in((2029,586),): box(P,*c0(1530,586),.002,.012,.012,.004,RED,.001)
for x,y in((538,1063),(2035,638),(2792,687)): lathe([(.0085,0),(.0085,.003),(.0125,.003),(.0125,0)],RED,P@T(*c0(x,y),.001),28); lathe([(0,.0006),(.0085,.0006)],MATTE,P@T(*c0(x,y),.001),20)
# post-landing vent handle, padded rail along the top edge
box(P,*c0(1763,128),.0008,.075,.095,.002,GRAY,.004); tube([P@V((*c0(1763,85),.012)),P@V((*c0(1763,105),.02)),P@V((*c0(1763,150),.02)),P@V((*c0(1763,176),.012))],.0068,STEEL)
tube([P@V((*c0(1112,22),.03)),P@V((*c0(1210,22),.03)),P@V((*c0(1290,45),.034)),P@V((*c0(1700,45),.034)),P@V((*c0(1790,22),.03)),P@V((*c0(1885,22),.03))],.0125,STRUT,smooth=False)
for x in(1118,1880): box(P,*c0(x,22),.018,.02,.036,.036,DSTEEL,.003)
for x in(984,2018):   # couch strut fittings seen through the two notches
    box(P,*c0(x,90),-.10,.17,.15,.01,DARKW,.001); lathe([(.032,-.2),(.032,.5),(.036,.5),(.036,.95)],STRUT,P@T(*c0(x,70),-.06)@M.Rotation(dg(-62),4,'X'),32)
    box(P,*c0(x-14 if x<1500 else x+14,74),.024,.03,.075,.03,BONE,.004,M.Rotation(dg(-22 if x<1500 else 22),4,'Z'))
    for i in range(9): box(P@T(*c0(x-34 if x<1500 else x+34,122),.03)@M.Rotation(dg(-22 if x<1500 else 22),4,'Z'),0,-.03+i*.0082,0,.026,.0083,.008,YEL if i%2 else BLACK,0)
# ---------- surrounding panels, each laid on the plane its own controls lie in
F_=next(f for f in['/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf'])
WRD='MN A|MN B|BAT C|AC 1|AC 2|GDC|BMAG|SPS|RCS|ELS|EDS|PYRO|HTR|SEQ|INV 1|INV 2|FC 1|FC 2|LOGIC|VHF|S BAND|PTT|VOX|SENS|MASTER|VOL|FLOOD|NUM|INTGL|SUIT|PWR|TONE|MODE|INTERCOM|PAD COMM|AUDIO'.split('|')
def side(n,tg,cb,ro,up,margin=.022,thick=.05,extra=None):
    g=lambda k:[E(*p) for p in POS.get(f'P{n}_{k}_POS',[])]
    a=[(p,'t') for p in g('TOGGLE')]+[(p,'c') for p in g('CB')]+[(p,'r') for p in g('ROT')]+[(p,'w') for p in g('TW')]
    X=np.array([list(p) for p,_ in a]); m=X.mean(0); u_,s_,vt=np.linalg.svd(X-m); nn=V(vt[2]); nn=nn if nn.dot(V((.0,0,0))-V(m))>0 else -nn
    v=V(up)-nn*V(up).dot(nn); v=v.normalized(); u=v.cross(nn).normalized(); Q=M(((u.x,v.x,nn.x,m[0]),(u.y,v.y,nn.y,m[1]),(u.z,v.z,nn.z,m[2]),(0,0,0,1))); Qi=Q.inverted(); L=[(Qi@p,k) for p,k in a]
    x0,x1=min(p.x for p,_ in L)-margin,max(p.x for p,_ in L)+margin; y0,y1=min(p.y for p,_ in L)-margin,max(p.y for p,_ in L)+margin; z=min(p.z for p,_ in L)*.0-.002
    w,h=x1-x0,y1-y0; box(Q,(x0+x1)/2,(y0+y1)/2,z-thick/2-.0004,w,h,thick,GRAY,.004)
    s=3000; im=Image.new('RGB',(int(w*s),int(h*s)),(110,113,113)); d=ImageDraw.Draw(im); f=ImageFont.truetype(F_,14); fb=ImageFont.truetype(F_,16); R=random.Random(n); d.rectangle((12,12,im.size[0]-12,im.size[1]-12),outline=(148,150,148),width=3)
    for p,k in L:
        X_,Y_=(p.x-x0)*s,(y1-p.y)*s; o=.0128 if k=='c' else .0195 if k=='t' else .03; d.text((X_,Y_-o*s),R.choice(WRD),font=f,fill=(236,236,230),anchor='mm')
        if k!='c': d.text((X_,Y_+o*s),R.choice(('OFF','ON','AUTO','STBY','T|R','MNA')),font=f,fill=(236,236,230),anchor='mm')
    im.save(f'{HERE}/tex/sd{n}.png'); quad(Q,x0+.001,y0+.001,x1-.001,y1-.001,z+.0002,mat(f'sd{n}',img=f'sd{n}.png',rough=.52,noise_=.1,scale=26,nb=.2))
    for p,k in L:
        q=Q@T(p.x,p.y,z)
        if k=='t': put(bod,q,0,0,.0004); put(R.choice((TOGU,TOGM,TOGD)),q,0,0,.0006,0,1.1); [tube([q@V((e*.0132,s_*.0145,zz)) for s_,zz in((-1,0),(-1,.012),(-.7,.0175),(.7,.0175),(1,.012),(1,0))],.0015,GUARD,2,smooth=False) for e in(-1,1)]
        elif k=='c': put(CB if R.random()<.85 else CBW,q,0,0,.0004)
        elif k=='r': put(RK,q,0,0,.0004,R.uniform(-1.3,1.3),.82)
        else: box(q,0,0,.001,.019,.034,.004,GRAYD,.001); quad(q,-.006,-.014,.006,.014,.0034,mat('i_tw',img='tw.png',rough=.4))
    for ix in(.008,w/2,w-.008):
        for iy in(.008,h-.008): put(SCREW,Q,x0+ix,y0+iy,z+.0003,R.random()*3)
for n in(4,5,6,7,8,9,10,13,15): side(n,0,0,0,(0,0,1))
# ---------- cone-shaped cabin wall, tunnel, windows, hatch
AX=E(0,0,0); TH=math.atan(.6); rw=lambda z:1.50-.6*(z+.24)
def cone(az,z,r=None): r=rw(z) if r is None else r; a=dg(az); return E(r*math.sin(a),r*math.cos(a),z)   # az measured from the hatch, to the right
def frame(az,z,out=0):   # on the wall: x to the right (increasing az), y toward the nose, z into the cabin
    a=dg(az); R=V((math.sin(a),0,math.cos(a))); f=V((0,1,0)); t=V((math.cos(a),0,-math.sin(a))); g=f*math.cos(TH)-R*math.sin(TH); n=-(R*math.cos(TH)+f*math.sin(TH)); p=cone(az,z)-n*out; return M(((t.x,g.x,n.x,p.x),(t.y,g.y,n.y,p.y),(t.z,g.z,n.z,p.z),(0,0,0,1)))
WIN=[('L',-31.5,.17),('R',31.5,.17),('SL',-55,-.09),('SR',55,-.09),('H',0,.16)]; HOL=[(a,z,(9.5 if n in'LR' else 6.5 if n!='H' else 7.5),(.13 if n in'LR' else .105 if n!='H' else .10)) for n,a,z in WIN]
def wall(pr,mt,n=240,holes=True):
    vs=[];fs=[]
    for r,z in pr:
        for i in range(n): vs.append(cone(i*360/n,z,r))
    for j in range(len(pr)-1):
        zc=(pr[j][1]+pr[j+1][1])/2
        for i in range(n):
            az=(i+.5)*360/n; az=az-360 if az>180 else az
            if holes and any(abs(az-a)<da and abs(zc-z)<dz for a,z,da,dz in HOL): continue
            k=(i+1)%n; fs.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    me=bpy.data.meshes.new('wall'); me.from_pydata([tuple(v) for v in vs],[],fs); return link(me,mt,None,True)
zs=[-.24+i*.02 for i in range(55)]; wall([(rw(z),z) for z in zs],INSU); wall([(1.50,-1.10),(1.49,-.84),(1.50,-.24)],LOCK,96,False); wall([(.86,.835),(.40,.94),(.375,.96),(.36,1.35)],SHELL,72,False)
link(cube(3.2,.03,3.2,0),SHELL,T(*E(0,0,-1.10)))
for i in range(4): lathe([(.38,-.012),(.395,0),(.38,.012)],GRAY,T(*E(0,0,.98+i*.1))@M.Rotation(math.pi/2,4,'X'),48)
lathe([(0,0),(.33,.0),(.345,.02),(.345,.05)],GRAY,T(*E(0,0,1.3))@M.Rotation(math.pi/2,4,'X'),64)
for i in range(6): t=i*math.tau/6; link(cube(.3,.02,.02,.004),GRAY,T(*E(.17*math.cos(t),.17*math.sin(t),1.285))@M.Rotation(-t,4,'Y'))
for az in(-76,-44,-19,19,44,76,100,-100):   # longerons and ring frames with rivets
    for z0 in(0,):
        a,b=cone(az,-.22),cone(az,.80); Q=frame(az,.29); box(Q,0,0,.008,.03,1.24,.016,GRAY,.003)
        for i in range(26): put(RIVET,Q,-.009 if i%2 else .009,-.6+i*.048,.0163)
for z in(-.225,.36,.70):
    for az in range(-112,113,2):
        if abs(az)<19 and z<.6 and z>-.2: continue
        if any(abs(az-a)<da+1.5 and abs(z-zz)<dz+.03 for a,zz,da,dz in HOL): continue
        Q=frame(az,z); box(Q,0,0,.007,rw(z)*dg(2)+.001,.034,.014,GRAY,.001); put(RIVET,Q,0,.010,.0143); put(RIVET,Q,0,-.010,.0143)
def win(n,az,z):
    Q=frame(az,z); rr=n in'LR'; s=-1 if az<0 else 1
    if rr: g=[V((s*x,y)) for x,y in((-.105,-.135),(.09,-.12),(.125,.03),(.045,.155),(-.085,.155))]
    elif n=='H': g=[V((.112*math.cos(t*math.tau/40),.112*math.sin(t*math.tau/40))) for t in range(40)]
    else: g=[V((s*x,y)) for x,y in((-.13,-.115),(.12,-.13),(.145,.075),(-.105,.115))]
    g=rnd(g,.045,8) if n!='H' else g
    if s<0 and n!='H': g=g[::-1]
    big=[V((x,y)) for x,y in((-.23,-.20),(.23,-.20),(.23,.23),(-.23,.23))]
    big=rnd(big,.05); hh=.0 if n!='H' else .0
    sheet([big,off(g,.018)],Q,GRAY,.004,.0015,.004)
    deep=.07 if rr else .05
    N=len(g)   # tunnel through the wall and the frames of the inner and outer panes
    vs=[];fs=[]
    for zz,o in((.012,.022),(-deep*.5,.006),(-deep,.0),(-deep-.03,.0)):
        for p in off(g,o): vs.append((p.x,p.y,zz))
    for j in range(3):
        for i in range(N): k=(i+1)%N; fs.append((j*N+i,j*N+k,(j+1)*N+k,(j+1)*N+i))
    me=bpy.data.meshes.new('tun'); me.from_pydata(vs,[],fs); link(me,GRAYD,Q,True)
    sheet([off(g,.034),off(g,.014)],Q,GRAY,.005,.002,.014); sheet([off(g,.012),off(g,-.003)],Q,BLACK,.003,.001,-deep*.55); sheet([off(g,.012),off(g,-.004)],Q,DSTEEL,.003,.001,-deep)
    sheet([off(g,.004)],Q,GLASS,.0004,0,-deep*.6); sheet([off(g,.004)],Q,GLASS,.0004,0,-deep*1.1)
    m=off(g,.024); L_=0
    for i in range(len(m)):
        a,b=m[i],m[(i+1)%len(m)]; d=(b-a).length; L_+=d
        while L_>.03 and d>1e-6: L_-=.03; q=b-(b-a)*(L_/d); put(SCREW,Q,q.x,q.y,.0195,rs.random()*3,.8)
    if rr:   # scale marks on the commander's pane
        for i in range(6): box(Q,s*(-.04+.0*i),-.06+i*.03,-deep*.6+.001,.035 if i%2 else .02,.0009,.0003,YEL,0)
    # light-tight sleeve to the outside
    vs=[];fs=[]; o=off(g,.03)
    for zz in(-.002,-.30):
        for p in o: k=1 if zz>-.1 else 3.2; vs.append((p.x*k,p.y*k,zz))
    N=len(o)
    for i in range(N): k=(i+1)%N; fs.append((i,k,N+k,N+i))
    me=bpy.data.meshes.new('slv'); me.from_pydata(vs,[],fs); link(me,MATTE,Q)
for n,a,z in WIN: win(n,a,z)
# side hatch: thick door, linked latches round the edge, gearbox and handle
Q=frame(0,.13,.0); o=[V(p) for p in((-.40,-.41),(.40,-.41),(.36,.40),(-.36,.40))]; hr=[V((.135*math.cos(t*math.tau/48),.135*math.sin(t*math.tau/48)+.03)) for t in range(48)]
sheet([rnd(o,.07),hr],Q,SHELL,.012,.004,.022); sheet([rnd(off(o,.05),.09),rnd(off(o,.012),.075)],Q,GRAY,.014,.003,.016)
for a,b in((-.18,0),(.18,0)): box(Q,a,-.03,.036,.012,.66,.012,GRAY,.002)
LK=[(-.355,y) for y in(-.32,-.16,0,.16,.31)]+[(.355,y) for y in(-.32,-.16,0,.16,.31)]+[(x,-.375) for x in(-.2,0,.2)]+[(x,.365) for x in(-.18,0,.18)]
for x,y in LK: lathe([(0,.0),(.02,.0),(.02,.018),(.012,.024),(.012,.034),(0,.034)],DSTEEL,Q@T(x,y,.03),20); box(Q,x+(.028 if x<-.3 else -.028 if x>.3 else 0),y+(.028 if y<-.35 else -.028 if y>.35 else 0),.045,.05 if abs(x)>.3 else .016,.016 if abs(x)>.3 else .05,.012,STEEL,.003)
pth=[(-.355,-.32),(-.355,.31),(-.18,.365),(.18,.365),(.355,.31),(.355,-.32),(.2,-.375),(-.2,-.375),(-.355,-.32)]
for a,b in zip(pth,pth[1:]): tube([Q@V((*a,.052)),Q@V((*b,.052))],.0065,STEEL,4,smooth=False)
box(Q,.10,-.20,.06,.14,.12,.07,GRAY,.012); lathe([(0,.1),(.035,.1),(.042,.09),(.042,.05)],DSTEEL,Q@T(.10,-.20,0),32); tube([Q@V((.10,-.20,.11)),Q@V((.02,-.215,.125)),Q@V((-.10,-.235,.125)),Q@V((-.19,-.25,.115))],.0105,STEEL,5); lathe([(0,0),(.014,0),(.0155,.01),(.0155,.09),(.012,.1),(0,.102)],BLACK,Q@T(-.17,-.247,.118)@M.Rotation(dg(100),4,'Z')@M.Rotation(math.pi/2,4,'X'),20)
box(Q,-.2,-.2,.045,.09,.12,.03,GRAY,.008); lathe([(0,.06),(.03,.06),(.036,.05),(.036,.03)],RED,Q@T(-.2,-.2,.02),28)
# tie bar between the couch struts, handholds, floodlight fixtures
for s in(-1,1):
    a,b=E(s*.36,1.02,.40),E(s*.62,1.10,-.62); tube([a,b],.030,STRUT,6,smooth=False); tube([a+(b-a)*.30,b],.036,GRAY,6,smooth=False)
    for t in(.02,.30): d=(b-a).normalized(); lathe([(.034,-.012),(.042,-.008),(.042,.008),(.034,.012)],DSTEEL,M.Translation(a+(b-a)*t)@d.to_track_quat('Z','Y').to_matrix().to_4x4(),32)
    a,b=E(s*1.14,.42,.30),E(s*.86,1.06,-.02)
    tube([E(s*.93,.90,.26),E(s*.90,.91,.22),E(s*.96,.98,.10),E(s*1.0,1.0,.06)],.0095,STEEL)
FL=mat('flood',(.9,.9,.85),.4,emit=(1,.95,.86),es=float(A.get('flood',0)))
FLP=[(-.80,.93,.13,-44),(-1.17,.45,-.12,-70),(.80,.93,.13,44),(1.17,.45,-.12,70)]
for x,y,z,az in FLP:
    Q=frame(az,z if abs(az)<50 else -.16); box(Q,0,-.03,.03,.05,.26,.05,GRAY,.006); box(Q,0,-.03,.056,.034,.23,.004,FL,.001)
# ---------- couches: frames, white fabric, headrest, armrests with the two hand controllers
def cushion(c,sx,sy,sz,m=PAD,bev=.03,am=.006,seed=0):
    me=cube(sx,sy,sz,bev,4); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=2 if LOD else 6,use_grid_fill=True)
    for v in bm.verts: v.co+=noise.noise_vector(v.co*11+V((seed*3.1,0,seed)))*am
    bm.to_mesh(me); bm.free(); return link(me,m,T(*c),True)
for k,x in enumerate((-.6,0,.6)):
    cushion(E(x,.42,-.60),.46,.07,.86,seed=k); cushion(E(x,.90,-.55),.30,.09,.20,seed=k+5)
    for s in(-1,1): cushion(E(x+s*.165,.90,-.47),.055,.16,.18,seed=k+s); tube([E(x+s*.25,1.0,-.60),E(x+s*.25,.0,-.60),E(x+s*.25,-.06,-.50),E(x+s*.25,-.06,-.06)],.019,GRAY,5,smooth=False)
    cushion(E(x,-.075,-.30),.44,.52,.06,seed=k+9); cushion(E(x,-.33,-.03),.42,.06,.44,seed=k+13); box(I,*E(x,-.55,.02),.44,.05,.03,GRAYD,.004); tube([E(x-.25,1.0,-.60),E(x+.25,1.0,-.60)],.019,GRAY,5,smooth=False)
    # straps and buckle
    for s in(-1,1): 
        vs=[];pts=[E(x+s*.11,.80,-.545),E(x+s*.10,.55,-.50),E(x+s*.05,.24,-.47),E(x,.12,-.45)];w_=.022
        for p in pts: vs+=[(p.x-w_,p.y,p.z),(p.x+w_,p.y,p.z)]
        me=bpy.data.meshes.new('st'); me.from_pydata(vs,[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(3)]); link(me,NOMEX)
    lathe([(0,.02),(.032,.02),(.038,.012),(.038,0)],DSTEEL,T(*E(x,.12,-.46))@M.Rotation(math.pi/2,4,'X'),28)
    if k==0:
        for s in(-1,1): box(I,*E(x+s*.30,.20,-.26),.075,.42,.03,GRAY,.008); cushion(E(x+s*.30,.222,-.30),.07,.30,.028,PAD,.012,.002,s)
def hand():   # nose is y, up is z in eye axes; the grips stand out of the armrest ends toward the panel
    global CTLQ
    box(I,*E(-.30,.195,-.02),.10,.11,.075,GRAYD,.012); box(I,*E(-.90,.195,-.02),.11,.11,.09,GRAYD,.012)
    CTLQ={'aca':[list(r) for r in T(*E(-.30,.235,.0))@M.Rotation(dg(-14),4,'X')],'ttca':[list(r) for r in T(*E(-.90,.20,.035))@M.Rotation(-dg(62),4,'X')]}
    ctl['aca']=dirof(E(-.30,.305,-.0)); ctl['ttca']=dirof(E(-.90,.24,.09)); ctl['acaQ']=CTLQ['aca']; ctl['ttcaQ']=CTLQ['ttca']
    lathe([(.045,-.006),(.044,.004),(.03,.01),(.027,.018)],IVORY,M(CTLQ['aca'])@T(0,0,-.018),32); lathe([(.058,-.012),(.058,.0),(.05,.006)],BLACK,M(CTLQ['ttca'])@T(0,0,-.004),32)
hand()
# ---------- lower equipment bay, stowage lockers and side bays
R2=random.Random(9)
def lockers(o,u,v,n,nx,ny,w,h):   # a wall of doors; o corner, u and v unit directions
    Q=M(((u[0],v[0],n[0],o[0]),(u[1],v[1],n[1],o[1]),(u[2],v[2],n[2],o[2]),(0,0,0,1))); box(Q,w*nx/2,h*ny/2,-.03,w*nx,h*ny,.04,GRAYD,.002)
    for i in range(nx):
        for j in range(ny):
            x,y=(i+.5)*w,(j+.5)*h; box(Q,x,y,.0,w-.012,h-.012,.018,LOCK if R2.random()<.8 else GRAY,.004); r=R2.random()
            if r<.55: box(Q,x,y-h*.30,.014,.05,.018,.012,DSTEEL,.003)
            elif r<.8:
                for a in range(3): put(RK if a==1 else KN,Q,x+(a-1)*w*.27,y,.0095,R2.uniform(-1,1),.8)
            else:
                for a in range(3):
                    for b in range(2): put(TOGU,Q,x+(a-1)*w*.24,y+(b-.5)*h*.35,.0095)
            for a,b in((-1,-1),(1,-1),(-1,1),(1,1)): put(SCREW,Q,x+a*(w/2-.016),y+b*(h/2-.016),.0095,R2.random()*3,1.2)
            if R2.random()<.4: box(Q,x+w*.25,y+h*.25,.010,.03,.03,.003,VEL,.0005)
lockers(E(-1.08,-.70,-1.0),(1,0,0),(0,1,0),(0,0,1),9,6,.24,.275)
lockers(E(-1.09,-.68,-.98),(0,0,1),(0,1,0),(1,0,0),4,3,.24,.24); lockers(E(1.09,-.68,-.98),(0,0,1),(0,1,0),(-1,0,0),4,3,.24,.24)
lockers(E(-1.09,-.68,-.24),(0,0,1),(0,1,0),(1,0,0),3,3,.235,.17); lockers(E(1.09,-.68,-.24),(0,0,1),(0,1,0),(-1,0,0),3,3,.235,.17)
for s in(-1,1): box(I,*E(s*.72,.165,.42),.72,.44,.03,GRAY,.004); box(I,*E(s*1.20,.17,-.02),.30,.44,.03,GRAY,.004)
box(I,*E(0,-.02,.20),.60,.30,.36,GRAY,.01) if 0 else None
for s in(-1,1): box(I,*E(s*.44,-.25,.44),.03,.40,.82,LOCK,.004); box(I,*E(s*.78,-.25,.62),.66,.03,.84,LOCK,.004)
link(cube(.92,.02,.5,.004),LOCK,T(*E(0,.62,.66)))
for i in range(12): x=-.95+i*.017; tube([E(x,-.55,.36),E(x+.01,-.3,.34+.004*(i%3)),E(x+.02,.0,.35),E(x+.02,.14,.40)],.005,[KAP,WIRE,HOSE][i%3],3)
for s,x in((-1,-.98),(-1,-1.02),(1,.98)): tube([E(x,.30,-.70),E(x+.04,.12,-.55),E(x+.13,.02,-.42),E(x+.22,.05,-.40),E(x+.27,.2,-.46)],.019,HOSE,8)
# navigation station in the lower bay: eyepieces, second computer keyboard, optics controls
N_=E(0,-.688,.315); NQ=M(((1,0,0,N_[0]),(0,1,0,N_[1]),(0,0,1,N_[2]),(0,0,0,1))); un=.00165; nx=lambda x,y:((x-220)*un,(155-y)*un)
box(NQ,0,0,.012,440*un+.012,310*un+.012,.05,GRAY,.006); quad(NQ,-220*un,-155*un,220*un,155*un,.0375,mat('nav',img='nav.png',rough=.52,noise_=.1,scale=26,nb=.2)); NP=NQ@T(0,0,.0376)
for k,(x,r_) in enumerate(((120,.043),(320,.036))):
    a=nx(x,86); lathe([(r_*1.7,0),(r_*1.7,.012),(r_*1.45,.016)],DSTEEL,NP@T(*a,0),40); lathe([(r_,.010),(r_,.055),(r_*.92,.062),(r_*.92,.085),(r_*1.12,.09),(r_*1.12,.105),(r_*.9,.115),(r_*.62,.113)],BLACK,NP@T(*a,0),40); lathe([(0,.100),(r_*.64,.100)],mat('eye2',(.03,.04,.07),.08,coat=1),NP@T(*a,0),32); lathe([(r_*.93,.066),(r_*.965,.066),(r_*.965,.082),(r_*.93,.082)],STEEL,NP@T(*a,0),40)
    for t in range(6): put(SCREW,NP,a[0]+r_*1.57*math.cos(t*1.047),a[1]+r_*1.57*math.sin(t*1.047),.0145,0,1.3)
for x in(120,320): a=nx(x,166); bezel(NP,*a,.075,.022,.004,.005,BLACK); quad(NP,a[0]-.036,a[1]-.0095,a[0]+.036,a[1]+.0095,.001,mat('i_cnt',img='cnt.png',rough=.5))
for x in(60,130,200,270): a=nx(x,230); put(bod,NP,*a,.0004); put(TOGU if x!=130 else TOGM,NP,*a,.0008,0,1.25); [tube([NP@V((a[0]+e*.017,a[1]+s_*.018,z_)) for s_,z_ in((-1,0),(-1,.014),(-.7,.021),(.7,.021),(1,.014),(1,0))],.0018,GUARD,2,smooth=False) for e in(-1,1)]
for y in(214,244): a=nx(360,y); box(NP,*a,.006,.034,.024,.012,BLACK,.003)
for x in(16,220,424):
    for y in(14,296): put(SCREW,NP,*nx(x,y),.0004,1,1.6)
for sx in(-.10,.30):   # the two little optics hand grips under the eyepieces
    pass
D2=basis(E(.235,-.655,.075),(1,0,0),(0,-.94,-.34)) if 0 else M(((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)))
KQ=M(((1,0,0,E(.0,-.672,-.115)[0]),(0,1,0,E(.0,-.672,-.115)[1]),(0,0,1,E(.0,-.672,-.115)[2]),(0,0,0,1))); box(KQ,0,0,.010,.215,.235,.05,GRAY,.004); KP=KQ@T(0,0,.0352)
quad(KP,-.092,.0,.0-.006,.104,.0004,mat('i_ann',img='ann.png',rough=.55)); quad(KP,.006,.0,.092,.104,.0004,mat('dskyg2',(.022,.026,.024),.14,coat=1)); bezel(KP,-.049,.052,.086,.104,.004,.004); bezel(KP,.049,.052,.086,.104,.004,.004)
for i,(k,(x,y)) in enumerate(KEYS.items()): a=((x-1030)*U,(712-y)*U-.055); link(cube(.0212,.0212,.0085,.0022),BLACK,KP@T(*a,.0042)); quad(KP,a[0]-.0094,a[1]-.0094,a[0]+.0094,a[1]+.0094,.0086,mat(f'k{i}b',img=f'k{i}.png',rough=.45))
for s in(-1,1): tube([NQ@V((s*.385,-.24,.03)),NQ@V((s*.385,-.24,.085)),NQ@V((s*.385,.24,.085)),NQ@V((s*.385,.24,.03))],.011,STEEL,5)
# tunnel: docking latches, lamps, cables, hatch with its handle and placard
for i in range(12):
    t=(i+.5)*math.tau/12; c_,s_=math.cos(t),math.sin(t); Q=M(((-s_,0,-c_,E(.345*c_,0,0)[0]),(0,1,0,E(0,0,1.10)[1]),(c_,0,-s_,E(0,.345*s_,0)[2]),(0,0,0,1))); box(Q,0,0,.012,.05,.115,.03,DSTEEL,.004); box(Q,0,.03,.032,.022,.05,.016,STEEL,.003); lathe([(0,.0),(.010,0),(.010,.012),(0,.012)],RED if i%3==0 else BLACK,Q@T(0,-.035,.027),16)
for a0 in(35,145,215,325):
    t=dg(a0); tube([E(.365*math.cos(t),.365*math.sin(t),z_) for z_ in(.92,1.0,1.1,1.2,1.28)],.0085,[HOSE,WIRE,KAP,HOSE][int(a0)%4],4)
HQ=M(((-1,0,0,E(0,0,0)[0]),(0,0,-1,E(0,0,1.272)[1]),(0,1,0,0),(0,0,0,1))); HQ=M(((1,0,0,E(0,0,0)[0]),(0,0,-1,E(0,0,1.272)[1]),(0,1,0,E(0,0,0)[2]),(0,0,0,1)))
lathe([(0,.0),(.075,.0),(.085,.006),(.085,.03),(.06,.04),(.03,.044),(0,.044)],GRAY,HQ,40); box(HQ,.0,.0,.058,.30,.030,.018,YEL,.006); 
for s in(-1,1): tube([HQ@V((s*.20,-.09,.01)),HQ@V((s*.20,-.09,.06)),HQ@V((s*.20,.09,.06)),HQ@V((s*.20,.09,.01))],.009,STEEL,5); lathe([(0,0),(.024,0),(.024,.012),(.017,.018),(0,.018)],BLACK,HQ@T(s*.10,-.18,.01),24)
quad(HQ,-.105,.135,.105,.195,.0145,mat('hatp',img='hat.png',rough=.6)); box(HQ,0,.165,.006,.22,.068,.012,GRAY,.002)
for i in range(18): t=i*math.tau/18; put(SCREW,HQ,.315*math.cos(t),.315*math.sin(t),.012,0,1.8)
# close-out panels and cable runs on the back of the main panel
for x0,x1,y0,y1 in((-1.0,-.52,.30,.90),(-.48,-.05,.45,.86),(.0,.44,.45,.86),(.5,.98,.30,.90)):
    a=P@V(((( (x0+x1)/2)+1.0659),-(.9982-(y0+y1)/2)/math.cos(dg(18.4)),-.075)); Q=P.copy(); Q.translation=a; box(Q,0,0,0,x1-x0,(y1-y0)/math.cos(dg(18.4)),.10,LOCK,.006)
    for i in range(6):
        for sy in(-1,1): put(SCREW,Q@M.Rotation(math.pi,4,'X'),-(x1-x0)/2+.02+i*(x1-x0-.04)/5,sy*((y1-y0)/2),.0505,1,1.5)
for k in range(6): tube([P@V((.25+k*.012,-.88+k*.004,-.135)),P@V((.75,-.80+k*.012,-.14)),P@V((1.06,-.66+k*.013,-.145)),P@V((1.4,-.80+k*.012,-.14)),P@V((1.85-k*.01,-.88,-.135))],.0065,[KAP,WIRE,HOSE][k%3],4)
LAMP=mat('lamp2',(.9,.9,.85),.4,emit=(1,.95,.86),es=1.6)
LMP=[(E(-.33,-.30,.60),V((.75,-.1,-.45))),(E(.33,-.30,.60),V((-.75,-.1,-.45))),(E(-.18,.30,.86),V((.35,.45,-.6))),(E(.18,.30,.86),V((-.35,.45,-.6)))]
for p,d in LMP: Q=M.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); box(Q,0,0,-.012,.16,.05,.024,GRAYD,.004); box(Q,0,0,.0015,.14,.034,.003,LAMP,.0008)
# aft side walls: stowage boxes, a net bag and pipes round the cylinder part
def aft(az,z): a=dg(az); t=V((math.cos(a),0,-math.sin(a))); n=V((-math.sin(a),0,-math.cos(a))); g=t.cross(n)*-1; g=V((0,1,0)); p=E(1.485*math.sin(a),1.485*math.cos(a),z); return M(((t.x,g.x,n.x,p.x),(t.y,g.y,n.y,p.y),(t.z,g.z,n.z,p.z),(0,0,0,1)))
for s in(-1,1):
    for az,w_,m in((52,.36,LOCK),(69,.34,GRAY),(86,.36,LOCK),(104,.34,LOCK)):
        for z,h_ in((-.39,.24),(-.67,.26)):
            Q=aft(s*az,z); box(Q,0,0,.045,w_,h_,.10,m,.008); box(Q,0,0,.099,w_-.05,h_-.05,.008,m,.003); box(Q,w_*.32,0,.108,.02,.07,.014,DSTEEL,.003)
            for a in(-1,1):
                for b in(-1,1): put(SCREW,Q,a*(w_/2-.014),b*(h_/2-.014),.0955,1,1.2)
    for k in range(4): tube([aft(s*az,-.225+k*.011)@V((0,0,.028)) for az in range(20,116,5)],.0045,[STEEL,KAP,WIRE,STEEL][k],4)
    Q=aft(s*62,-.30); cushion(Q@V((0,0,.14)),.30,.13,.16,NOMEX,.05,.02,3+s) if 0 else None
# ---------- outer light-tight shell with openings only at the windows is the wall itself; add a dark skin outside it
wall([(rw(z)+.10,z) for z in zs],MATTE); wall([(1.62,-1.14),(1.62,-.84),(1.61,-.24)],MATTE,96,False); wall([(.97,.82),(.60,1.0),(.52,1.40)],MATTE,72,False); link(cube(3.6,.02,3.6,0),MATTE,T(*E(0,0,-1.15))); link(cube(1.4,.02,1.4,0),MATTE,T(*E(0,0,1.40)))
json.dump(live,open(f'{HERE}/live.json','w')); json.dump(ctl,open(f'{HERE}/ctl.json','w')); print('objects',len(bpy.data.objects))
if 'dry' in A: sys.exit()
if LOD:
    import zlib,base64
    dg_=bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update(); V_={}; FC=[[],[]]; P_=[]; stat={}; panes=0
    for o in list(bpy.data.objects):
        if o.type not in('MESH','CURVE'): continue
        mt=(o.data.materials[0].name if o.data.materials else '')
        if mt in('ig','ink','flood','matte') : continue
        g=mt=='glass'
        if g:
            panes+=1
            if panes%2==0: continue
        e=o.evaluated_get(dg_)
        try: me=e.to_mesh()
        except Exception: continue
        if me is None: continue
        me.calc_loop_triangles(); Wm=np.array(o.matrix_world); co_=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co_); co_=co_.reshape(-1,3)@Wm[:3,:3].T+Wm[:3,3]; tr=np.empty(len(me.loop_triangles)*3,dtype=np.int64); me.loop_triangles.foreach_get('vertices',tr)
        if len(co_)==0 or len(tr)==0: e.to_mesh_clear(); continue
        sz=np.sort(co_.max(0)-co_.min(0))
        if sz[2]<.016 or sz[2]<.03 and sz[0]<.003: e.to_mesh_clear(); continue
        q=np.round(co_/.0003).astype(np.int64); ids=[]
        for v in map(tuple,q):
            if v not in V_: V_[v]=len(P_); P_.append(v)
            ids.append(V_[v])
        ids=np.array(ids); t3_=ids[tr].reshape(-1,3); t3_=t3_[(t3_[:,0]!=t3_[:,1])&(t3_[:,1]!=t3_[:,2])&(t3_[:,0]!=t3_[:,2])]; FC[g].append(t3_); k_=o.data.name.split('.')[0]; stat[k_]=stat.get(k_,0)+len(t3_); e.to_mesh_clear()
    P_=np.array(P_); a,b=np.concatenate(FC[0]),np.concatenate(FC[1]); print('verts',len(P_),'tris',len(a),'glass',len(b),sorted(stat.items(),key=lambda x:-x[1])[:14]); lo=P_.min(0); q=P_-lo; print('span',q.max()); assert q.max()<65536
    pos=np.stack([q[:,0],q[:,2],q[:,1].max()-q[:,1]],1).astype(np.int32); off_=[lo[0]*.0003,lo[2]*.0003,-(q[:,1].max()+lo[1])*.0003]   # x right, y up, z back
    d=np.diff(pos,axis=0,prepend=0).astype(np.int16); idx=np.concatenate([a.ravel(),b.ravel()]).astype(np.int32); di=np.diff(idx,prepend=0).astype(np.int32); z_=zlib.compress(d.T.tobytes()+di.tobytes(),9)[2:-4]
    json.dump(dict(n=len(P_),i=len(idx),g=int(a.size),s=.0003,o=[float(v) for v in off_],d=base64.b64encode(z_).decode()),open(f'{HERE}/mesh.json','w')); print('bytes',len(z_)); sys.exit()
# ---------- light: cabin floodlights, or soft daylight through the windows
mode=A.get('light','in'); w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']
def area(m,sx,sy,p,c=(1,.93,.82)):
    ld=bpy.data.lights.new('a','AREA'); ld.shape='RECTANGLE'; ld.size=sx; ld.size_y=sy; ld.energy=p; ld.color=c; o=bpy.data.objects.new('a',ld); o.visible_glossy=False; col.objects.link(o); o.matrix_world=m; return ld
if mode=='day':
    bg.inputs[0].default_value=(1,.98,.95,1); bg.inputs[1].default_value=float(A.get('wd',24))
    for n,a,z in WIN: l=area(frame(a,z,.10)@M.Rotation(math.pi,4,'X'),.36,.38,1); l.cycles.is_portal=True
else:
    bg.inputs[1].default_value=0; KL=float(A.get('kl',1.45))
    for x,y,z,az in FLP: area(frame(az,z if abs(az)<50 else -.16)@T(0,-.03,.075)@M.Rotation(math.pi,4,'X'),.04,.23,(2.6 if abs(az)<50 else 1.6)*KL)
    def aim(p,t,sx,sy,e,c=(1,.95,.88)): d=E(*t)-E(*p); area(M.Translation(E(*p))@d.to_track_quat('-Z','Y').to_matrix().to_4x4(),sx,sy,e,c)
    for p,d in LMP: area(M.Translation(p+d.normalized()*.012)@(-d).to_track_quat('Z','Y').to_matrix().to_4x4(),.14,.034,1.5*KL)
    aim((-.25,1.12,-.42),(-.35,.5,.35),.30,.10,2.6*KL); aim((.75,1.08,-.40),(.6,.5,.3),.30,.10,2.2*KL); aim((0,.35,-.35),(0,-.6,-.2),.2,.2,1.2*KL)
cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); col.objects.link(co); sc.camera=co; co.matrix_world=M.Rotation(math.pi/2,4,'X'); cd.clip_start=.01
r=sc.render; r.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=int(A.get('spp',48)); cy.use_adaptive_sampling=True; cy.adaptive_threshold=.02; cy.use_denoising=True; cy.max_bounces=7; cy.transparent_max_bounces=12; cy.sample_clamp_indirect=4; cy.caustics_reflective=False; cy.caustics_refractive=False
r.film_transparent=True; cy.film_transparent_glass=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; sc.view_settings.view_transform='Standard'
if 'eye' in A: EYE=M.Translation([float(v) for v in A['eye'].split(',')]); co.matrix_world=EYE@co.matrix_world
else: EYE=I
def pano(lo0,lo1,la0,la1,w,h,out):
    cd.type='PANO'; cd.panorama_type='EQUIRECTANGULAR'; cd.longitude_min=dg(lo0); cd.longitude_max=dg(lo1); cd.latitude_min=dg(la0); cd.latitude_max=dg(la1); r.resolution_x=w; r.resolution_y=h; r.filepath=os.path.join(HERE,out); bpy.ops.render.render(write_still=True)
if 'yaw' in A:
    co.matrix_world=EYE@M.Rotation(-dg(float(A['yaw'])),4,'Z')@M.Rotation(dg(90+float(A.get('pitch',0))),4,'X'); cd.sensor_fit='VERTICAL'; cd.angle=dg(float(A.get('fov',75))); r.resolution_x=int(A.get('w',402)); r.resolution_y=int(A.get('h',874)); r.filepath=os.path.join(HERE,A['out']); bpy.ops.render.render(write_still=True)
elif 'probe' in A:
    for k in('aca','ttca'):
        pp={'aca':E(-.30,.31,.02),'ttca':E(-.90,.24,.10)}[k]; co.matrix_world=M.Translation(pp)@M.Rotation(math.pi/2,4,'X'); cy.use_denoising=False; r.image_settings.file_format='OPEN_EXR'; pano(-180,180,-90,90,128,64,f'pb_{k}.exr')
        im=bpy.data.images.load(r.filepath); W_,H_=im.size; px=np.array(im.pixels[:]).reshape(H_,W_,4)[...,:3]; la=(np.arange(H_)+.5)/H_*math.pi-math.pi/2; lo=(np.arange(W_)+.5)/W_*math.tau-math.pi; LO,LA=np.meshgrid(lo,la)
        X,Y,Z=np.cos(LO)*np.cos(LA),np.sin(LA),np.sin(LO)*np.cos(LA); w_=np.cos(LA)*(math.pi/H_)*(math.tau/W_); px=np.minimum(px,30)
        B=[.282095+0*X,.488603*Y,.488603*Z,.488603*X,1.092548*X*Y,1.092548*Y*Z,.315392*(3*Z*Z-1),1.092548*X*Z,.546274*(X*X-Y*Y)]
        json.dump([[round(float((px[...,c]*b*w_).sum()),5) for c in range(3)] for b in B],open(f"{HERE}/sh_{k}_{mode}.json",'w'))
elif 'ctl' in A:   # every movable control, every position, in small aligned tiles
    r.use_persistent_data=True; fx=float(A['fx']); L0,L1=-62,70; reg={}; SZ=lambda n:(1.55,1.9) if MOV[n][0]=='t' else (3.0,3.1) if MOV[n][0]=='r' else (1.5,1.45)
    base={n:m[1].matrix_world.copy() for n,m in MOV.items()}; bq={n:m[2].matrix_world.copy() for n,m in MOV.items() if m[0]=='b'}
    for st in(0,1,2):
        for n,(k,o,x) in MOV.items():
            if k=='t': o.data=TG[st]
            elif k=='r': o.matrix_world=base[n]@M.Rotation(dg(-(x[st]-200)),4,'Z')
            elif st<2: d=T(0,0,-.0032 if st else 0); o.matrix_world=base[n]@d; x.matrix_world=bq[n]@d
        for n,(k,o,x) in MOV.items():
            if k=='b' and st>1: continue
            if 'only' in A and n not in NEW9: continue
            lo,la,_=ctl[n]; hw,hh=SZ(n); s=2 if mode=='day' else 1; x0=round((lo-hw-L0)*fx/4)*4; y0=round((L1-la-hh)*fx/4)*4; w_=round(2*hw*fx/4)*4; h_=round(2*hh*fx/4)*4; reg[n]=[x0,y0,w_,h_]
            pano(L0+x0/fx,L0+(x0+w_)/fx,L1-(y0+h_)/fx,L1-y0/fx,w_//s,h_//s,f'ctl/{n.replace(":","_").replace("+","plus").replace("-","minus").replace(" ","_")}_{st}_{mode}.png')
    if 'only' in A: reg={**json.load(open(f'{HERE}/reg.old.json')),**reg}
    json.dump(reg,open(f'{HERE}/reg.json','w'))
else: pano(float(A['lo0']),float(A['lo1']),float(A['la0']),float(A['la1']),int(A['w']),int(A['h']),A['out'])
