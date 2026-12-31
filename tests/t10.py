import asyncio
from t6 import *
from t9 import PILOT
async def main():
    async with async_playwright() as p:
        b,g=await boot(p);await g.evaluate(PILOT)
        async def s(n,w=1800): await g.wait_for_timeout(w);await g.screenshot(path=n)
        await g.evaluate("go(2,{descend:true})");await g.evaluate("sim(60);1");await s('a1.png');await g.evaluate("sim(200,m=>m.FL.agl>70?undefined:false);1");await s('a2.png')
        await g.evaluate("moonDebug.setView('out');moonDebug.mode2();sim(200,m=>m.FL.agl>13?undefined:false);1");await s('a3.png',2500);await g.evaluate("sim(60);1");await s('a4.png')
        await g.evaluate("go(1).then(()=>{const m=moonDebug;m.board(m.gear().find(g=>g.t==='lm'))})");await s('b1.png',2500);await g.evaluate("moonDebug.doAct();moonDebug.setView('out')");await s('b2.png',3500)
        await g.evaluate("moonDebug.setView('in');sim(38);1");await s('b3.png');await g.evaluate("moonDebug.setView('out');sim(200);1");await s('b4.png')
        await g.evaluate("moonDebug.FL.warp=10;sim(60,m=>m.FL.ph==='ascent'?undefined:false);1");await s('c1.png');await g.evaluate("moonDebug.doAct();sim(120,m=>m.FL.ph==='coast'?undefined:false);moonDebug.doAct();sim(90,m=>m.FL.ph==='burn'?undefined:false);moonDebug.doAct();sim(27);1");await s('c2.png')
        await g.evaluate("sim(200,m=>m.FL.ph==='chase'?undefined:false);moonDebug.doAct();sim(400,m=>m.FL.ph==='brake'?undefined:false);sim(20,dockPilot);1");await s('c3.png');await g.evaluate("sim(400,m=>m.dockGeo(m.csmNow()).rng>5?dockPilot(m):false);moonDebug.setVert(0);moonDebug.stick.x=moonDebug.stick.y=0;1");await s('c4.png')
        await b.close()
if __name__=='__main__': asyncio.run(main())
