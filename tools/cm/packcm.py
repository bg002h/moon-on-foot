import json,numpy as np,os,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None;D='/home/claude/cm/';O='/home/claude/moon/site/data/';H='/home/claude/home/'
ld=lambda n:np.asarray(Image.open(D+n).convert('RGBA')).astype(np.float32)/255
lin=lambda x:np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4);LUM=np.array([.3,.59,.11],np.float32)
def box(m,r):
    for ax in(0,1,0,1):
        m=np.moveaxis(m,ax,0).astype(np.float64);c=np.cumsum(np.pad(m,((r+1,r),(0,0)),mode='edge'),0);m=np.moveaxis((c[2*r+1:]-c[:-2*r-1])/(2*r+1),0,ax).astype(np.float32)
    return m
def layer(C,Dd):
    h,w=C.shape[:2];a=C[...,3];pm=lin(C[...,:3])*a[...,None];win=(a<.5).astype(np.float32);r=max(3,w//420);gw=box(win,r)+1e-4
    sm=np.stack([box(pm[...,i]*win,r)/gw for i in range(3)],-1)*.35;pm=pm*(1-win[...,None])+sm*win[...,None]
    al=np.asarray(Image.fromarray((a*255).astype('uint8')).resize((Dd.shape[1],Dd.shape[0]),Image.LANCZOS));dl=(lin(Dd[...,:3])*LUM).sum(-1)*Dd[...,3]*np.where(al<128,.10,1)
    return np.clip(pm,0,1)**(1/2.2),np.clip(dl,0,1)**(1/2.2),al,a
def out(p,c,d,qc):
    col,dl,al,a=layer(c,d);Image.fromarray((col*255+.5).astype('uint8')).save(O+f'cm_{p}.jpg',quality=qc,subsampling=0 if p=='f' else 2,optimize=True)
    Image.fromarray(np.stack([dl*255,al.astype(float),0*dl],-1).clip(0,255).astype('uint8')).save(O+f'cm_m{p}.jpg',quality=88,subsampling=0,optimize=True)
    if p=='f':
        A=Image.fromarray((a*255).astype('uint8'));A=A.resize((A.size[0]//2,A.size[1]//2),Image.LANCZOS);A.save(O+'cm_af.png',optimize=True)
    return col,dl
F,FD=ld('f_in.png').copy(),ld('f_day.png').copy()
def patch(a,b,x,y,k,L=1,R=1):   # newer piece of the front picture, faded in on the sides that touch the old one
    h,w=b.shape[:2];Y,X=np.mgrid[0:h,0:w];f=np.clip(np.minimum(np.minimum(X+1 if L else 1e6,w-X if R else 1e6),Y+1)/k,0,1)[...,None];a[y:y+h,x:x+w]=a[y:y+h,x:x+w]*(1-f)+b*f
patch(F,ld('n2_in.png'),0,2332,80,0,1);patch(FD,ld('n2_day.png'),0,1166,40,0,1);patch(F,ld('n3_in.png'),2640,2068,80,1,0);patch(FD,ld('n3_day.png'),1320,1034,40,1,0)
patch(F,ld('n_in.png'),1848,2068,90);patch(FD,ld('n_day.png'),924,1034,45)
for w in('w1','w2'): out(w,ld(w+'_in.png'),ld(w+'_day.png'),85)
import shutil;shutil.copy(D+'mesh.json',O+'cm_mesh.json')
if '-q' in sys.argv: out('b',ld('b2_in.png'),ld('b2_day.png'),84)
# switches that were given random positions in the big picture: start them all in the up position
R=json.load(open(D+'reg.json'))
for n in 'finSep1 finSep2 cmsm1 cmsm2 mainRel elsLogic elsAuto rcsLogic cmDump'.split():
    x,y,w,h=R[n];y+=44
    for b_,m,q in((F,'in',1),(FD,'day',2)):
        c=ld(f'ctl/{n}_0_{m}.png');H_,W_=c.shape[:2];f=np.clip(np.minimum.outer(np.minimum(np.arange(H_)+1,H_-np.arange(H_)),np.minimum(np.arange(W_)+1,W_-np.arange(W_)))/(8/q),0,1)[...,None];s_=np.s_[y//q:y//q+H_,x//q:x//q+W_];b_[s_]=b_[s_]*(1-f)+c*f
col,dl=out('f',F,FD,87);out('b',ld('b2_in.png'),ld('b2_day.png'),84)
XC,XL=out('x',ld('x_in.png'),ld('x_day.png'),88)
# tiles: every control in every position, faded into the base picture at their edges
R=json.load(open(D+'reg.json'));ctl=json.load(open(D+'ctl.json'));fn=lambda n:n.replace(":","_").replace("+","plus").replace("-","minus").replace(" ","_");C={};it=[]
def fea(h,w,k): y=np.minimum(np.arange(h)+1,h-np.arange(h))/k;x=np.minimum(np.arange(w)+1,w-np.arange(w))/k;return np.clip(np.minimum.outer(y,x),0,1)
for n,(x,y,w,h) in R.items():
    y+=44   # tiles were laid out from 70 degrees up, the picture starts at 72
    col_,dl_=(XC,XL) if n=='sce' else (col,dl)
    if n=='sce': x-=2640;y-=1738
    C[n]=dict(t='x' if n=='sce' else 'f',x=x,y=y,w=w,h=h,d=ctl[n],a=[None]*3)
    for s in(0,1,2):
        f=D+f'ctl/{fn(n)}_{s}_in.png'
        if not os.path.exists(f): continue
        c=ld(f'ctl/{fn(n)}_{s}_in.png');d=ld(f'ctl/{fn(n)}_{s}_day.png');c=np.clip(lin(c[...,:3])*c[...,3:],0,1)**(1/2.2);d=np.clip((lin(d[...,:3])*LUM).sum(-1)*d[...,3],0,1)**(1/2.2);k=fea(h,w,8)[...,None];c=col_[y:y+h,x:x+w]*(1-k)+c*k;k=fea(h//2,w//2,4);d=dl_[y//2:y//2+h//2,x//2:x//2+w//2]*(1-k)+d*k
        it.append((h,w,n,s,Image.fromarray((c*255+.5).astype('uint8')),Image.fromarray(np.stack([d*255,0*d+255,0*d],-1).astype('uint8'))))
it.sort(key=lambda q:-q[0]);W=1024;x=y=rh=0;P=[]
for q in it:
    if x+q[1]>W:x=0;y+=rh;rh=0
    P.append((x,y));C[q[2]]['a'][q[3]]=[x,y];x+=q[1];rh=max(rh,q[0])
A=Image.new('RGB',(W,y+rh));B=Image.new('RGB',(W//2,(y+rh)//2))
for q,(x,y) in zip(it,P):A.paste(q[4],(x,y));B.paste(q[5],(x//2,y//2))
A.save(O+'cm_k.jpg',quality=90,subsampling=0,optimize=True);B.save(O+'cm_km.jpg',quality=90,subsampling=0,optimize=True)
C['acaQ']=[[round(v,5) for v in r] for r in ctl['acaQ']];C['ttcaQ']=[[round(v,5) for v in r] for r in ctl['ttcaQ']];C['aca']=dict(d=ctl['aca'],a=[]);C['ttca']=dict(d=ctl['ttca'],a=[])
json.dump(C,open(H+'cmd.json','w'),separators=(',',':'));L=json.load(open(D+'live.json'));json.dump({k:[[round(a,5) for a in v] for v in L[k]] for k in L},open(H+'cml.json','w'),separators=(',',':'))
json.dump({p:{l:json.load(open(D+f'sh_{p}_{l}.json')) for l in('in','day')} for p in('aca','ttca')},open(H+'cms.json','w'),separators=(',',':'))
print('atlas',A.size,len(it),{n:os.path.getsize(O+n)//1024 for n in sorted(os.listdir(O)) if n.startswith('cm_')})
