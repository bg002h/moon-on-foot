import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,500);await g.evaluate("moonDebug.CT.on=false;moonDebug.CT.face=false;go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);await g.evaluate("moonDebug.walkLoad();1");await g.wait_for_function('moonDebug.CW.ok===2',timeout=60000)
        async def v(n,e): await g.evaluate(f"moonDebug.CW.e.set({e});moonDebug.S.yaw=.72;moonDebug.S.pitch=-.62;document.getElementById('hud').style.opacity=0");await g.wait_for_timeout(900);await g.screenshot(path=n)
        await v('b1.png','.0,0,0');await v('b2.png','-.01,0,.01');await g.evaluate("sim(300,m=>m.FL.ph==='desc'?undefined:false);1");await g.wait_for_timeout(500);await v('b3.png','-.01,0,.01');await v('b4.png','-.2,0,.2');print(await g.evaluate("[moonDebug.CW.m[0].visible,moonDebug.CW.m[0].renderOrder]"));await b.close()
asyncio.run(main())
