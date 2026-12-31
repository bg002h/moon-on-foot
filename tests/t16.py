import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p);await g.screenshot(path='a1.png')
        for i,f in ((1,None),(3,'a2.png'),(7,'a3.png'),(10,None)):
            await g.click(f'#chips button:nth-child({i})');await g.click('#inrover');await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=90000);await g.wait_for_timeout(1500)
            print(await g.inner_text('#wname'),await g.inner_text('#act'),await g.inner_text('#mode'),await g.evaluate('moonDebug.gear().filter(q=>q.t==="lrv").map(q=>q.n)'))
            if f: await g.click('#mode');await g.wait_for_timeout(1500);await g.screenshot(path=f);await g.click('#mode')
            if i==3: await g.click('#act');await g.wait_for_timeout(1500);print('cap',await g.inner_text('#cap'),'|',await g.inner_text('#act'),await g.inner_text('#items'))
            await g.click('#back');await g.wait_for_timeout(600)
        await g.touchscreen.tap(150,470);await g.wait_for_timeout(500);print(await g.inner_text('#pname'));await g.click('#inrover');await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=90000);await g.evaluate('moonDebug.stick.y=-1');await g.wait_for_timeout(4000);print('free spot',await g.inner_text('#wpos'));await g.evaluate('moonDebug.stick.y=0');await g.click('#back')
        await g.set_viewport_size({'width':874,'height':402});await g.wait_for_timeout(1500);await g.screenshot(path='l1.png');await b.close()
asyncio.run(main())
