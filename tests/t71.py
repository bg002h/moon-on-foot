import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874);await g.evaluate("go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000)
        # whole autopilot landing and launch at a steady 60 frames a second, nothing touched, defaults as shipped
        print(await g.evaluate("""(()=>{const m=moonDebug,D=1/60,o=[];m.S.on=false;let t=0,h=0,w=0,taps=0,log=[];const run=(end,max)=>{const t0=t;h=0;while(t-t0<max&&!end()){m.ctlTick(D);m.faceTick(D);m.step(D);if(m.CT.hold){h+=D;if(m.CT.latch&&(w+=D)>1){w=0;taps++;log.push((m.CT.f==='dsky'?'keys '+m.CT.txt[0]:m.CT.f)+(m.CT.cd>0?' @T-'+m.CT.cd.toFixed(1):''));m.ctlGo()}}t+=D}o.push(m.FL.ph+' after '+(t-t0).toFixed(0)+' s, stopped '+h.toFixed(1)+' s, taps '+taps+', stuck '+!!m.CT.hold+'  after-list: '+log.join(' / '));log=[]};
        run(()=>m.FL.ph==='landed',400);run(()=>0,40);m.doAct();m.board(m.gear().find(g=>g.k==='own:lm'));run(()=>0,8);m.doAct();run(()=>m.FL.ph==='ascent',60);run(()=>m.FL.ph==='coast',600);run(()=>0,25);m.doAct();run(()=>m.FL.ph==='burn',400);run(()=>0,12);m.doAct();run(()=>m.FL.ph==='chase',400);m.doAct();run(()=>m.FL.ph==='near',400);run(()=>0,12);m.S.on=true;return o.join('\\n')})()"""));
        await g.evaluate("moonDebug.S.on=false;1");await b.close()
asyncio.run(main())
