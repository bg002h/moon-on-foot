import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        print(await g.evaluate('''async()=>{const m=moonDebug,D=.016,out=[];for(const[gov,v0]of[[false,0],[false,160],[true,5]]){m.S.gov=gov;await go(2,{rover:true});const v=m.rov();v.v=v0;m.stick.y=0;const lim=gov?10:320;m.thrust();let mx=0;for(let t=0;t<4.2;t+=D){m.S.big=[];m.move(D);mx=Math.max(mx,v.v)}out.push(`gov ${gov}: one tap from ${(v0*3.6).toFixed(0)} -> peak ${(mx*3.6).toFixed(0)} km/h`);m.stick.y=-1;let t=0,pk=0;for(;t<90;t+=D){m.S.big=[];if(!(v.burn>0))m.thrust();m.move(D);pk=Math.max(pk,v.v);if(v.v>lim*.985)break}out.push(`  repeated taps: ${(v.v*3.6).toFixed(0)} km/h after ${t.toFixed(0)} s, peak ${(pk*3.6).toFixed(0)}, cap ${(lim*3.6).toFixed(0)}`);pk=0;for(let q=0;q<30;q+=D){m.S.big=[];if(!(v.burn>0))m.thrust();m.move(D);pk=Math.max(pk,v.v)}out.push('  held 30 s more, peak '+(pk*3.6).toFixed(0));v.burn=0;for(let q=0;q<20;q+=D){m.S.big=[];m.move(D)}out.push('  20 s after, wheels only: '+(v.v*3.6).toFixed(0))}m.stick.y=0;m.S.gov=false;return out.join('\\n')}'''))
        await g.evaluate("go(1).then(()=>0)");await g.click('#back');await g.wait_for_timeout(500);await g.click('#chips button:nth-child(2)');await g.click('#inrover');await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=90000);await g.wait_for_timeout(1200);await g.click('#mode');await g.wait_for_timeout(1500);await g.screenshot(path='a1.png')
        await g.click('#down');await g.wait_for_timeout(1400);await g.evaluate("moonDebug.rov().burn=4");await g.wait_for_timeout(700);await g.screenshot(path='a2.png');print('btn',await g.inner_text('#down'),await g.evaluate('[moonDebug.rov().fire,moonDebug.rov().v]'))
        await g.evaluate("moonDebug.S.yaw+=2.2;moonDebug.S.pitch=-.1;moonDebug.rov().burn=4");await g.wait_for_timeout(900);await g.screenshot(path='a3.png')
        await g.evaluate("moonDebug.rov().v=250;moonDebug.rov().burn=4");await g.click('#mode');await g.wait_for_timeout(900);await g.screenshot(path='a4.png')
        await g.evaluate("moonDebug.rov().burn=0;moonDebug.rov().v=0");await g.click('#back');await g.wait_for_timeout(300);await g.click('#chips button:nth-child(3)');await g.click('#land');await g.wait_for_function('moonDebug.S.on&&document.getElementById("load").hidden',timeout=90000);await g.wait_for_timeout(1500)
        await b.close()
asyncio.run(main())
