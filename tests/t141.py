import asyncio,sys
from t6 import *
async def main():
    async with async_playwright() as p:
        w,h=(402,874) if 'v' in sys.argv[2:] else (874,402);s=next((a[1:] for a in sys.argv[2:] if a[0]=='s'),None)
        b,g=await boot(p,w,h);g.set_default_timeout(150000);await g.wait_for_function('document.getElementById("load").hidden')
        if s:await g.evaluate(f"document.querySelectorAll('#chips button')[{s}].click()");await g.wait_for_timeout(300)
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2&&moonDebug.CB.ok===2');await g.wait_for_timeout(1000)
        await g.evaluate("""(()=>{const m=moonDebug,G=m.GO,C=m.CB;m.CT.pz=false;m.goView();window.adv=(sec,st=1/20)=>{G.frz=false;for(let i=0;i<sec/st&&G.on;i++){G.nodraw=i<sec/st-1;m.RD.cur=null;m.goTick(st)}G.nodraw=false;C.q=[];C.back=null;C.until=-1;C.f=null;C.hi.n=null;C.day=NaN;C.day=1;for(let i=0;i<60;i++){G.vz=G.vt=null}m.goDraw(.001);for(let i=0;i<90;i++)C.day+=0;G.frz=true};window.look=(y,p,z=1)=>{m.S.yaw=y/57.3;m.S.pitch=p/57.3;m.setZoom(z)};return 1})()""")
        for q in sys.argv[1].split('|'):
            n,js=q.split('=',1);r=await g.evaluate("(()=>{const m=moonDebug,G=m.GO,S=m.S,h=m.HM,C=m.CB;"+js+";return G.ph+' T'+G.T.toFixed(0)+' '+(G.ct||0).toFixed(0)})()");await g.wait_for_timeout(2500);await g.screenshot(path=f'z{n}.png');print(n,r)
        await b.close()
asyncio.run(main())
