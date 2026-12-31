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
        await g.evaluate("m=moonDebug;m.fyReady&&m.fyReady();1") if False else None
        await g.tap('#up') if False else None
        await g.evaluate("(()=>{moonDebug.goLaunch();to('moon');return 1})()")
        await shot('m',"",want="JT.c.on",tries=6)
        await g.evaluate("(()=>{const m=moonDebug;m.GO.frz=false;return 1})()");await g.tap('#act');await g.wait_for_function('moonDebug.XF.on');await g.tap('#act');await g.wait_for_timeout(500);await g.tap('#mode');await g.wait_for_timeout(300);await g.tap('#act')
        await shot('n',"",want="JT.l&&JT.l.on",tries=30)
        await g.tap('#skip');await g.wait_for_function("moonDebug.FL.ph==='desc'");await g.wait_for_timeout(600);await g.tap('#items') if False else None
        await g.evaluate("(()=>{const m=moonDebug;m.CT.pz=false;m.FL.stop=false;m.FL.view='out';m.S.yaw=-2.2;m.S.pitch=.08;return 1})()")
        await shot('o',"",want="JT.f&&JT.f.on",tries=24)
        await shot('p',"F.man=true;F.vz=-6;m.stick&&0;F.q.multiply(F.q.clone().identity())",want="JT.e&&JT.e.on",tries=4)
        await g.evaluate("moonDebug.FL.man=false")
        await g.tap('#skip');await g.wait_for_function("moonDebug.FL.ph==='landed'");await g.wait_for_timeout(600);await g.screenshot(path='zjq.png');print('landed jets',await g.evaluate("[moonDebug.JT.f.m.visible,moonDebug.JT.e.m.visible]"))
        await g.tap('#act');await g.wait_for_timeout(500);await g.evaluate("(()=>{const m=moonDebug;m.board(m.gear().find(g=>g.k==='own:lm'));return 1})()");await g.wait_for_timeout(600);await g.tap('#act');await g.wait_for_timeout(500);await g.tap('#act');await g.wait_for_timeout(1500);await g.evaluate("(()=>{const m=moonDebug;m.FL.view='out';m.FL.warp=4;m.S.yaw=-2.2;m.S.pitch=.05;return 1})()")
        await shot('r',"",want="JT.e&&JT.e.on",tries=8)
        for _ in range(3):
            await g.wait_for_function("!moonDebug.SK.on&&!document.getElementById('skip').hidden");await g.tap('#skip');await g.wait_for_timeout(500);await g.wait_for_function("!moonDebug.SK.on")
        await g.evaluate("(()=>{const m=moonDebug;m.FL.view='out';m.S.yaw=-1.9;m.S.pitch=.1;return 1})()");print(await g.evaluate("moonDebug.FL.ph"))
        await g.keyboard.down('d');await shot('s',"",want="JT.f&&JT.f.on",tries=5);await g.keyboard.up('d')
        await b.close()
asyncio.run(main())
