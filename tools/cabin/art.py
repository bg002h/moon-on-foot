# panel artwork: drawn at 3 px per reference unit (1 unit = 0.788 mm)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, glob, math, json
random.seed(4)
S=4
F=next(iter(glob.glob('/usr/share/fonts/truetype/google-fonts/ofl/barlowcondensed/*SemiBold.ttf')+glob.glob('/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf')))
def fnt(h): return ImageFont.truetype(F,int(h*S*1.38))
GR=(96,101,104); LT=(116,121,123); W=(240,240,234)
class Pan:
    def __init__(s,w,h,base=GR):
        s.w,s.h=w,h; s.im=Image.new('RGB',(w*S,h*S),base); s.d=ImageDraw.Draw(s.im); s.b=Image.new('L',(w*S,h*S),110); s.bd=ImageDraw.Draw(s.b)
    def plate(s,pts,fill=LT,line=W):
        p=[(x*S,y*S) for x,y in pts]; s.d.polygon(p,fill=fill); s.d.line(p+[p[0],p[1]],fill=line,width=int(1.6*S),joint='curve'); s.bd.polygon(p,fill=200)
    def rect(s,x0,y0,x1,y1,**k): s.plate([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],**k)
    def line(s,pts,w=1.1,c=W): s.d.line([(x*S,y*S) for x,y in pts],fill=c,width=max(1,int(w*S)),joint='curve')
    def text(s,x,y,t,h=6.4,c=W): s.d.text((x*S,y*S),t,font=fnt(h),fill=c,anchor='mm')
    def brk(s,x0,x1,y,t,h=6.4):
        f=fnt(h);w=f.getlength(t)/S/2+3;m=(x0+x1)/2;s.line([(x0,y+7),(x0,y),(m-w,y)]);s.line([(m+w,y),(x1,y),(x1,y+7)]);s.text(m,y,t,h)
    def save(s,n): s.im.save(f'tex/{n}.png'); s.b.filter(ImageFilter.GaussianBlur(S*.5)).save(f'tex/{n}_b.png')
tog=[];knob=[];scr=[];talk=[]
# ---- panels 1 and 2 (one sheet, 1015 x 805)
p=Pan(1015,805)
p.plate([(5,115),(170,115),(170,95),(400,95),(400,262),(285,262),(285,268),(172,268),(172,170),(5,170)])
p.text(88,130,'MISSION TIMER');p.brk(14,60,154,'HOURS',5.2);p.brk(66,112,154,'MIN',5.2);p.brk(118,164,154,'SEC',5.2);p.text(234,146,'EVENT TIMER');p.brk(192,230,164,'MIN',5.2);p.brk(236,276,164,'SEC',5.2)
p.text(234,232,'START',5.4);p.text(234,262,'STOP',5.4);p.text(340,120,'SLEW CONTROL',5.4)
p.plate([(207,320),(290,320),(290,405),(500,405),(500,575),(455,575),(455,424),(207,424)]);p.text(237,328,'ALT',5.4);p.text(237,337,'XMTR',5.4);p.text(237,298+26,'',5);p.text(237,384,'OFF',5.4)
p.text(470,418,'X-POINTER',5.2);p.text(470,455,'HI MULT',5);p.text(470,482,'RATE ERR',5);p.text(470,520,'LDG RADAR',5);p.text(470,545,'SHFT',5)
p.plate([(10,478),(78,478),(78,565),(62,580),(62,636),(10,636)]);p.text(43,486,'RATE/ERR',5.2);p.text(43,495,'MON',5.2);p.text(43,529,'RNDZ RADAR',5);p.text(43,541,'ATTITUDE',5.2);p.text(43,550,'MON',5.2);p.text(43,587,'AGS',5)
tog+= [(43,512),(43,569),(237,360),(470,437),(470,500),(470,562)]
p.plate([(78,632),(345,632),(345,688),(500,688),(500,744),(408,744),(408,800),(88,800),(88,735),(78,735)])
for x,t in((105,'ENG GMBL'),(157,'DES ENG'),(211,'ASC HE')): p.text(x,640,t,5.4); tog.append((x,667)); p.text(x,692,'OFF',5)
p.brk(240,345,640,'DESCENT He',5.6);p.text(266,703,'REG 1',5.2);p.text(318,703,'REG 2',5.2)
for x,t in((157,'ENG ARM'),(211,'THR CONT')): p.text(x,706,t,5.2); tog.append((x,725))
p.text(179,718,'ASC',4.8);p.text(179,734,'DES',4.8);p.text(236,718,'AUTO',4.8);p.text(236,734,'MAN',4.8);tog+=[(266,690),(318,690),(359,708)];p.text(359,686,'He PRESS',5.2)
for x,t in((122,'BAL CPL'),(170,'PROPUL'),(218,'MASTER')): p.text(x,757,t,5.2); tog.append((x,782))
p.brk(240,345,752,'ASCENT He',5.6);tog+=[(266,784),(318,784),(370,774)];p.text(266,768,'REG 1',5.2);p.text(318,768,'REG 2',5.2);p.text(370,752,'TEMP/PRESS',5)
knob+=[(442,713,28)];p.text(442,682,'PRPLNT TEMP/PRESS MON',5.2);p.text(486,713,'DES 1',5);p.text(400,722,'ASC',5)
talk+=[(266,662),(318,662),(266,760-2),(318,760-2)]
# hazard box for the abort buttons
im=Image.new('RGB',(138*S,78*S))
hz=Image.new('RGB',im.size,(30,27,22));hd=ImageDraw.Draw(hz)
for i in range(-80,200,12): hd.polygon([(i*S,0),((i+6)*S,0),((i+6-46)*S,78*S),((i-46)*S,78*S)],fill=(226,146,22))
hd.rounded_rectangle((8*S,8*S,130*S,70*S),6*S,fill=LT); 
p.rect(355,595,503,683,fill=GR,line=GR); p.im.paste(hz,(360*S,600*S)); p.d=ImageDraw.Draw(p.im); p.text(397,616,'ABORT',6);p.text(453,616,'ABORT STAGE',6)
# panel 2
p.line([(507,5),(507,800)],1.4,(48,49,50))
p.plate([(520,255),(628,255),(728,255),(728,572),(520,572)])
p.brk(528,622,266,'ASCENT FEED 1',5.6);p.brk(632,722,266,'ASCENT FEED 2',5.6);p.brk(528,722,384,'THRUSTER PAIR',5.8);p.line([(628,262),(628,572)]);p.line([(520,378),(728,378)]);p.line([(520,487),(728,487)])
for r,(ty,ky,l) in enumerate([(355,313,['OPEN','OPEN','CRFD','MAIN']),(457,405,['QUAD 1','QUAD 4','QUAD 1','QUAD 4']),(540,506,['QUAD 3','QUAD 2','QUAD 3','QUAD 2'])]):
    for x,t in zip((553,605,655,705),l): tog.append((x,ty)); talk.append((x,ky)); p.text(x,ty-24,t,5.2); p.text(x,ty+22,'CLOSE',5)
p.plate([(520,582),(728,582),(728,798),(612,798),(612,755),(520,755)]);p.brk(530,580,592,'CRSFD',5.6);p.brk(630,722,592,'MAIN SOV',5.8);p.text(653,602,'SYS A',5);p.text(705,602,'SYS B',5)
tog+=[(553,657),(650,657),(702,657),(702,712)];talk+=[(553,612),(653,612),(705,612)];knob+=[(553,712,29)];p.text(553,674,'',5);p.text(590,690,'TEMP/PRESS MON',5.2);p.text(702,690,'RCS PRPLNT',5);p.text(592,712,'He',5);p.text(516+40,747,'FUEL MANF',5)
p.plate([(738,630),(925,630),(955,745),(905,805),(738,805)]);knob+=[(767,680,29),(767,762,29),(895,710,29)]
p.text(767,642,'O2/H2O QTY MON',5.4);p.text(767,724,'SUIT/FAN',5.4);p.text(895,670,'QTY MON',5.4);p.text(828,660,'GLYCOL',5);p.text(828,742,'SUIT FAN',5);tog+=[(830,682),(830,762),(878,780),(910,780)];p.text(810,700,'PUMP 1',5);p.text(894,757,'SELECT',5)
p.plate([(940,472),(1000,472),(1000,636),(955,636),(935,560)]);p.text(970,482,'RATE/ERR',5.2);p.text(970,491,'MON',5.2);p.text(970,536,'ATTITUDE',5.2);p.text(970,545,'MON',5.2);tog+=[(970,508),(968,570)]
p.brk(730,985,120,'QUANTITY',6);p.brk(560,725,122,'HELIUM   TEMP   PRESS',5.6);p.text(782,266,'FUEL   OXID',5.4);p.text(805,282,'RCS PROPELLANT',5.6)
for x in range(12,1010,62): scr+=[(x,8)]
for y in range(60,800,64): scr+=[(6,y),(1009,y),(501,y),(513,y)]
scr+=[(172,108),(172,262),(400,262),(290,322),(207,420),(82,640),(82,728),(92,796),(404,796),(496,690),(524,560),(724,560),(740,800),(950,745),(996,476),(996,632),(14,632),(14,482),(350,640),(606,640),(724,586)]
p.save('p12')
# ---- panel 3 (1085 x 190)
p=Pan(1085,190,(92,97,100))
p.plate([(8,8),(355,8),(355,182),(8,182)],fill=(108,113,116));p.plate([(358,8),(555,8),(555,182),(358,182)],fill=(108,113,116));p.plate([(558,8),(800,8),(800,182),(558,182)],fill=(108,113,116));p.plate([(803,8),(1077,8),(1077,182),(803,182)],fill=(108,113,116))
T3=[];K3=[]
def t3(x,y,t,b='OFF'): y=y*.93+9;T3.append((x,y));p.text(x,y-20,t,5.4);p.text(x,y+18,b,4.8)
for a in[(88,34,'STAB/CONT','DEAD BAND'),(150,34,'GYRO TEST','POS RT'),(85,86,'ATT CONT','PULSE'),(145,86,'ROLL','MODE'),(200,120,'PITCH','DIR'),(290,82,'ENG CMD OVRD','OFF'),(212,160,'YAW','PULSE'),(388,34,'RNDZ RADAR','STBY'),(455,34,'LDG ANT','DES'),(520,34,'HOVER','AUTO'),(385,88,'SLEW RATE','LO'),(455,88,'PGNS MODE','OFF'),(520,88,'AGS MODE','OFF'),(655,34,'RCS SYS A','QUAD'),(698,34,'RCS','HTR'),(742,34,'QUAD 1','AUTO'),(778,34,'QUAD 2','AUTO'),(700,88,'QUAD 3','OFF'),(745,88,'QUAD 4','OFF'),(710,150,'LTG','DIM'),(750,150,'ANUN','DIM'),(830,34,'EXT LTG','TRACK'),(880,34,'X-PTR','OFF'),(850,95,'TIMER','STOP'),(905,95,'FLOOD','ALL')]: t3(*a)
K3=[(125,150,30),(300,140,30),(460,148,31),(612,146,30),(985,130,30)]
p.text(478,82,'AUTO',4.6);p.text(478,92,'HOLD',4.6);p.text(543,82,'AUTO',4.6);p.text(311,78,'ON',4.6)
for x,t in((125,'TEMP MONITOR'),(300,'LAMP/TONE TEST'),(460,'RADAR TEST'),(612,'RCS TEMP MON'),(985,'INTEGRAL')): p.text(x,108 if x!=300 else 103,t,5.6)
p.save('p3')
json.dump(dict(tog=tog,knob=knob,scr=scr,talk=talk,t3=T3,k3=K3),open('tex/lay.json','w'))
# ---- circuit breaker strips (5 tiers): 900 x 74 each
names='AC BUS A|AC BUS B|PROPUL|DES He|ENG CONT|ENG ARM|ABORT STAGE|RCS SYS A|ISOL VLV|QUAD 1 TCA|QUAD 2 TCA|QUAD 3 TCA|QUAD 4 TCA|HTR DISP|FDAI|GASTA|COAS|ORDEAL|SE AUDIO|VHF B|COMM|CDR AUDIO|ATCA|AELD|DECA PWR|ATT DIR|ENG STRT|LGC/DSKY|IMU OPR|IMU STBY|SBD ANT|LDG RDR|RNDZ RDR|ALTM|MISSION TMR|TAPE RCDR|SUIT FAN 1|GLYCOL 1|CABIN FAN|LCG PUMP|DIV VLV|CO2 SENSOR|FLOOD|ANUN|INTGL|UTIL|BAT FEED|X-LUNAR'.split('|')
for r in range(5):
    p=Pan(900,74,(104,109,112)); random.shuffle(names); p.line([(6,8),(894,8)]); 
    for g in range(4): p.text(115+g*225,8,random.choice(['STAB/CONT','ED','HTR','PGNS','EPS','LTG','INST','COMM','RCS','ECS']),6.6)
    for i in range(18):
        x=26+i*50; t=names[i].split(' ');p.text(x,22,' '.join(t[:-1]) or t[0],5.6)
        if len(t)>1:p.text(x,31,t[-1],5.6)
        p.text(x,70,random.choice(['5','2','10','7½','3','15']),5.6)
    p.save(f'cb{r}')
# ---- generic side panels
def side(n,w,h,rows,title):
    p=Pan(w,h);p.rect(8,8,w-8,h-8);p.brk(24,w-24,22,title,7);o=[]
    for y,l in rows:
        for i,t in enumerate(l):
            x=(i+.5)*w/len(l);p.text(x,y-24,t,6);p.text(x,y+21,random.choice(['OFF','AUTO','RESET','TB','MAX']),5.2);o.append((x,y))
    p.save(n);return o
lay=json.load(open('tex/lay.json'))
lay['p5']=side('p5',560,190,[(70,['TMR CONT','SLEW','ORDEAL','TRACK','SIDE PNL','X-PTR']),(140,['ENG START','ENG STOP','DES RATE','+X TRANSL','INTEGRAL','FLOOD'])],'ENGINE / LIGHTING')
lay['p8']=side('p8',760,300,[(80,['DES VENT','ASC He SEL','LDG GEAR','MASTER ARM','He PRESS','STAGE']),(160,['S BAND','ICS','RELAY','VHF A','VHF B','VOX SENS']),(245,['VOLUME','VOLUME','VOLUME','VOLUME','MASTER','MODE'])],'EXPLOSIVE DEVICES / AUDIO')
json.dump(lay,open('tex/lay.json','w'))
# ---- instrument faces
def face(n,w,h,f):
    im=Image.new('RGB',(w*S*2,h*S*2),(9,10,11));d=ImageDraw.Draw(im);f(d,S*2,im);im.save(f'tex/{n}.png')
def ft(h,k): return ImageFont.truetype(F,int(h*k*1.38))
def meter(d,k,im):
    for c,(x0,l) in enumerate(((3,1),(33,0))):
        d.rectangle(((x0+6)*k,8*k,(x0+15)*k,102*k),fill=(228,228,220))
        for i in range(11):
            y=(12+i*8.6)*k;d.line(((x0+6)*k,y,(x0+(12 if i%2 else 15))*k,y),fill=(12,12,12),width=k)
            if i%2==0:d.text(((x0+21)*k,y),str(100-i*10),font=ft(6,k),fill=(235,235,230),anchor='mm')
        y=(30+c*13)*k;d.polygon([((x0+1)*k,y-4*k),((x0+8)*k,y),((x0+1)*k,y+4*k)],fill=(60,205,190))
face('meter',62,110,meter)
def xp(d,k,im):
    d.rectangle((14*k,12*k,96*k,92*k),fill=(214,208,178))
    for i in range(11):
        for a,b in(((14+i*8.2)*k,93*k),((14+i*8.2)*k,6*k)): d.line((a,b,a,b+(6 if i%5 else 9)*k),fill=(236,236,230),width=k)
        y=(12+i*8)*k;d.line((97*k,y,103*k,y),fill=(236,236,230),width=k);d.line((7*k,y,13*k,y),fill=(236,236,230),width=k)
    d.line((55*k,12*k,55*k,92*k),fill=(20,20,20),width=int(1.6*k));d.line((14*k,53*k,96*k,53*k),fill=(20,20,20),width=int(1.6*k))
face('xp',110,108,xp)
def cw(d,k,im):
    L=['ASC HI','DES REG','CES DC','ASC QTY','CONT','HTR','GLYCOL','OXYGEN','RNDZ RDR','ENG GMBL','PRE AMPS','SUIT/FAN','DES QTY','ASC PRESS','RCS TCA','LDG RDR','AGS','LGC','ISS','WATER']
    for i in range(4):
        for j in range(5):
            x=(4+i*51)*k;y=(3+j*17)*k;t=L[i*5+j];c=(74,20,18) if i<2 and j<3 else(78,60,18);
            if i==3 and j>2:c=(20,60,42)
            d.rectangle((x,y,x+48*k,y+15*k),fill=c);d.text((x+24*k,y+7.5*k),t,font=ft(6.2,k),fill=(20,16,14),anchor='mm')
face('cw',210,90,cw)
def annun(d,k,im):
    L=['UPLINK ACTY','TEMP','NO ATT','GIMBAL LOCK','STBY','PROG','KEY REL','RESTART','OPR ERR','TRACKER','','ALT','','VEL']
    for i,t in enumerate(L):
        x=(3+(i%2)*45)*k;y=(3+(i//2)*17)*k;d.rounded_rectangle((x,y,x+42*k,y+14.5*k),1.5*k,fill=(168,166,150) if t else (120,119,110));d.text((x+21*k,y+7.2*k),t,font=ft(5.6,k),fill=(30,28,24),anchor='mm')
face('annun',93,122,annun)
K=['VERB','NOUN','+','-','0','7','4','1','8','5','2','9','6','3','CLR','PRO','KEY REL','ENTR','RSET']
for i,t in enumerate(K):
    im=Image.new('RGB',(128,128),(20,21,22));d=ImageDraw.Draw(im);d.text((64,64),t.replace(' ','\n'),font=ImageFont.truetype(F,70 if len(t)<2 else 40),fill=(236,234,224),anchor='mm',align='center');im.save(f'tex/k{i}.png')
# cream ceiling: perforations and slots, tileable
im=Image.new('RGB',(1024,1024),(214,200,158));d=ImageDraw.Draw(im);b=Image.new('L',(1024,1024),160);bd=ImageDraw.Draw(b)
for i in range(16):
    for j in range(16):
        x,y=16+i*32,16+j*32
        for q,c in((d,(38,33,24)),(bd,0)): q.ellipse((x-6,y-6,x+6,y+6),fill=c)
for j in range(20):
    for i in range(7):
        x,y=530+i*70,16+j*25
        for q,c in((d,(38,33,24)),(bd,0)): q.rounded_rectangle((x,y,x+52,y+7),3,fill=c)
for j in range(20):
    for i in range(14):
        x,y=16+i*72,540+j*24
        if (j//5)%2==0:
            for q,c in((d,(38,33,24)),(bd,0)): q.rounded_rectangle((x,y,x+54,y+7),3,fill=c)
im.save('tex/cream.png');b.filter(ImageFilter.GaussianBlur(1.2)).save('tex/cream_b.png')
def lab(n,t,w):
    im=Image.new('RGB',(w*8,14*8),(222,204,150));d=ImageDraw.Draw(im);d.text((w*4,56),t,font=ImageFont.truetype(F,66),fill=(24,22,18),anchor='mm');im.save(f'tex/{n}.png')
print('ok',F,len(tog))
