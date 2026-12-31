import asyncio
from t6 import *
# real frames, real taps: the button must finish a step quickly and then switch itself off
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,740);g.on('pageerror',lambda e:print('PAGEERR',str(e)[:300]))
        await g.evaluate("moonDebug.S.gov=false;go(1,{rover:true}).then(()=>0)");await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=60000);await g.click('#homeb');await g.click('#hcap');import time
        for i in range(9):
            await g.wait_for_timeout(700);ph=await g.evaluate('moonDebug.HM.ph')
            if ph=='earth': break
            if ph=='stop': continue
            lab=await g.inner_text('#act');t=time.time();await g.click('#act',force=True);
            if i==2: await g.wait_for_timeout(400);await g.screenshot(path='v0.png')
            await g.wait_for_function('p=>moonDebug.HM.ph!==p',arg=ph,timeout=200000);await g.wait_for_timeout(300);print(ph,lab,f'{time.time()-t:.0f} s here','then',await g.evaluate("[moonDebug.HM.ph,document.querySelector('#act').textContent,!!moonDebug.HM.fast].join()"),flush=True)
        await b.close()
asyncio.run(main())
