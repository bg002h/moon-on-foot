import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        await g.evaluate("go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000)
        async def s(n,w): await g.wait_for_timeout(w);await g.screenshot(path=n);print(n,(await g.inner_text('#ctl')).replace('\n',' | ') if await g.is_visible('#ctl') else '(hidden)')
        await s('a1.png',1800);await s('a2.png',4500)
        await g.click('#act');await s('a3.png',700);await g.evaluate("moonDebug.stick.x=.8;moonDebug.stick.y=-.7");await s('a4.png',2500)
        await g.evaluate("moonDebug.stick.x=moonDebug.stick.y=0;moonDebug.setVert(1)");await s('a5.png',1500);await g.evaluate("moonDebug.setVert(0)")
        await g.click('#ctl');await s('a6.png',900);await b.close()
asyncio.run(main())
