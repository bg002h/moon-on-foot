import asyncio,time
from t6 import *
async def main():
    async with async_playwright() as p:
        t=time.time();b,g=await boot(p,874,402);g.set_default_timeout(100000);print('boot',time.time()-t,flush=True)
        await g.evaluate("moonDebug.S.gov=false;go(1,{rover:true}).then(()=>0)");await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden&&moonDebug.RV.ok===2');print('site',time.time()-t,flush=True);await g.evaluate("moonDebug.homeGo('hou');1")
        print(await g.evaluate("""(()=>{const m=moonDebug,h=m.HM,D=1/60;m.S.on=false;h.quiet=1;let n=0;const T=performance.now();while(n<60*900&&h.ph!=='earth'&&performance.now()-T<60000){const k=h.ph;h.fast=true;if(h.on)m.homeTick(D);else{for(let j=10;j>0&&h.ph===k;j--)m.move(D);if(h.ph==='away'&&m.rov().y>15e5)m.homeSpace()}n++}return h.ph+' '+n+' '+(performance.now()-T|0)})()"""),time.time()-t,flush=True)
        print(await g.evaluate("""(()=>{const m=moonDebug,h=m.HM,c=h.car,q=h.pairs[0];h.quiet=1;const T=performance.now();[c.e,c.n]=m.rpOut(q,-60,-12);c.h=Math.atan2(q.s,q.c);c.v=77;let n=0,o=[],w=0;while(performance.now()-T<15000&&n<6000){const a=performance.now();m.homeTick(1/60);w=Math.max(w,performance.now()-a);n++;if(n%60===0)o.push([c.air?'air':c.rp?'ramp':'gnd',c.y.toFixed(0),(c.vh||0).toFixed(1),(c.vy||0).toFixed(1),c.v.toFixed(1)].join('/'))}return n+' ticks '+(performance.now()-T|0)+' ms, worst '+w.toFixed(1)+' '+o.slice(0,30).join(' ')})()"""),flush=True);await b.close()
asyncio.run(main())
