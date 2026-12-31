import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,560,700)
        await g.evaluate("moonDebug.CT.face=false;moonDebug.CT.on=false;go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);await g.evaluate("sim(200,m=>m.FL.agl>1200?undefined:false);moonDebug.walkLoad();1");await g.wait_for_function('moonDebug.CW.ok===2||moonDebug.CW.ok===-1',timeout=60000);print('walk',await g.evaluate('moonDebug.CW.ok'))
        async def v(n,x,y,z,yaw,pit): await g.evaluate(f"moonDebug.CW.e.set({x},{y},{z});moonDebug.S.yaw={yaw};moonDebug.S.pitch={pit}");await g.wait_for_timeout(900);await g.screenshot(path=n)
        await v('a1.png',0,0,0,.35,-.1);await v('a2.png',.005,0,0,.35,-.1);await v('a3.png',-.1,.02,.35,.25,-.1);await v('a4.png',-.55,.05,.72,0,-.12);await v('a5.png',-.3,.04,1.1,-.35,-.1);await v('a6.png',0,0,1.44,-.3,-.1);await b.close()
asyncio.run(main())
