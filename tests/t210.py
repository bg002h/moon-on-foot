import asyncio,sys
from t6 import *
SET=open('t190.py').read()
import re
from t190 import SET
async def main():
    async with async_playwright() as p:
        w,h=(874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(120000);errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:400]));g.on('console',lambda c:errs.append(c.text[:700]) if 'ERROR' in c.text or 'Error' in c.text and 'Failed to load' not in c.text else None)
        await g.wait_for_function('document.getElementById("load").hidden');await g.evaluate("document.querySelectorAll('#chips button')[2].click()")
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2&&moonDebug.CB.ok===2');await g.evaluate(SET)
        async def shot(n,js,pre=0,every=1,tries=14,want="JT.c.on"):
            await g.evaluate("(()=>{const m=moonDebug,G=m.GO,S=m.S,F=m.FL,JT=m.JT;"+js+";G.frz=false;return 1})()")
            best=0
            for i in range(tries):
                await g.wait_for_timeout(250);v=await g.evaluate("(()=>{const JT=moonDebug.JT;const a="+want+";return a?[...a].filter(x=>x>.3).length:0})()")
                if v>best: best=v;await g.screenshot(path=f'zj{n}.png')
            if not best: await g.screenshot(path=f'zj{n}.png')
            print(n,best,await g.evaluate("[moonDebug.GO.ph,moonDebug.GO.d,moonDebug.FL.ph].join()"),errs,flush=True)
        only=sys.argv[1] if len(sys.argv)>1 else ''
        J={'a':("m.goLaunch();to('sic',G=>G.T>160);",'JT.s[0][0].on'),'b':("to('sii',G=>G.T>196.4);",'JT.s[4][0].on'),'c':("to('sivb');",'JT.s[2][0].on'),
           'd':("to('tde',G=>G.d>.4);",'JT.c.on'),'e':("to('tde',G=>G.d>9.3);",'JT.c.on'),'f':("to('moon');m.fyReady&&0;G.ph='moon';",'JT.c.on')}
        for k,(js,wn) in J.items():
            if not only or k in only: await shot(k,js,want=wn)
        await b.close()
asyncio.run(main())
