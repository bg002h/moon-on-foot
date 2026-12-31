import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874);await g.touchscreen.tap(200,430) if False else None
        await g.evaluate("go(0,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);await g.click('#optb');await g.click('#oaud');await g.click('#oaud');await g.click('#optb')
        await g.wait_for_timeout(1500)
        await g.evaluate("""window.R=()=>{const r=moonDebug.RD;return JSON.stringify({ctx:r.ctx?.state,src:!!r.src,cur:r.cur&&r.cur.c[0],at:r.cur&&+(((r.h||performance.now())-r.cur.t0)/1000).toFixed(2)})};1""")
        await g.evaluate("""(async()=>{for(let i=0;i<60&&!Object.keys(moonDebug.RD.buf).length;i++)await new Promise(r=>setTimeout(r,200));moonDebug.RD.done={};radioPlay?.('Apollo 17','pitchover');return 1})()""") if await g.evaluate("typeof radioPlay!=='undefined'") else None
        await g.evaluate("{const r=moonDebug.RD;r.buf['Apollo 17pitchover']=r.ctx.createBuffer(1,48000*9,48000);const o=r.ctx.createBufferSource.bind(r.ctx);window.LOG=[];r.ctx.createBufferSource=()=>{const s=o(),a=s.start.bind(s),z=s.stop.bind(s);s.start=(...q)=>{LOG.push('start at '+q[1].toFixed(2)+' for '+q[2].toFixed(2));a(...q)};s.stop=()=>{LOG.push('stop');z()};return s}}moonDebug.RD.wait=['pitchover',performance.now()+300];moonDebug.RD.cur=null;1");await g.wait_for_timeout(1500);print('playing',await g.evaluate('R()'))
        await g.click('#hold');await g.wait_for_timeout(600);print('paused',await g.evaluate('R()'));await g.wait_for_timeout(3000);print('paused+3s',await g.evaluate('R()'));await g.screenshot(path='h5.png');await g.click('#hold');await g.wait_for_timeout(500);print('resumed',await g.evaluate('R()'));print(await g.evaluate('LOG.join(" | ")'));await b.close()
asyncio.run(main())
