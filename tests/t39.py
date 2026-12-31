import asyncio
from t6 import *
from t9 import PILOT
async def main():
    async with async_playwright() as p:
        b,g=await boot(p);await g.evaluate(PILOT)
        async def s(n,w): await g.wait_for_timeout(w);await g.screenshot(path=n);print(n,(await g.inner_text('#ctl')).replace('\n',' | ') if await g.is_visible('#ctl') else '(hidden)',await g.evaluate('JSON.stringify(moonDebug.CT.s)'))
        await g.evaluate("go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);await g.click('#act');await g.wait_for_timeout(2500)
        await g.evaluate("moonDebug.stick.x=.9;moonDebug.stick.y=-.8;moonDebug.S.yaw=1.02;moonDebug.S.pitch=-.65");await s('a1.png',2500);await g.evaluate("moonDebug.stick.x=-.9;moonDebug.stick.y=.8");await s('a2.png',1500);await g.evaluate("moonDebug.stick.x=moonDebug.stick.y=0;moonDebug.S.yaw=0;moonDebug.S.pitch=0")
        await g.click('#act');await g.evaluate("sim(300,m=>m.FL.agl>2.2?undefined:false);1");
        for i in range(12):
            await g.wait_for_timeout(1500);print(' ',await g.evaluate('moonDebug.FL.ph'),(await g.inner_text('#ctl')).replace('\n',' | ')[:90] if await g.is_visible('#ctl') else '-',await g.evaluate('moonDebug.CT.pg'))
        await g.click('#act');await g.wait_for_timeout(600);await g.click('#act');await g.wait_for_timeout(5500);await g.click('#act');await s('a3.png',900)
        for i in range(9):
            await g.wait_for_timeout(1200);print(' ',await g.evaluate('moonDebug.FL.ph+" "+moonDebug.CT.cd.toFixed(1)'),(await g.inner_text('#ctl')).replace('\n',' | ')[:90] if await g.is_visible('#ctl') else '-');
            if i==1: await g.screenshot(path='a4.png')
        await g.evaluate("sim(520,m=>m.FL.ph==='ascent'?undefined:false);1");await s('a5.png',1500);await g.wait_for_timeout(9000)
        await g.evaluate("moonDebug.doAct();sim(200,m=>m.FL.ph==='coast'?undefined:false);1");await g.wait_for_timeout(6000);await g.evaluate("moonDebug.doAct()");await s('b1.png',1500)
        await g.evaluate("sim(200,m=>m.FL.ph==='burn'?undefined:false);moonDebug.doAct();sim(200,m=>m.FL.ph==='chase'?undefined:false);1");await g.wait_for_timeout(3000);await g.evaluate("moonDebug.doAct();1");await s('b2.png',1500);await g.evaluate("sim(400,m=>m.FL.ph==='brake'?undefined:false);moonDebug.stick.x=.8;moonDebug.stick.y=.5;1");await s('a6.png',2500);print(await g.evaluate('moonDebug.FL.ph'));await b.close()
asyncio.run(main())
