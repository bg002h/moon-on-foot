import asyncio,sys
from t6 import *
# plays the controls at a steady 60 frames a second with no drawing, and records how far off-centre each control is when it moves
H='''window.play=(sec,o={})=>{const m=moonDebug,C=m.CT,R=Math.PI/180,L=[];m.S.on=false;let prev=JSON.stringify(C.s),hp=C.hold,fp=C.facing;const D=1/60;
 const off=n=>{const d=m.CTL[n]?.d;if(!d)return null;const[a,b,r]=[d[0]*R,d[1]*R,d[2]],e=m.CW.e,x=r*Math.cos(b)*Math.cos(a)-e.x,y=r*Math.sin(b)-e.y,z=r*Math.cos(b)*Math.sin(a)-e.z,ya=Math.atan2(z,x),pi=Math.atan2(y,Math.hypot(x,z));return[(ya-m.S.yaw)/R,(pi-m.S.pitch)/R].map(v=>+v.toFixed(0))};
 for(let t=0;t<sec;t+=D){m.ctlTick(D);m.faceTick(D);if(!C.hold&&!o.freeze)m.step(D);if(C.hold!==hp){hp=C.hold;L.push(`${t.toFixed(2)}s ## time ${hp?'STOPS':'runs'} yaw ${(m.S.yaw/R).toFixed(0)}`)}if(C.facing!==fp){fp=C.facing;L.push(`${t.toFixed(2)}s ## view ${fp?'TURNS':'goes back'}`)}const s=JSON.stringify(C.s);if(s!==prev){const a=JSON.parse(prev);for(const k in C.s)if((a[k]??0)!==C.s[k]&&!(k[0]==='k'&&C.s[k]===0))L.push(`${t.toFixed(1)}s ${k}->${C.s[k]} off-centre ${off(k)} zoom ${C.fz.toFixed(1)} facing ${C.facing}${C.hold?' PAUSED cd '+C.cd.toFixed(1)+' alt '+Math.round(m.FL.agl||0):''}`);prev=s}}
 m.S.on=true;return m.FL.ph+' end yaw '+(m.S.yaw/R).toFixed(0)+'\\n   '+L.join('\\n   ')};1'''
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874);await g.evaluate(H);print(await g.evaluate('[moonDebug.CT.pz,moonDebug.CT.face].join()'))
        async def P(name,ex): print(name,await g.evaluate(ex),'| view',await g.evaluate("moonDebug.FL.view+' peek '+moonDebug.FL.peek"),flush=True)
        await g.evaluate("go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000)
        await P('LANDING START','play(8)')
        await g.evaluate('moonDebug.doAct();1');await P('FLY BY HAND','play(5)');await g.evaluate('moonDebug.doAct();1');await P('AUTOPILOT','play(5)')
        await g.evaluate("sim(300,m=>m.FL.ph==='desc'?undefined:false);1");await P('LANDED','play(20)')
        await g.evaluate("moonDebug.doAct();moonDebug.board(moonDebug.gear().find(g=>g.k==='own:lm'));1");await P('BOARDED','play(6)');await g.evaluate('moonDebug.doAct();1');await P('LAUNCH','play(32)')
        await g.evaluate("sim(520,m=>m.FL.ph==='ascent'?undefined:false);1");await P('ORBIT','play(16)')
        await g.evaluate("sim(9000,m=>m.FL.ph==='coast'?(m.FL.skip=true,undefined):false);1");print(await g.evaluate('moonDebug.FL.ph'));await P('BURN READY','play(8)');await b.close()
asyncio.run(main())
