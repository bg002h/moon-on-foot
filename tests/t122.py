import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);g.set_default_timeout(150000);await g.wait_for_function('document.getElementById("load").hidden');await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready')
        print(await g.evaluate("""(()=>{const m=moonDebug,G=m.GO,o=[];m.goLaunch();G.nodraw=true;const T0=performance.now();let last='',n=0,tm=0;const bad=[],ph={};const D=1/30;while(G.on&&G.ph!=='moon'&&n<30*1500){m.goTick(D);n++;tm+=D;ph[G.ph]=(ph[G.ph]||0)+D;const s=m.goState(),z=[...s.p,...s.u,...s.n,...s.f,s.h,s.v,m.S.yaw,m.S.pitch];if(z.some(x=>!isFinite(x))&&bad.length<5)bad.push(G.ph+' '+G.d+' '+z.join());if(G.ph!==last){last=G.ph;o.push(last+' h '+(s.h/1e3).toFixed(0)+' km v '+s.v.toFixed(0)+' yaw '+m.S.yaw.toFixed(2)+' pit '+m.S.pitch.toFixed(2))}}
          G.nodraw=false;const s=m.goState();return o.join('\\n')+'\\nphase seconds '+JSON.stringify(ph,(k,v)=>typeof v==='number'?Math.round(v):v)+' total '+(tm/60).toFixed(1)+' min, cost '+((performance.now()-T0)/n).toFixed(2)+' ms/tick\\nbad '+bad.join('\\n')+'\\nLOI from '+(G.path.ta/3600).toFixed(1)+' h, lasts '+G.path.lo+' s, orbit '+((G.mr-m.HP.RM)/1e3).toFixed(0)+' km, sun over LOI '+(()=>{const u=s.u;return u.map(x=>x.toFixed(2))})()})()"""))
        await b.close()
asyncio.run(main())
