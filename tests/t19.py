import asyncio
from t6 import *
DR='''async i=>{const m=moonDebug;await go(i,{rover:true});const v=m.rov();let air=0,mh=0,t=0,ta=0;m.S.big=[];const D=.016;v.h=0;m.stick.y=-1;let n=0;for(;t<40;t+=D){m.move(D);n++;if(v.v>155&&!ta)ta=t;mh=Math.max(mh,v.y-m.height(v.x,v.z,4));if(v.air)air+=D;if(![v.x,v.y,v.z,v.v].every(isFinite))return 'NaN'}const o=['to 558 km/h '+ta.toFixed(1)+'s','v '+(v.v*3.6).toFixed(0),'air '+(air/.4).toFixed(0)+'%','max height '+mh.toFixed(0)+'m'];let h0=v.h;m.stick.x=1;for(t=0;t<4;t+=D)m.move(D);o.push('turn '+((v.h-h0)*57.3/4).toFixed(0)+'/s');m.stick.x=0;m.stick.y=-.35;for(t=0;t<30;t+=D)m.move(D);o.push('35% stick '+(v.v*3.6).toFixed(0)+' km/h');m.stick.y=-1;for(t=0;t<25;t+=D)m.move(D);m.stick.y=0;m.setVert(1);t=0;while(v.v>.05&&t<40){m.move(D);t+=D}m.setVert(0);o.push('stop '+t.toFixed(1)+'s');return o.join(' | ')}'''
async def main():
    async with async_playwright() as p:
        b,g=await boot(p);print('gov default',await g.is_checked('#govc'));await g.screenshot(path='a1.png')
        for i in (0,1,2,3,7): print(i,await g.evaluate(DR,i))
        t=await g.evaluate('''async()=>{const m=moonDebug;await go(2,{rover:true});m.rov().v=160;m.stick.y=-1;const a=performance.now();for(let i=0;i<300;i++)m.move(.016);return ((performance.now()-a)/300).toFixed(2)}''');print('ms per move',t)
        # terrain hand-off
        print('roam',await g.evaluate('''async()=>{const m=moonDebug;m.stick.y=-1;const v=m.rov();v.x=-74900;v.z=0;v.h=-Math.PI/2;v.v=150;for(let i=0;i<120&&Math.hypot(v.x,v.z)<75100;i++)m.move(.016);await new Promise(r=>setTimeout(r,9000));const w=m.rov();return [w.q.n,Math.round(w.v),Math.round(Math.hypot(w.x,w.z)),m.S.drive,m.S.la.toFixed(2),m.S.lo.toFixed(2)]}'''))
        await g.evaluate('moonDebug.stick.y=0');await g.click('#back');await g.wait_for_timeout(600);await g.click('#gov');print('gov on',await g.is_checked('#govc'));await g.screenshot(path='a2.png')
        print('governed',await g.evaluate('''async()=>{const m=moonDebug;await go(1,{rover:true});const v=m.rov();m.stick.y=-1;let mx=0;for(let t=0;t<30;t+=.016){m.move(.016);mx=Math.max(mx,v.v)}m.stick.y=0;return (mx*3.6).toFixed(1)}'''))
        await g.reload();await g.wait_for_function('window.moonDebug',timeout=120000);print('remembered',await g.is_checked('#govc'));await g.set_viewport_size({'width':874,'height':402});await g.wait_for_timeout(1500);await g.screenshot(path='l1.png');await b.close()
asyncio.run(main())
