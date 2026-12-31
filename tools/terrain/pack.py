import sys,json,os
from PIL import Image, ImageFilter
import numpy as np
D='/home/claude/cabin/'; pre=sys.argv[1] if len(sys.argv)>1 else ''
def ld(n): return np.asarray(Image.open(D+n).convert('RGBA')).astype(np.float32)/255
def bx(m,r,ax):
    m=np.moveaxis(m,ax,0).astype(np.float64); c=np.cumsum(np.pad(m,((r+1,r),(0,0)),mode='edge'),0); return np.moveaxis((c[2*r+1:]-c[:-2*r-1])/(2*r+1),0,ax).astype(np.float32)
def pk(c,d,o,qc,qm):
    C=ld(c);Dd=ld(d);h,w=C.shape[:2]
    a=C[...,3]
    lin=lambda x:np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
    pm=lin(C[...,:3])*a[...,None]
    # window glass: keep a faint, smooth reflection of the cabin and drop the render grain
    win=(a<.5).astype(np.float32); r=max(3,w//420); G=lambda m:bx(bx(bx(bx(m,r,0),r,1),r,0),r,1)
    gw=G(win)+1e-4; sm=np.stack([G(pm[...,i]*win)/gw for i in range(3)],-1)*.4; pm=pm*(1-win[...,None])+sm*win[...,None]
    col=np.clip(pm,0,1)**(1/2.2)
    Image.fromarray((col*255+.5).astype('uint8')).save(f'site/data/c_{o}.jpg',quality=qc,subsampling=0 if o=='f' else 2,optimize=True)
    al=np.asarray(Image.fromarray((a*255).astype('uint8')).resize((Dd.shape[1],Dd.shape[0]),Image.LANCZOS))
    dl=(lin(Dd[...,:3])*np.array([.3,.59,.11])).sum(-1)*Dd[...,3]*np.where(al<128,.12,1)
    # daylight pinholes behind the panels: the cabin lights leave those gaps black, so daylight must too
    H,W=dl.shape; li=np.asarray(Image.fromarray((np.clip((pm*np.array([.3,.59,.11])).sum(-1),0,1)**.4545*255).astype('uint8')).resize((W,H),Image.LANCZOS)).astype(np.float32)/255; li=li**2.2
    yy,xx=np.mgrid[0:H,0:W]; xx=xx/W; yy=yy/H
    for x0,x1,y0,y1 in([(.03,.14,.76,.92),(.965,1.01,.55,.80)] if o=='f' else [(.345,.385,.74,.84),(.685,.725,.62,.74)]):
        b=(xx>x0)&(xx<x1)&(yy>y0)&(yy<y1)&(al>128); dl=np.where(b,np.minimum(dl,li*.55),dl)
    im=np.stack([np.clip(dl,0,1)**(1/2.2)*255,al.astype(float),np.zeros_like(dl)],-1)
    Image.fromarray((im+.5).clip(0,255).astype('uint8')).save(f'site/data/m_{o}.jpg',quality=qm,subsampling=0,optimize=True)
    if o=='f': im=Image.fromarray((a*255).astype('uint8')); im.save('site/data/a_f.png',optimize=True)
K=D+'ctl/'; REG=json.load(open(K+'regions.json')); DIR=json.load(open(D+'ctl.json'))
def fea(h,w,k):
    y=np.minimum(np.arange(h)+1,h-np.arange(h))/k; x=np.minimum(np.arange(w)+1,w-np.arange(w))/k; return np.clip(np.minimum.outer(y,x),0,1)[...,None]
def comp(l,d):
    im=ld(f'f_{l}.png').copy()
    for k in 'SAGKC':
        g=REG[k]; s=ld(f'ctl/{k}0_{l}.png'); x,y=g['x']//d,g['y']//d; h,w=s.shape[:2]; f=fea(h,w,10//d); im[y:y+h,x:x+w]=im[y:y+h,x:x+w]*(1-f)+s*f
    Image.fromarray((im*255+.5).astype('uint8')).save(D+f'g_{l}.png')
if not pre:
    comp('in',1); comp('day',2); pk('g_in.png','g_day.png','f',88,88)
    pk('b_in.png','b_day.png','b',84,88)
    LIN=lambda x:np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
    def enc(k,s):
        c=ld(f'ctl/{k}{s}_in.png'); d=ld(f'ctl/{k}{s}_day.png'); ci=np.clip(LIN(c[...,:3])*c[...,3:],0,1)**(1/2.2); dl=(LIN(d[...,:3])*np.array([.3,.59,.11])).sum(-1)
        if k=='L':   # same rule for gaps: black in cabin light means black in daylight
            li=np.asarray(Image.fromarray(((ci**2.2*np.array([.3,.59,.11])).sum(-1)**.4545*255).astype('uint8')).resize((d.shape[1],d.shape[0]))).astype(np.float32)/255; dl=np.minimum(dl,np.maximum(li**2.2*1.2,0)+.004)
        dm=np.stack([np.clip(dl,0,1)**(1/2.2)*255,np.full_like(dl,255),np.zeros_like(dl)],-1)
        return Image.fromarray((ci*255+.5).astype('uint8')),Image.fromarray((dm+.5).clip(0,255).astype('uint8'))
    a,b=enc('L',0); a.save('site/data/c_l.jpg',quality=85,optimize=True); b.save('site/data/m_l.jpg',quality=88,subsampling=0,optimize=True)
    # atlas: every control, every position
    Q=[('engArm','A',1.62,1.9),('thrCont','A',1.28,1.9),('abortStage','A',1.2,1.2),('ovrd','A',1.7,1.7),('mode','A',1.7,1.7),('contact','C',2.9,2.9)]+[(n,'S',2.6,2.5) for n in('start','stop','rate','xtrans')]+[(n,'K',1.02,.98) for n in DIR if n.startswith('k:')]+[('masterArm','M',4.6,4.2)]
    items=[];C={}
    im={}
    for n,k,hw,hh in Q:
        lo,la,_=DIR[n]; left=k=='M'; g=REG[k]; fx,fy=(20,20) if left else (3200/134,3104/130); ox,oy=(-128,-38) if left else (-62,58)
        x0=round(((lo-hw)-ox)*fx/4)*4; y0=round((oy-(la+hh))*fy/4)*4; w=round(2*hw*fx/4)*4; h=round(2*hh*fy/4)*4
        x0=max(x0,g['x']); y0=max(y0,g['y']); w=min(w,g['x']+g['w']-x0); h=min(h,g['y']+g['h']-y0); assert w>8 and h>8,(n,x0,y0,w,h,g)
        C[n]=dict(t='l' if left else 'f',x=x0,y=y0,w=w,h=h,d=DIR[n],a=[None]*3)
        for s in((0,1,2) if k in 'ASM' else (0,1)):
            kk,gg=('L',REG['L']) if left and s==0 else (k,g)
            if (kk,s) not in im: im[kk,s]=enc(kk,s)
            X,Y=x0-gg['x'],y0-gg['y']; items.append((h,w,n,s,im[kk,s][0].crop((X,Y,X+w,Y+h)),im[kk,s][1].crop((X//2,Y//2,X//2+w//2,Y//2+h//2))))
    items.sort(key=lambda q:-q[0]); AW=1024; x=y=rh=0; pos=[]
    for q in items:
        if x+q[1]>AW: x=0;y+=rh;rh=0
        pos.append((x,y)); C[q[2]]['a'][q[3]]=[x,y]; x+=q[1]; rh=max(rh,q[0])
    AH=y+rh; a=Image.new('RGB',(AW,AH)); b=Image.new('RGB',(AW//2,AH//2))
    for q,(x,y) in zip(items,pos): a.paste(q[4],(x,y)); b.paste(q[5],(x//2,y//2))
    a.save('site/data/k_c.jpg',quality=90,subsampling=0,optimize=True); b.save('site/data/k_m.jpg',quality=90,subsampling=0,optimize=True)
    C['aca']=dict(d=DIR['aca'],a=[]); C['ttca']=dict(d=DIR['ttca'],a=[]); C['ttcaQ']=[[round(v,5) for v in r] for r in DIR['ttcaQ']]
    json.dump(C,open('ctl.json','w'),separators=(',',':')); json.dump({p:{l:json.load(open(D+f'sh_{p}_{l}.json')) for l in('in','day')} for p in('aca','ttca')},open('sh.json','w'),separators=(',',':'))
    print('atlas',AW,AH,len(items))
    if os.path.exists(D+'w2_day.png'):
        for w in('w1','w2'):
            pk(f'{w}_in.png',f'{w}_day.png',w,84,87)
            for k in 'cm': os.replace(f'site/data/{k}_{w}.jpg',f'site/data/{w}_{k}.jpg')
        import shutil; shutil.copy(D+'mesh.json','site/data/cabin.json')
import os; print({n:os.path.getsize('site/data/'+n)//1024 for n in os.listdir('site/data') if n[1]=='_' and n[0] in 'cmak'})
