import subprocess,sys
from PIL import Image
import numpy as np
def ren(l,y,p,fov,w,h,spp,o): 
    q=subprocess.run(['v/bin/python','cabin.py','--',f'light={l}',*([] if PANO else [f'yaw={y}',f'pitch={p}',f'fov={fov}']),f'w={w}',f'h={h}',f'spp={spp}',f'out={o}'],capture_output=True,text=True)
    if 'Saved' not in q.stdout: print(q.stdout[-1500:],q.stderr[-1500:])
PANO=sys.argv[1]=='pano'
V=[(0,0,0,1600,800)] if PANO else eval(sys.argv[1]); spp=sys.argv[2]; out=[]
for i,(y,p,f,w,h) in enumerate(V):
    A=[]
    for l in('in','day'):
        ren(l,y,p,f,w,h,spp,f'v_{l}{i}.png'); a=np.asarray(Image.open(f'v_{l}{i}.png').convert('RGBA')).astype(float)/255; A.append((np.where(a[...,:3]<.04045,a[...,:3]/12.92,((a[...,:3]+.055)/1.055)**2.4),a[...,3:]))
    c=A[0][0]*A[0][1]*.75+A[1][0]*A[1][1]*.9; c=(1-np.exp(-c*1.5))**(1/2.1); al=A[0][1]; c=c+(1-al)*np.array([.08,.1,.16]); out.append(Image.fromarray((np.clip(c,0,1)*255).astype('uint8')))
W=sum(o.width for o in out);o=Image.new('RGB',(W,max(o.height for o in out)));x=0
for i in out:o.paste(i,(x,0));x+=i.width
o.save('views.png')
