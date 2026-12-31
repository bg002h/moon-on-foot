import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p);await g.evaluate("go(1)");await g.evaluate("(()=>{const m=moonDebug,q=m.gear().find(g=>g.t==='lrv');m.S.x=q.x+1;m.S.z=q.z+2.6;m.S.y=m.height(m.S.x,m.S.z)+1.7})()");await g.wait_for_timeout(2500);await g.click('#act');await g.wait_for_timeout(500);print('boulders within 420 m',await g.evaluate('moonDebug.S.big.length'))
        print(await g.evaluate('''()=>{const m=moonDebug,v=m.rov(),o=[];for(const[r,off]of[[.6,.1],[.9,.4],[2.4,.3],[2.4,1.5]]){v.v=30;v.vy=0;v.air=false;const s=Math.sin(v.h),c=Math.cos(v.h);m.S.big=[[v.x+s*12+c*off,v.z-c*12+s*off,r]];m.stick.y=-1;let mn=99,mh=0;for(let t=0;t<2;t+=.016){m.move(.016);mn=Math.min(mn,v.v);mh=Math.max(mh,v.y-m.height(v.x,v.z,4))}const p=(v.x-m.S.big[0][0])*s-(v.z-m.S.big[0][1])*c;o.push(`rock r${r}: slowest ${(mn*3.6).toFixed(0)} km/h, hop ${mh.toFixed(1)} m, ${p>0?'got past':'STUCK'}`)}m.stick.y=0;m.S.big=[];return o.join('\\n')}'''))
        await g.evaluate("moonDebug.rov().v=0;moonDebug.stick.y=0");await b.close()
asyncio.run(main())
