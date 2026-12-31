import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        print(await g.evaluate('''async()=>{const m=moonDebug,D=.016,S=m.S,o=[],r=(n)=>{for(let i=0;i<n;i++)m.move(D)};await go(2,{rover:true});const v=m.rov(),V=()=>`v ${v.v.toFixed(1)} vy ${v.vy.toFixed(1)} up ${(v.y-v.hp).toFixed(1)}`;
          for(const on of[false,true]){S.stop=on;S.big=[];v.x=v.z=300;v.hp=m.height(300,300,4);v.y=v.hp;v.vy=0;v.v=160;v.air=false;m.setVert&&m.setVert(1);r(2);o.push(`stop=${on} ground 576 km/h, 2 frames: `+V());m.setVert(0);
          v.x=v.z=300;v.hp=m.height(300,300,4);v.y=v.hp+200;v.vy=20;v.v=300;v.air=true;v.burn=4;m.setVert(1);r(2);o.push(`  air 1080 km/h, 2 frames: `+V());r(120);o.push('  held 2 s: '+V());m.setVert(0);r(60);o.push('  released 1 s: '+V())}
          m.doAct();for(const on of[false,true]){S.stop=on;m.setMode(true);S.y=m.height(S.x,S.z)+5000;m.stick.y=-1;m.setVert(1);r(200);const a=Math.hypot(S.vx,S.vz),c=S.vy;m.stick.y=0;m.setVert(0);r(1);o.push(`fly stop=${on}: ${a.toFixed(0)}/${c.toFixed(0)} m/s -> ${Math.hypot(S.vx,S.vz).toFixed(0)}/${S.vy.toFixed(0)}`)}S.stop=false;return o.join('\\n')}'''))
        async def rover(w,h):
            await g.set_viewport_size({'width':w,'height':h});await g.evaluate("go(1,{rover:true}).then(()=>{moonDebug.S.chase||moonDebug.mode2();0})");await g.wait_for_timeout(800)
            if await g.inner_text('#mode')=='Outside': await g.click('#mode')
        up="(()=>{const v=moonDebug.rov();v.y=moonDebug.height(v.x,v.z,4)+%s;v.hp=v.y-%s;v.vy=%s;v.v=60;v.air=true;moonDebug.S.stop=false})()"
        await rover(402,874);await g.evaluate(up%(140,140,12));await g.wait_for_timeout(500);await g.screenshot(path='a1.png')
        await g.click('#sunb');await g.click('#tstop');await g.wait_for_timeout(300);await g.screenshot(path='a2.png');await g.click('#sunb')
        await g.click('#act');await g.wait_for_timeout(3000);await g.screenshot(path='a3.png');await g.click('#mode');await g.evaluate("moonDebug.S.y+=23456");await g.wait_for_timeout(600);await g.screenshot(path='a4.png')
        await rover(874,402);await g.wait_for_timeout(500);await g.screenshot(path='l1.png');await g.click('#act');await g.wait_for_timeout(900);await g.screenshot(path='l2.png')
        await g.click('#sunb');await g.click('#talt');print('alt hidden',await g.evaluate("[document.getElementById('alt').hidden,localStorage['moon-alt'],localStorage['moon-stop']].join()"));await b.close()
asyncio.run(main())
