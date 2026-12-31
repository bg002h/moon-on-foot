import asyncio,sys
from t6 import *
SHOT={'pad':"GO_.ph='pad'",}
async def main():
    async with async_playwright() as p:
        w,h=(402,874) if 'v' in sys.argv[2:] else (874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(120000);await g.wait_for_function('document.getElementById("load").hidden')
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready');await g.wait_for_timeout(2500)
        for q in sys.argv[1].split(','):
            n,js=q.split('=',1);await g.evaluate("(()=>{const m=moonDebug,G=m.GO,S=m.S,h=m.HM;"+js.replace(';;',',')+";m.HM.say=null;return 1})()");await g.wait_for_timeout(1500);await g.screenshot(path=f'z{n}.png')
        print(await g.evaluate("moonDebug.ren.info.render.triangles+' '+moonDebug.GO.ph"));await b.close()
asyncio.run(main())
