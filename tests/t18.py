import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        for i,k in ((3,'a'),(2,'c')):
            await g.click(f'#chips button:nth-child({i})');await g.click('#inrover');await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=90000);await g.wait_for_timeout(1500)
            if k=='a': await g.screenshot(path='a1.png')
            await g.click('#mode');await g.wait_for_timeout(1500);await g.screenshot(path='a2.png' if k=='a' else 'a4.png')
            if k=='a':
                await g.evaluate('moonDebug.stick.y=-1');await g.wait_for_timeout(2500);await g.evaluate('moonDebug.stick.y=0');await g.click('#act');await g.wait_for_timeout(1000);await g.evaluate("(()=>{const m=moonDebug,r=m.rov();m.S.x=r.x-1.5*Math.cos(r.h)-3.6*Math.sin(r.h);m.S.z=r.z-1.5*Math.sin(r.h)+3.6*Math.cos(r.h);m.S.yaw=r.h+.35;m.S.pitch=-.2})()");await g.wait_for_timeout(2500);await g.screenshot(path='a3.png');print(await g.inner_text('#cap'))
            await g.click('#back');await g.wait_for_timeout(500)
        await b.close()
asyncio.run(main())
