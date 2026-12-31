import asyncio
from t6 import *
PILOT='''window.dockPilot=m=>{const F=m.FL;if(F.ph!=='dock')return false;const g=m.dockGeo(m.csmNow());const c=m.csmNow();const cv=F.o.v.map((v,i)=>v-c.v[i]);const V3=m.S.sunF.constructor;const r=new V3(0,0,1).applyQuaternion(F.q),u=new V3(-1,0,0).applyQuaternion(F.q),l=new V3(...g.l),v=new V3(...cv);const pd=(p,w)=>Math.max(-1,Math.min(1,(-p*.06-w)*4));m.stick.x=pd(l.dot(r),v.dot(r));m.stick.y=-pd(l.dot(u),v.dot(u));const cl=-v.dot(new V3(...F.ax)),want=g.rng>10?.6:.22;m.setVert(g.lat>1&&g.rng<8?-1:cl<want-.03?1:cl>want+.05?-1:0)};
window.mission=async i=>{const m=moonDebug;await go(i);m.board(m.gear().find(g=>g.t==='lm'));m.doAct();if(m.FL.ph==="pad")m.doAct();const L=[];const lim=(s,p)=>sim(s,m=>m.FL.ph===p?undefined:false);m.FL.warp=10;lim(80,'ascent');L.push(m.FL.ph,m.FL.why||'',m.FL.e&&[m.FL.e.pe/1e3|0,m.FL.e.ap/1e3|0].join('x'));m.doAct();lim(120,'coast');L.push(m.FL.ph);m.doAct();lim(90,'burn');L.push(m.FL.ph,'t'+Math.round(m.FL.t));m.doAct();lim(120,'chase');L.push(m.FL.ph,'rng'+Math.round(m.FL.rng||0));lim(10,'x');m.doAct();lim(400,'brake');L.push(m.FL.ph);sim(600,dockPilot);m.stick.x=m.stick.y=0;m.setVert(0);L.push(m.FL.ph,m.FL.bump||'',m.FL.vc&&m.FL.vc.toFixed(2),m.FL.lc&&m.FL.lc.toFixed(2),'T '+(m.FL.t/3600).toFixed(2)+'h','dv '+Math.round(m.FL.dv));return L.join(' ')};1'''
async def main():
    async with async_playwright() as p:
        b,g=await boot(p);await g.evaluate(PILOT)
        for i in (0,1,2,3,4,5): print(i,await g.evaluate('i=>mission(i)',i))
        print('manual ascent',await g.evaluate('''async()=>{const m=moonDebug;await go(2);m.board(m.gear().find(g=>g.t==='lm'));m.doAct();sim(20);m.doAct();const ph=sim(600,m=>{if(m.FL.ph!=='ascent')return false;m.stick.y=-Math.max(-1,Math.min(1,(m.FL.gp-m.FL.pit)*5))});m.stick.y=0;return [ph,m.FL.why||'',m.FL.e&&m.FL.e.pe,m.FL.e&&m.FL.e.ap,m.FL.pl&&m.FL.pl.d1+m.FL.pl.d2]}'''))
        print('bad ascent',await g.evaluate('''async()=>{const m=moonDebug;await go(2);m.board(m.gear().find(g=>g.t==='lm'));m.doAct();sim(20);m.doAct();const ph=sim(600,m=>{if(m.FL.ph!=='ascent')return false;m.stick.y=-1});m.stick.y=0;return [ph,m.FL.why]}'''))
        # own lander: land, step out, board, launch
        print('own',await g.evaluate('''async()=>{const m=moonDebug;await go(7,{descend:true});sim(300,m=>m.FL.ph==='desc'?undefined:false);const a=m.FL.ph;m.doAct();const w=[m.S.on,m.FL.on,Math.round(m.S.y-m.S.g)];const q=m.gear().find(g=>g.k==='own:lm');m.board(q);m.doAct();sim(60);return [a,w,m.FL.ph,Math.round(Math.hypot(...m.FL.o.v)),m.FL.N]}'''))
        await b.close()
if __name__=='__main__': asyncio.run(main())
