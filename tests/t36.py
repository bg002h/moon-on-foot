import asyncio
from t6 import *
from t9 import PILOT
async def main():
    async with async_playwright() as p:
        b,g=await boot(p);await g.evaluate(PILOT)
        async def v(n,y,pt,w=1500): await g.evaluate(f"moonDebug.S.yaw={y};moonDebug.S.pitch={pt}");await g.wait_for_timeout(w);await g.screenshot(path=n)
        await g.evaluate("go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000)
        await g.evaluate("sim(200,m=>m.FL.agl>300?undefined:false);1");await v('a1.png',1.0,-.62)
        await g.evaluate("sim(200,m=>m.FL.ph==='desc'?undefined:false);1");await v('a2.png',0,-.05);print(await g.evaluate('[moonDebug.FL.ph,moonDebug.CAB.g.visible]'))
        await g.evaluate("moonDebug.doAct();1");await g.wait_for_timeout(700);print('outside, cabin hidden:',await g.evaluate('!moonDebug.CAB.g.visible&&!moonDebug.CAB.m.visible'))
        await g.evaluate("(()=>{const m=moonDebug;m.board(m.gear().find(g=>g.k==='own:lm'));m.doAct();m.FL.warp=10})()");await g.evaluate("sim(60,m=>m.FL.ph==='ascent'?undefined:false);1");await v('a3.png',.45,-.1)
        await g.evaluate("(()=>{const m=moonDebug;sim(120,m=>m.FL.ph==='ascent'?undefined:false);m.setView('in');m.mode2()})()");await v('a4.png',.3,-.2);print(await g.evaluate('moonDebug.FL.ph'))
        # night side of the orbit
        await g.evaluate("(()=>{const m=moonDebug;m.S.sunF.negate();m.setView('in');m.mode2()})()");await v('a5.png',.5,-.15,6000);print('light',await g.evaluate('moonDebug.CAB.lt.value.toArray()'))
        await g.click('#items');await g.wait_for_timeout(700);await g.screenshot(path='a6.png');print('mission',await g.evaluate('mission(0)'));await b.close()
asyncio.run(main())
