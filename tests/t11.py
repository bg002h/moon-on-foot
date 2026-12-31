import asyncio
from t6 import *
from t9 import PILOT
async def main():
    async with async_playwright() as p:
        b,g=await boot(p);await g.evaluate(PILOT)
        async def s(n,w=1800): await g.wait_for_timeout(w);await g.screenshot(path=n)
        # real button flow
        await g.click('#chips button:nth-child(3)');await g.click('#flyland');await g.wait_for_function('moonDebug.FL.on',timeout=90000);print(await g.inner_text('#cap'))
        await g.evaluate("sim(200,m=>m.FL.agl>45?undefined:false);1");await g.click('#act');await s('a1.png');print('btn',await g.inner_text('#act'),await g.inner_text('#up'),await g.inner_text('#down'),await g.evaluate("getComputedStyle(document.getElementById('stick')).visibility"))
        await g.evaluate("moonDebug.setView('out');moonDebug.mode2();sim(200,m=>{if(m.FL.agl<7)return false;m.setVert(m.FL.vz>-2?-1:0)});moonDebug.setVert(0);moonDebug.FL.vz=-.3;1");await s('a2.png',9000)
        await g.evaluate("sim(200,m=>{if(m.FL.ph!=='desc')return false;m.setVert(m.FL.vz>-1?-1:0)});moonDebug.setVert(0);1");print(await g.evaluate('[moonDebug.FL.ph,moonDebug.FL.why]'));await g.wait_for_timeout(1000);await g.click('#act');await s('a3.png',2500);print('out',await g.inner_text('#cap'),'|',await g.inner_text('#act'))
        await g.click('#act');await g.wait_for_timeout(800);await g.click('#act');await g.evaluate("moonDebug.FL.warp=10;sim(80,m=>m.FL.ph==='ascent'?undefined:false);moonDebug.doAct();sim(20);1");await s('a4.png');print('night',await g.inner_text('#cap'))
        await g.evaluate("sim(120,m=>m.FL.ph==='coast'?undefined:false);moonDebug.doAct();sim(200,m=>m.FL.ph==='burn'?undefined:false);moonDebug.doAct();sim(200,m=>m.FL.ph==='chase'?undefined:false);moonDebug.doAct();sim(400,m=>m.FL.ph==='brake'?undefined:false);1")
        await g.set_viewport_size({'width':874,'height':402});await s('l1.png');await g.evaluate("sim(600,dockPilot);moonDebug.setVert(0);moonDebug.stick.x=moonDebug.stick.y=0;moonDebug.setView('out');moonDebug.mode2();1");await s('l2.png');print('done',await g.inner_text('#cap'),'|',await g.inner_text('#act'),await g.inner_text('#up'))
        await g.click('#up');await g.wait_for_timeout(1500);print('surface',await g.evaluate('[moonDebug.FL.on,moonDebug.S.y-moonDebug.S.g]'));await g.click('#back');await g.wait_for_timeout(800);print(await g.inner_text('#plist'),await g.evaluate('document.documentElement.scrollWidth-innerWidth'))
        await b.close()
asyncio.run(main())
