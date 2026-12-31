import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        for i in (0,1,3):
            await g.evaluate(f"go({i})");await g.evaluate("(()=>{const m=moonDebug,q=m.gear().find(g=>g.t==='lrv');m.S.x=q.x+1;m.S.z=q.z+2.6;m.S.y=m.height(m.S.x,m.S.z)+1.7})()");await g.wait_for_timeout(2500);await g.click('#act');await g.wait_for_timeout(500)
            print(i,await g.evaluate('''()=>{const m=moonDebug,v=m.rov();const out=[];let air=0,mh=0,t=0,t18=0;v.h+=Math.PI/2;m.S.big=[];const D=.016;m.stick.y=-1;for(;t<30;t+=D){m.move(D);if(v.v>38.5&&!t18)t18=t;mh=Math.max(mh,v.y-m.height(v.x,v.z,4));if(v.air)air+=D;if(![v.x,v.y,v.z,v.v].every(isFinite))return 'NaN'}out.push('to 139 km/h '+t18.toFixed(1)+'s','v '+(v.v*3.6).toFixed(0),'air '+(air/.3).toFixed(0)+'%','hop '+mh.toFixed(1)+'m');let h0=v.h;m.stick.x=1;for(t=0;t<4;t+=D)m.move(D);out.push('turn '+((v.h-h0)*57.3/4).toFixed(0)+'/s');m.stick.y=-.3;for(t=0;t<4;t+=D)m.move(D);h0=v.h;const v0=v.v;for(t=0;t<2;t+=D)m.move(D);out.push('slow '+(v0*3.6).toFixed(0)+' km/h turn '+((v.h-h0)*57.3/2).toFixed(0)+'/s');m.stick.x=0;m.stick.y=-1;for(t=0;t<8;t+=D)m.move(D);m.stick.y=0;m.setVert(1);t=0;while(v.v>.05&&t<20){m.move(D);t+=D}m.setVert(0);out.push('stop '+t.toFixed(1)+'s');return out.join(' | ')}'''))
            await g.evaluate("moonDebug.doAct()")
        await b.close()
asyncio.run(main())
