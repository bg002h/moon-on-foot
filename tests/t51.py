import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,700);await g.evaluate("go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);await g.evaluate("sim(300,m=>m.FL.ph==='desc'?undefined:false);moonDebug.walkLoad();1");await g.wait_for_function('moonDebug.CW.ok===2',timeout=60000)
        # freeze single moments of the engine-arm switch
        await g.evaluate("(()=>{const m=moonDebug,C=m.CT;C.q=[];C.face=false;C.on=false;document.getElementById('hud').style.opacity=0;m.setZoom(3.2);m.S.yaw=.69;m.S.pitch=-.28})()");await g.wait_for_timeout(4000)
        for i,(k,s) in enumerate(((0,0),(.5,0),(1,2))): await g.evaluate(f"(()=>{{const m=moonDebug,C=m.CT;C.hi.n='engArm';C.hi.t0=C.t-.25;C.hi.t=C.t+2;m.ctlPaint('engArm',{[1,1,2][i]},{[1,2,2][i]},{[0,.5,0][i]})}})()");await g.wait_for_timeout(450);await g.screenshot(path=f'a{i+1}.png')
        # walk views from the back, after landing
        await g.evaluate("moonDebug.setZoom(1);moonDebug.CW.e.set(-.55,.05,.72);moonDebug.S.yaw=0;moonDebug.S.pitch=-.15;1");await g.wait_for_timeout(1500);await g.screenshot(path='a4.png');await g.evaluate("moonDebug.CW.e.set(-.5,.05,.9);moonDebug.S.yaw=2.6;moonDebug.S.pitch=-.3;1");await g.wait_for_timeout(1500);await g.screenshot(path='a5.png');await b.close()
asyncio.run(main())
