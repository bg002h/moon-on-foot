import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        async def s(n,w=1500): await g.wait_for_timeout(w);await g.screenshot(path=n)
        await g.evaluate("go(1)");await g.evaluate("(()=>{const m=moonDebug,q=m.gear().find(g=>g.t==='lrv');m.S.x=q.x+1;m.S.z=q.z+2.6;m.S.y=m.height(m.S.x,m.S.z)+1.7})()");await g.wait_for_timeout(2500);await g.click('#act');await g.wait_for_timeout(700);print('btn',await g.inner_text('#mode'))
        # physics stats, driven through the app's own step
        print(await g.evaluate('''()=>{const m=moonDebug,v=m.rov();const out=[];let air=0,mh=0,t=0,t18=0;m.stick.y=-1;for(;t<30;t+=.016){m.move(.016);if(v.v>19.5&&!t18)t18=t;const h=v.y-m.height(v.x,v.z,4);mh=Math.max(mh,h);if(v.air)air+=.016;if(![v.x,v.y,v.z,v.v].every(isFinite))return 'NaN'}out.push('to 19.5 m/s '+t18.toFixed(1)+'s','v '+v.v.toFixed(1),'air s '+air.toFixed(1),'max hop '+mh.toFixed(2),'km '+(v.odo/1000).toFixed(2));const h0=v.h;m.stick.x=1;for(t=0;t<4;t+=.016)m.move(.016);out.push('turn deg/s '+((v.h-h0)*57.3/4).toFixed(0));m.stick.x=0;m.stick.y=0;m.setVert(1);t=0;while(v.v>.05&&t<20){m.move(.016);t+=.016}m.setVert(0);out.push('brake s '+t.toFixed(1));return out.join(' | ')}'''))
        await g.click('#mode');await s('a1.png',2500);print('btn',await g.inner_text('#mode'))
        await g.evaluate("moonDebug.stick.y=-1");await s('a2.png',9000);print(await g.inner_text('#wpos'))
        await g.evaluate("moonDebug.S.yaw+=2.3;moonDebug.S.pitch=-.12;moonDebug.stick.x=.4");await s('a3.png',2500)
        await g.evaluate("moonDebug.stick.x=0");await g.click('#mode');await s('a4.png',2500)
        await g.evaluate("moonDebug.stick.y=0");await g.click('#mode');await g.set_viewport_size({'width':874,'height':402});await s('l1.png',2500);await g.click('#act');await s('l2.png',2500);print('out',await g.evaluate('[moonDebug.S.drive,moonDebug.S.y-moonDebug.S.g]'),await g.inner_text('#act'))
        await b.close()
asyncio.run(main())
