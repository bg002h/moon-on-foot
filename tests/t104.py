import asyncio,time,sys
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);g.set_default_timeout(200000)
        if len(sys.argv)>1: await g.route('**/lander.json',lambda r:r.abort())
        await g.evaluate("go(0,{descend:true}).then(()=>0)");await g.wait_for_timeout(6000);print('lander',await g.evaluate("moonDebug.LND.ok"))
        await g.evaluate("sim(300,m=>m.FL.ph==='desc'?undefined:false);moonDebug.walkLoad();1");await g.wait_for_function('moonDebug.CW.ok===2')
        F="new Promise(ok=>{let n=0,t=performance.now(),mx=0,l=t;const f=()=>{const q=performance.now();mx=Math.max(mx,q-l);l=q;if(++n>=6)ok('avg '+((q-t)/n|0)+' max '+(mx|0)+' ms, '+moonDebug.ren.info.render.triangles);else requestAnimationFrame(f)};requestAnimationFrame(f)})"
        print('inside',await g.evaluate(F));t=time.time();await g.evaluate("document.querySelector('#act').click()");print('js click',time.time()-t);print('outside',await g.evaluate(F),time.time()-t);print(await g.evaluate(F))
        print(await g.evaluate("[moonDebug.FL.on,moonDebug.CAB.m.visible,moonDebug.S.x.toFixed(1)].join()"));await b.close()
asyncio.run(main())
