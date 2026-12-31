import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,740);await g.evaluate("go(0,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000)
        print(await g.evaluate("""(()=>{const m=moonDebug,D=1/60,o=[];m.S.on=false;let t=0,l=1e9,pa=m.FL.agl;while(t<400&&m.FL.ph==='desc'){pa=m.FL.agl;m.ctlTick(D);m.faceTick(D);if(m.CT.latch)m.ctlGo();m.step(D);t+=D;const a=m.FL.agl;if(a<l*.8||a<30&&a<l-4){l=a;o.push(a.toFixed(0)+' m: '+((pa-a)/D).toFixed(1)+' m/s vz '+m.FL.vz+' t '+t.toFixed(0))}}return o.join('\\n')})()"""));await b.close()
asyncio.run(main())
