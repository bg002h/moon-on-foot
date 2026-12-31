import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        async def v(n,y,pt,w=1500): await g.evaluate(f"moonDebug.S.yaw={y};moonDebug.S.pitch={pt}");await g.wait_for_timeout(w);await g.screenshot(path=n)
        await g.evaluate("go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000)
        await v('a1.png',1.15,-.5);await v('a2.png',-.8,-.65);await v('a3.png',1.5,-.1)
        # back at the pad on foot: get out, board, time warp and get out again still work with the new cabin
        await g.evaluate("sim(200,m=>m.FL.ph==='desc'?undefined:false);moonDebug.doAct();moonDebug.board(moonDebug.gear().find(g=>g.k==='own:lm'));1");await v('a4.png',.5,-.15)
        await g.click('#up');await g.wait_for_timeout(700);print('out',await g.evaluate('!moonDebug.FL.on&&!moonDebug.CAB.g.visible'))
        # night: Sun under the horizon, high on the far side of the Moon
        await g.evaluate("(()=>{const m=moonDebug;m.board(m.gear().find(g=>g.k==='own:lm'));m.doAct();m.FL.warp=10;sim(120,m=>m.FL.ph==='ascent'?undefined:false);const u=m.FL.o.r,l=Math.hypot(...u);m.S.sunF.set(-u[0]/l,-u[1]/l,-u[2]/l);m.setView('in');m.mode2()})()")
        await v('a5.png',.5,-.15,9000);print('night light',await g.evaluate('moonDebug.CAB.lt.value.toArray()'));await b.close()
asyncio.run(main())
