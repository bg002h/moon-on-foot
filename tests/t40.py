import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        await g.evaluate("moonDebug.radioWake()")
        await g.click('#flyland');await g.wait_for_function('moonDebug.CAB.ok===2&&moonDebug.FL.on',timeout=90000)
        log=[]
        await g.evaluate("""()=>{window.L=[];const R=moonDebug.RD;let last='';setInterval(()=>{const s=document.getElementById('sub'),x=s.hidden?'':s.innerText.replace(/\\n/g,' | ');if(x!==last){last=x;L.push([Math.round(moonDebug.FL.agl||0),moonDebug.FL.ph,x,R.src?'audio':'-'].join('  '))}},60)}""")
        await g.wait_for_timeout(4500);await g.screenshot(path='a1.png');await g.click('#optb');await g.wait_for_timeout(500);await g.screenshot(path='a2.png');await g.click('#optb')
        await g.evaluate("moonDebug.S.yaw=1.02;moonDebug.S.pitch=-.68");await g.wait_for_timeout(1200);await g.screenshot(path='a3.png',clip={'x':60,'y':300,'width':300,'height':354});await g.evaluate("moonDebug.S.yaw=0;moonDebug.S.pitch=0")
        await g.wait_for_timeout(6000)
        # run the descent with physics kept in step with the clock
        await g.evaluate("""()=>{const m=moonDebug;let t=performance.now();window.R2=setInterval(()=>{const n=performance.now();let d=(n-t)/1000;t=n;if(m.FL.ph!=='desc')return;while(m.FL.agl>110)m.step(.04);while(d>0&&m.FL.ph==='desc'){m.step(.02);d-=.02}m.radioTick()},50)}""")
        await g.wait_for_timeout(30000);await g.screenshot(path='a4.png');await g.wait_for_timeout(40000);print('\n'.join(await g.evaluate('L')));print(await g.evaluate('[moonDebug.FL.ph,Object.keys(moonDebug.RD.buf).length,moonDebug.RD.ctx.state]'));await b.close()
asyncio.run(main())
