import asyncio,sys,time
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874);g.set_default_timeout(120000);errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:400]))
        await g.wait_for_function('document.getElementById("load").hidden');await g.tap('#helpb');await g.wait_for_timeout(300)
        for i,t in enumerate(['Skipping ahead','Using the telescopes','Coming home from the Moon']):
            await g.evaluate("(t)=>{for(const d of document.querySelectorAll('#help details')){d.open=d.querySelector('summary').textContent===t}document.querySelector('#hbody').scrollTop=0;[...document.querySelectorAll('#help details')].find(d=>d.open).scrollIntoView()}",t);await g.wait_for_timeout(300);await g.screenshot(path=f'zH{i}.png')
        print(await g.evaluate("[...document.querySelectorAll('#help a')].filter(a=>a.href.includes('youtube')).map(a=>a.href+' '+a.target)"));await g.tap('#hclose')
        await g.evaluate("document.querySelectorAll('#chips button')[0].click()");await g.tap('#flyland');await g.wait_for_function("moonDebug.FL.on&&moonDebug.CAB.ok===2");await g.wait_for_timeout(2500);await g.screenshot(path='zH3.png')
        # by hand and tumbling sideways, nearly out of fuel, then skip
        await g.evaluate("(()=>{const m=moonDebug,F=m.FL;m.CT.pz=false;F.man=true;F.o.v[0]=60;F.o.v[1]=25;F.o.m=7400;return 1})()");await g.wait_for_timeout(1500)
        t=time.time();await g.tap('#skip');await g.wait_for_function("!moonDebug.SK.on",timeout=80000);print('hand->',await g.evaluate("moonDebug.FL.ph+' '+JSON.stringify(moonDebug.FL.res)+' '+moonDebug.FL.why"),round(time.time()-t,1),errs,flush=True)
        await g.tap('#back');await g.wait_for_timeout(600);await g.tap('#goback') if False else None
        await g.evaluate("document.querySelectorAll('#chips button')[1].click()");await g.tap('#inrover') if await g.is_visible('#inrover') else print('no rover button')
        await g.wait_for_function('moonDebug.S.drive',timeout=90000);await g.wait_for_timeout(1000);await g.evaluate("moonDebug.homeGo('hou')");await g.wait_for_timeout(600)
        for _ in range(10):
            a=await g.evaluate("moonDebug.HM.ph")
            if a=='earth':break
            await g.wait_for_function("!document.getElementById('skip').hidden&&!document.getElementById('skip').disabled");lab=await g.inner_text('#skip');t=time.time()
            if a in('up','cruise'):await g.screenshot(path='zHr.png')
            await g.tap('#skip');await g.wait_for_function("!moonDebug.SK.on",timeout=90000);print(a,lab,round(time.time()-t,1),'->',await g.evaluate("moonDebug.HM.ph"),errs,flush=True);await g.wait_for_timeout(600)
        await g.wait_for_timeout(800);await g.screenshot(path='zH4.png');print(await g.evaluate("[document.getElementById('skip').hidden,moonDebug.HM.e.gx,moonDebug.HM.e.h]"));await b.close()
asyncio.run(main())
