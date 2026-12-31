import numpy as np, zlib, base64, json
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
from scipy.ndimage import map_coordinates
R=1737.4; a=np.memmap('ldem64.img','<i2',shape=(11520,23040))
def enc(t):
    t=t.astype(np.int32);p=np.zeros_like(t);p[1:,1:]=t[:-1,1:]+t[1:,:-1]-t[:-1,:-1];p[0,1:]=t[0,:-1];p[1:,0]=t[:-1,0]
    r=t-p;z=np.where(r>=0,2*r,-2*r-1).astype(np.uint16)
    return base64.b64encode(zlib.compress((z&255).astype(np.uint8).tobytes()+(z>>8).astype(np.uint8).tobytes(),9)).decode()
def save(f,q,t): json.dump({'w':t.shape[1],'h':t.shape[0],'q':q,'d':enc(t)},open('site/data/'+f,'w'))
# global 16 ppd, 30 degree tiles, lon 0..360 E
g=np.zeros((2880,5760),np.float32)
for r in range(0,11520,1920): g[r//4:r//4+480]=np.asarray(a[r:r+1920],np.float32).reshape(480,4,5760,4).mean((1,3))*.5
np.save('g16.npy',g)
for i in range(6):
    for j in range(12): save(f't{i}_{j}.json',2,np.round(g[i*480:i*480+480,j*480:j*480+480]/2))
S=json.load(open('sites.json')); N=512; sp=0.474
def inv(lat0,lon0,x,y): # azimuthal equidistant km -> lat lon
    la,lo=np.radians(lat0),np.radians(lon0);rho=np.hypot(x,y)+1e-9;c=rho/R
    lat=np.arcsin(np.cos(c)*np.sin(la)+y*np.sin(c)*np.cos(la)/rho)
    lon=lo+np.arctan2(x*np.sin(c),rho*np.cos(la)*np.cos(c)-y*np.sin(la)*np.sin(c));return np.degrees(lat),np.degrees(lon)%360
ax=(np.arange(N)-N/2)*sp; X,Y=np.meshgrid(ax,-ax)
for s in S:
    la,lo=inv(s['lat'],s['lon'],X,Y); row=(90-la)*64-.5
    c0=(s['lon']%360); d=(lo-c0+180)%360-180; lo2=c0+d; col=lo2*64-.5
    r0,r1=int(max(row.min()-4,0)),int(row.max()+5); k0,k1=int(np.floor(col.min()))-4,int(col.max())+5
    sub=np.asarray(a[r0:r1],np.float32)[:,np.arange(k0,k1)%23040]*.5
    h=map_coordinates(sub,[row-r0,col-k0],order=3,mode='nearest'); save('s_'+s['id']+'.json',1,np.round(h))
    # horizon: best view azimuth
    best=[]
    for az in range(0,360,3):
        t=np.arange(1.0,90,.4);xx=t*np.sin(np.radians(az));yy=t*np.cos(np.radians(az))
        hh=map_coordinates(h,[N/2-yy/sp,N/2+xx/sp],order=1);best.append((np.degrees(np.arctan(((hh-h[N//2,N//2])/1000-t*t/2/R)/t)).max(),az))
    ang=np.array([b[0] for b in best]);sm=np.convolve(np.r_[ang[-7:],ang,ang[:7]],np.ones(15)/15,'valid');az=int(np.argmax(sm)*3)
    print(s['name'],'elev',h[256,256].round(),'relief',h.min().round(),h.max().round(),'max horizon %.1f at'%max(best)[0],max(best)[1],'smooth az',az); s['az']=az
json.dump(S,open('sites_out.json','w'))
# data/moon.jpg is now built from NASA's LROC mosaic by tools/terrain/moon.py.
G=np.roll(g,2880,1); G=np.asarray(Image.fromarray(G).resize((2048,1024),Image.BOX))
lat=np.radians(90-(np.arange(1024)+.5)*180/1024);px=np.pi*R*1000/1024
dx=(np.roll(G,-1,1)-np.roll(G,1,1))/(2*px*np.maximum(np.cos(lat),.08))[:,None];dy=-np.gradient(G,axis=0)/px
k=4.0;n=np.dstack([-dx*k,-dy*k,np.ones_like(dx)]);n/=np.linalg.norm(n,axis=2,keepdims=True)
Image.fromarray(np.uint8(np.clip(n*127.5+127.5,0,255))).save('site/data/normal.jpg',quality=86,subsampling=0)
e=np.asarray(Image.open('e1.jpg').convert('RGB').resize((512,256)),np.float32);c=np.asarray(Image.open('e2.png').convert('RGBA').resize((512,256)),np.float32);m=(c[...,3:]/255)*(c[...,:1]/255)
Image.fromarray(np.uint8(np.clip(e*(1-m)+245*m,0,255))).save('site/data/earth.jpg',quality=85)
Image.fromarray(w[::4,::4]).save('wprev.png')
