import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        await g.click('#chips button:nth-child(3)');await g.click('#inrover');await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=90000);await g.wait_for_timeout(1000);await g.click('#mode');await g.evaluate("moonDebug.stick.y=-1;for(let t=0;t<9;t+=.016)moonDebug.move(.016)");await g.wait_for_timeout(1500);await g.screenshot(path='a1.png');print(await g.inner_text('#wpos'))
        await g.click('#mode');await g.evaluate("for(let t=0;t<9;t+=.016)moonDebug.move(.016)");await g.wait_for_timeout(1500);await g.screenshot(path='a2.png')
        await g.set_viewport_size({'width':874,'height':402});await g.wait_for_timeout(1500);await g.screenshot(path='l1.png');await g.set_viewport_size({'width':402,'height':874})
        await g.evaluate("moonDebug.stick.y=0");await g.click('#act');await g.wait_for_timeout(600);print('hidden on foot',await g.is_hidden('#speed'));await g.click('#back');await g.click('#gov');await g.click('#chips button:nth-child(2)');await g.click('#inrover');await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=90000);await g.evaluate("moonDebug.stick.y=-1;for(let t=0;t<9;t+=.016)moonDebug.move(.016)");await g.wait_for_timeout(1500);await g.screenshot(path='a3.png');await b.close()
asyncio.run(main())
