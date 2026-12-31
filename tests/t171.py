import asyncio,sys
from t6 import *
from t170 import SET
async def main():
    async with async_playwright() as p:
        v='v' in sys.argv;w,h=(402,874) if v else (874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(250000);errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await g.wait_for_function('document.getElementById("load").hidden');await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2&&moonDebug.CB.ok===2');await g.evaluate(SET)
        await g.evaluate("moonDebug.goLaunch();to('moon');window.__w=setInterval(()=>moonDebug.xtWant(),200);1");await g.wait_for_function('moonDebug.XT.ok===2')
        await g.evaluate("(()=>{const m=moonDebug,G=m.GO;m.CT.pz=true;m.RD.cur=null;m.xGo(1);m.xSkip();m.ldStart();G.ld.co=8;G.lt2=24;G.frz=false})()")
        for i in range(int(sys.argv[1])):
            await g.wait_for_timeout(1200)
            print(await g.evaluate("(()=>{const m=moonDebug,G=m.GO,C=m.CT;return [G.ph,G.lt2.toFixed(1),G.tau.toFixed(0),'f='+C.f,'act',C.act,'hold',C.hold,'latch',C.latch,'fac',C.facing,m.S.yaw.toFixed(2),m.S.pitch.toFixed(2),'q',C.q.length,m.held(),document.getElementById('hold').textContent,document.getElementById('ctl').textContent.slice(0,60)]})()"),flush=True)
            if await g.evaluate('moonDebug.CT.latch'):
                await g.screenshot(path=f'zL{i}.png');c=await g.evaluate('moonDebug.ctlAt()');print('tap',c);await g.touchscreen.tap(c[0],c[1])
        await g.screenshot(path='zLz.png');print(errs);await b.close()
asyncio.run(main())
