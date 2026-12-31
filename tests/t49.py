import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,560,700);await g.evaluate("moonDebug.CT.on=false;moonDebug.CT.face=false;go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000)
        await g.evaluate("sim(300,m=>m.FL.ph==='desc'?undefined:false);moonDebug.S.yaw=.72;moonDebug.S.pitch=-.3;moonDebug.setZoom(2);1");await g.wait_for_timeout(300)
        n=0
        for t in (1200,900,1500,900,1200,900): await g.wait_for_timeout(t);n+=1;await g.screenshot(path=f'b{n}.png')
        await b.close()
asyncio.run(main())
