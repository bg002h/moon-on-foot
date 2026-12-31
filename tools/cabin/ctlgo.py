import subprocess,json,os
# regions in full-resolution pixels of the front view (3200 x 3104 over 134 x 130 degrees), multiples of 4
FX,FY=3200/134,3104/130
def front(lo0,lo1,la0,la1):
    x0=round((lo0+62)*FX/4)*4;x1=round((lo1+62)*FX/4)*4;y0=round((58-la1)*FY/4)*4;y1=round((58-la0)*FY/4)*4
    return dict(x=x0,y=y0,w=x1-x0,h=y1-y0,lo0=x0/FX-62,lo1=x1/FX-62,la1=58-y0/FY,la0=58-y1/FY)
R=dict(A=(front(36,58,-27,-5),(0,1,2)),C=(front(40.5,46.5,7.5,13.5),(0,1)),K=(front(59.5,69.5,-39,-26.5),(0,1)),S=(front(-34,16,-62,-51.5),(0,1,2)),G=(front(53,71.5,-58,-35.5),(0,)),
 L=(dict(x=0,y=0,w=1360,h=760,lo0=-128,lo1=-60,la0=-76,la1=-38),(0,)),M=(dict(x=240,y=160,w=200,h=200,lo0=-116,lo1=-106,la0=-56,la1=-46),(1,2)))
json.dump({k:v[0] for k,v in R.items()},open('ctl/regions.json','w'))
P='v/bin/python'
def run(*a): subprocess.run([P,'cabin.py','--',*map(str,a)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for p in('aca','ttca'):
    for l in('in','day'): run(f'light={l}',f'probe={p}','w=96','h=48','spp=400','exp=0',f'out=ctl/probe_{p}_{l}.exr')
print('probes',flush=True)
for k in 'CKAGSML':
    r,st=R[k]
    for s in st:
        for l,d,sp in(('in',1,44),('day',2,44)):
            run(f'light={l}',f'st={s}',*[f'{n}={r[n]:.6f}' for n in('lo0','lo1','la0','la1')],f"w={r['w']//d}",f"h={r['h']//d}",f'spp={sp}',*(['exp=-.7'] if l=='day' else []),f'out=ctl/{k}{s}_{l}.png')
    print(k,flush=True)
print('ALLDONE')
