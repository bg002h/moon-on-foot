import asyncio,sys,time
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874);g.set_default_timeout(120000);errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:400]))
        await g.wait_for_function('document.getElementById("load").hidden');await g.tap('#helpb');await g.wait_for_timeout(300)
        await g.tap('#hclose')
        await g.evaluate("document.querySelectorAll('#chips button')[1].click()");await g.tap('#inrover')
        await g.wait_for_function('moonDebug.S.drive',timeout=90000);await g.wait_for_timeout(1000);await g.evaluate("moonDebug.homeGo('hou')");await g.wait_for_timeout(600)
        for _ in range(10):
            a=await g.evaluate("moonDebug.HM.ph")
            if a=='earth':break
            await g.wait_for_function("!document.getElementById('skip').hidden&&!document.getElementById('skip').disabled");lab=await g.inner_text('#skip');t=time.time()
            if a in('up','cruise'):await g.screenshot(path='zHr.png')
            await g.tap('#skip');await g.wait_for_function("!moonDebug.SK.on",timeout=90000);print(a,lab,round(time.time()-t,1),'->',await g.evaluate("moonDebug.HM.ph"),errs,flush=True);await g.wait_for_timeout(600)
        await g.wait_for_timeout(800);await g.screenshot(path='zH4.png');print(await g.evaluate("[document.getElementById('skip').hidden,moonDebug.HM.e.gx,moonDebug.HM.e.h]"));await b.close()
asyncio.run(main())
