import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,740);await g.evaluate("moonDebug.S.chase=true;go(1,{rover:true}).then(()=>0)");await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden&&moonDebug.RV.ok===2',timeout=60000);await g.wait_for_timeout(800)
        print(await g.evaluate("""(()=>{const m=moonDebug,r=m.ren,o=[];r.info.autoReset=false;const T=(n)=>{r.info.reset();const t=performance.now();for(let i=0;i<3;i++)m.draw(1/60);r.getContext().finish();o.push(n+': '+(r.info.render.triangles/3/1000|0)+'k tris, '+(r.info.render.calls/3|0)+' calls, '+((performance.now()-t)/3|0)+' ms here')};T('rover');m.S.chase=true;return o.join(' | ')})()"""));await b.close()
asyncio.run(main())
