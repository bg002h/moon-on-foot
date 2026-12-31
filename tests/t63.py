import asyncio
from t6 import *
SN="""(()=>{const m=moonDebug,F=m.FL,r=m.RD.cur;return JSON.stringify({ph:F.ph,t:+(F.t||0).toFixed(2),agl:+(F.agl||0).toFixed(1),r:F.o?.r?.map?.(v=>Math.round(v)),cd:+m.CT.cd.toFixed(2),ct:+m.CT.t.toFixed(2),sub:document.querySelector('#sub').textContent.slice(0,40),name:document.querySelector('#wname').textContent,btn:document.querySelector('#hold').hidden?'-':document.querySelector('#hold').textContent})})()"""
async def main():
    async with async_playwright() as p:
        for(w,h)in((402,874),(874,402)):
            b,g=await boot(p,w,h);print(w,h)
            async def chk(name,n=2):
                await g.click('#hold');await g.wait_for_timeout(500);a=await g.evaluate(SN);await g.wait_for_timeout(2500);c=await g.evaluate(SN);print(name,'FROZEN' if a==c else 'MOVED',a if a==c else a+' > '+c);await g.screenshot(path=f'h{w}{name}.png');await g.click('#hold');await g.wait_for_timeout(1500);d=await g.evaluate(SN);print('   resumed','ok' if d!=c else 'STUCK',d,flush=True)
            await g.evaluate("go(0,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);await g.wait_for_timeout(2500);await chk('auto')
            await g.evaluate("moonDebug.doAct();1");await g.wait_for_timeout(500);await chk('hand')
            if w<500:
                await g.evaluate("moonDebug.doAct();sim(300,m=>m.FL.ph==='desc'?undefined:false);1");await g.wait_for_timeout(1500);print('landed',await g.evaluate(SN))
                await g.evaluate("moonDebug.doAct();moonDebug.board(moonDebug.gear().find(g=>g.k==='own:lm'));1");await g.wait_for_timeout(500);print('pad',await g.evaluate(SN));await g.click('#act');await g.wait_for_timeout(1500);await chk('count')
                await g.click('#act');await g.wait_for_timeout(1500);await chk('ascent');await g.evaluate("sim(520,m=>m.FL.ph==='ascent'?undefined:false);1");await g.wait_for_timeout(1000);await chk('orbit')
            await b.close()
asyncio.run(main())
