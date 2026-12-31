import asyncio,sys
from t6 import *
async def main():
    async with async_playwright() as p:
        w,h=(402,874) if 'v' in sys.argv[2:] else (874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(150000);await g.wait_for_function('document.getElementById("load").hidden')
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2&&moonDebug.CB.ok===2');await g.evaluate("moonDebug.CT.pz=false;moonDebug.goView();1");await g.wait_for_function('moonDebug.CB.wk!==1&&moonDebug.CB.wk!==0');print('float',await g.evaluate("moonDebug.CB.wk"));await g.wait_for_timeout(800)
        await g.evaluate("window.look=(y,p,e,z=1)=>{const m=moonDebug;m.S.yaw=y/57.3;m.S.pitch=p/57.3;m.CB.e.set(...(e||[0,0,0]));m.setZoom(z)};1")
        for q in sys.argv[1].split('|'):
            n,js=q.split('=',1);await g.evaluate("(()=>{const m=moonDebug,G=m.GO,C=m.CB;"+js+"})()");await g.wait_for_timeout(2600);await g.screenshot(path=f'z{n}.png')
        await b.close()
asyncio.run(main())
