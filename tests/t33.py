import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p);await g.wait_for_timeout(1500);await g.evaluate("document.documentElement.style.setProperty('--b','34px');document.documentElement.style.setProperty('--t','59px');dispatchEvent(new Event('resize'))");await g.wait_for_timeout(1200);await g.screenshot(path='a1.png')
        await g.click('#chips button:nth-child(8)');await g.wait_for_timeout(2500);await g.screenshot(path='a2.png')
        await g.click('#pins button:nth-child(6)');await g.wait_for_timeout(2500);await g.screenshot(path='a3.png');print(await g.inner_text('#pname'),'|',await g.inner_text('#psub'))
        await g.evaluate("go(2).then(()=>0)");await g.click('#back');await g.wait_for_timeout(1500);await g.screenshot(path='a4.png')
        await g.set_viewport_size({'width':874,'height':402});await g.wait_for_timeout(1500);await g.screenshot(path='l1.png');await b.close()
asyncio.run(main())
