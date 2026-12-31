import asyncio,sys
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        await g.evaluate("go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);await g.wait_for_timeout(1500)
        async def v(n,y,pt,w=1500): await g.evaluate(f"moonDebug.S.yaw={y};moonDebug.S.pitch={pt}");await g.wait_for_timeout(w);await g.screenshot(path=n)
        await v('a1.png',0,0);await v('a2.png',.62,-.12);await v('a3.png',.72,-.62);await v('a4.png',-1.35,-.1);await v('a5.png',2.4,-.15);await v('a6.png',.3,.75)
        await g.set_viewport_size({'width':874,'height':402});await v('l1.png',.35,-.1);await b.close()
asyncio.run(main())
