import asyncio
from t6 import *
from t9 import PILOT
async def main():
    async with async_playwright() as p:
        b,g=await boot(p);await g.evaluate(PILOT);await g.evaluate("moonDebug.radioWake()")
        await g.evaluate("go(0,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);await g.evaluate("sim(300,m=>m.FL.ph==='desc'?undefined:false);1");await g.wait_for_timeout(1500)
        await g.evaluate("""()=>{window.L=[];const R=moonDebug.RD,C=moonDebug.CT;let l1='',l2='';setInterval(()=>{const s=document.getElementById('sub'),x=s.hidden?'':s.innerText.replace(/\\n/g,' | '),y=C.txt[0];if(x!==l1||y!==l2){l1=x;l2=y;L.push(['T-'+C.cd.toFixed(1),moonDebug.FL.ph,'['+y+']',x].join('  '))}},60)}""")
        await g.click('#act');await g.wait_for_timeout(1500);print('outside',await g.evaluate('moonDebug.FL.on'),await g.is_visible('#sub'));await g.wait_for_timeout(6500)
        # keep the clocks honest on this slow machine: run the control tick in real time as well
        await g.evaluate("()=>{const m=moonDebug;let t=performance.now(),a=m.CT.t;setInterval(()=>{const n=performance.now(),want=(n-t)/1000,lag=want-(m.CT.t-a);if(lag>.06&&m.S.on)m.ctlTick(lag);m.radioTick()},40)}")
        await g.click('#act');await g.wait_for_timeout(3500);await g.screenshot(path='a1.png');await g.wait_for_timeout(16000);await g.click('#act');await g.wait_for_timeout(9300);await g.screenshot(path='a2.png');await g.wait_for_timeout(3400);await g.screenshot(path='a3.png')
        await g.wait_for_timeout(9000);print('\n'.join(await g.evaluate('L')))
        await g.evaluate("sim(520,m=>m.FL.ph==='ascent'?undefined:false);1");await g.wait_for_timeout(9500);print(await g.evaluate('JSON.stringify([moonDebug.FL.ph,moonDebug.CT.s,moonDebug.CT.pg])'))
        await g.evaluate("moonDebug.doAct();sim(200,m=>m.FL.ph==='coast'?undefined:false);1");await g.wait_for_timeout(4500);await g.evaluate("moonDebug.setView('in');moonDebug.doAct()");await g.wait_for_timeout(1700);await g.screenshot(path='a4.png')
        await g.evaluate("sim(200,m=>m.FL.ph==='burn'?undefined:false);moonDebug.doAct();sim(200,m=>m.FL.ph==='chase'?undefined:false);1");await g.wait_for_timeout(2500);await g.evaluate("moonDebug.doAct();sim(400,m=>m.FL.ph==='brake'?undefined:false);moonDebug.stick.x=.9;moonDebug.setVert(1);1");await g.wait_for_timeout(2500);await g.screenshot(path='a5.png');print(await g.evaluate('moonDebug.FL.ph'))
        await g.evaluate("moonDebug.stick.x=0;moonDebug.setVert(0);sim(600,dockPilot);moonDebug.stick.x=moonDebug.stick.y=0;moonDebug.setVert(0);1");await g.wait_for_timeout(500);print('end',await g.evaluate('moonDebug.FL.ph'));await b.close()
asyncio.run(main())
