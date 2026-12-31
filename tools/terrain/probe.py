import numpy as np, zlib
a=np.memmap('ldem64.img','<i2',shape=(11520,23040))
def h(lat,lon): return a[int((90-lat)*64),int((lon%360)*64)]*0.5
print('range m',a[::4,::4].min()*.5,a[::4,::4].max()*.5)
for n,la,lo in [('Tycho floor',-43.3,-11.4),('Copernicus floor',9.6,-20.1),('Apollo11',.674,23.473),('Apollo15',26.13,3.63),('Apollo17',20.19,30.77),('South Massif',20.0,30.35),('Tsiolkovskiy',-20.4,129.1)]: print(n,h(la,lo))
def enc(t):
    t=t.astype(np.int32);p=np.zeros_like(t);p[1:,1:]=t[:-1,1:]+t[1:,:-1]-t[:-1,:-1];p[0,1:]=t[0,:-1];p[1:,0]=t[:-1,0]
    r=t-p;z=np.where(r>=0,2*r,-2*r-1).astype(np.uint16);return zlib.compress((z&255).astype(np.uint8).tobytes()+(z>>8).astype(np.uint8).tobytes(),9)
for ppd in(16,32):
    f=64//ppd
    for q in(1,2,4):
        tot=0;n=0
        for r in range(0,11520,1920*2):
            for c in range(0,23040,1920*3):
                t=np.asarray(a[r:r+1920,c:c+1920],np.float32).reshape(1920//f,f,1920//f,f).mean((1,3))*.5/q
                tot+=len(enc(np.round(t)));n+=1
        print(ppd,'ppd quant',q,'m: est total MB',tot/n*72/1e6,'per 30deg tile KB',tot/n/1e3)
