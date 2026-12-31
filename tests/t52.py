import asyncio
from t6 import *
from t9 import PILOT
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);await g.evaluate(PILOT);print(await g.evaluate('i=>mission(i)',0))
        await g.evaluate("go(0,{descend:true}).then(()=>0)");await g.wait_for_timeout(2500);await g.click('#optb')
        for k in('ofac','ohld'): await g.click('#'+k)
        await g.wait_for_timeout(300);print(await g.evaluate("[localStorage['moon-face'],localStorage['moon-hold']].join()"));await g.screenshot(path='l1.png');await g.click('#ofac');await g.click('#ohld');await g.click('#optb')
        # leave the lander while standing at the back: outside must be normal
        await g.evaluate("sim(300,m=>m.FL.ph==='desc'?undefined:false);moonDebug.walkLoad();1");await g.wait_for_function('moonDebug.CW.ok===2',timeout=60000);await g.evaluate("moonDebug.CW.e.set(-.5,.05,.7);1");await g.wait_for_timeout(600);await g.click('#act');await g.wait_for_timeout(1200);print('outside',await g.evaluate("[moonDebug.FL.on,moonDebug.CW.m[0].visible,moonDebug.CAB.m.visible,moonDebug.CW.e.length(),moonDebug.PZ.f,(moonDebug.S.y-moonDebug.S.g).toFixed(1)].join()"));await g.screenshot(path='l2.png');await b.close()
asyncio.run(main())
