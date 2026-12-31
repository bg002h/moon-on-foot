import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,740);await g.evaluate("go(0,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000)
        print(await g.evaluate("""(()=>{const m=moonDebug,D=1/60,o=[];m.S.on=false;let t=0,p=1,n=0,h=0,tu=0,dn=0,first=0;while(t<400&&m.FL.ph==='desc'){m.ctlTick(D);m.faceTick(D);if(m.CT.latch)m.ctlGo();m.step(D);t+=D;const r=m.CT.s.rate;if(r!==p&&r!==1){n++;if(r===2)dn++;if(!first)first=m.FL.agl;o.push(m.FL.agl.toFixed(0)+'m '+(-m.FL.vv).toFixed(1))}p=r;if(m.FL.agl<100){if(m.CT.hold)h++;if(m.CT.facing)tu++}}return 'clicks '+n+' (faster: '+dn+') from '+first.toFixed(0)+' m; paused frames '+h+' turned frames '+tu+' | '+o.join(', ')})()"""))
        # real frames near the ground
        await g.evaluate("moonDebug.S.on=true;go(1,{descend:true}).then(()=>0)");await g.wait_for_timeout(500)
        await g.evaluate("sim(300,m=>m.FL.ph==='desc'&&m.FL.agl>75?undefined:false);1");await g.wait_for_function("moonDebug.CT.f==='rate'",timeout=120000);await g.wait_for_timeout(300);print(await g.evaluate("[moonDebug.CT.f,moonDebug.CT.hold,moonDebug.CT.facing,moonDebug.FL.agl|0,moonDebug.CT.txt.join(' ')].join()"));await g.screenshot(path='y1.png');await b.close()
asyncio.run(main())
