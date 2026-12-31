import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874);await g.evaluate("go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000)
        # whole autopilot landing and launch at a steady 60 frames a second, nothing touched, defaults as shipped
        print(await g.evaluate("""(()=>{const m=moonDebug,D=1/60,o=[];m.S.on=false;let t=0,h=0,w=0,taps=0;const run=(end,max)=>{const t0=t;h=0;while(t-t0<max&&!end()){m.ctlTick(D);m.faceTick(D);m.step(D);if(m.CT.hold){h+=D;if(m.CT.latch&&(w+=D)>1){w=0;taps++;m.ctlGo()}}t+=D}o.push(m.FL.ph+' after '+(t-t0).toFixed(0)+' s, stopped '+h.toFixed(1)+' s, taps '+taps+', stuck '+!!m.CT.hold)};
        run(()=>m.FL.ph==='landed',400);run(()=>0,15);m.doAct();m.board(m.gear().find(g=>g.k==='own:lm'));run(()=>0,8);m.doAct();run(()=>m.FL.ph==='ascent',60);run(()=>m.FL.ph==='coast',600);run(()=>0,12);m.doAct();run(()=>m.FL.ph==='burn',400);run(()=>0,6);m.doAct();run(()=>m.FL.ph==='chase',400);m.doAct();run(()=>m.FL.ph==='near',400);run(()=>0,6);m.S.on=true;return o.join('\\n')})()"""));
        print(await g.evaluate("""(()=>{const m=moonDebug,D=1/60,R=57.3,o=[],run=(end,max=30)=>{let t=0;while(t<max&&!end()){m.ctlTick(D);m.faceTick(D);m.step(D);t+=D}return t.toFixed(1)};m.leaveFlight?.();return 1})()"""))
        await g.evaluate("go(4,{descend:true}).then(()=>0)");await g.wait_for_timeout(3000)
        print(await g.evaluate("""(()=>{const m=moonDebug,D=1/60,R=57.3,o=[];m.S.on=false;const run=(end,max=30)=>{let t=0;while(t<max&&!end()){m.ctlTick(D);m.faceTick(D);m.step(D);t+=D}return t.toFixed(1)};
        run(()=>m.CT.latch);m.ctlGo();run(()=>0,3);m.doAct();run(()=>m.CT.hold);run(()=>0,.3);o.push('early tap: holding '+m.CT.hold);m.ctlGo();run(()=>0,.1);o.push('after '+m.CT.hold);run(()=>0,4);o.push('4 s on, held '+m.CT.hold+' yaw '+(m.S.yaw*R).toFixed(0)+' switch '+m.CT.s.mode);
        m.doAct();run(()=>m.CT.latch);m.CT.drag=60;m.S.yaw=-1;run(()=>0,1);o.push('swiped: held '+m.CT.hold+' yaw '+(m.S.yaw*R).toFixed(0));m.ctlGo();run(()=>0,2);o.push('resumed: held '+m.CT.hold+' yaw '+(m.S.yaw*R).toFixed(0)+' after');m.S.on=true;return o.join(' | ')})()"""));await b.close()
asyncio.run(main())
