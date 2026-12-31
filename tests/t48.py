import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        q="(()=>{const m=moonDebug,C=m.CT;return JSON.stringify({ph:m.FL.ph,name:document.getElementById('wname').textContent,yaw:+m.S.yaw.toFixed(2),pit:+m.S.pitch.toFixed(2),fz:+C.fz.toFixed(2),facing:C.facing,hold:!!C.hold,cd:+C.cd.toFixed(1),t:C.txt[0],E:m.CW.e.toArray().map(v=>+v.toFixed(2)),agl:Math.round(m.FL.agl||0)})})()"
        # real-time control clock on this slow machine
        rt="()=>{const m=moonDebug;let t=performance.now(),a=m.CT.t;window.RT=setInterval(()=>{const n=performance.now(),lag=(n-t)/1000-(m.CT.t-a);if(lag>.06&&m.S.on)m.ctlTick(lag)},40)}"
        await g.evaluate("moonDebug.CT.pz=true;go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);await g.evaluate(rt)
        for i in range(7): await g.wait_for_timeout(800);print(await g.evaluate(q));(await g.screenshot(path='a1.png')) if i==2 else None
        # walk with the left thumb while the autopilot flies
        await g.evaluate("moonDebug.CT.pz=false;moonDebug.walkLoad();1");await g.wait_for_function('moonDebug.CW.ok===2',timeout=60000);await g.evaluate("moonDebug.S.yaw=0;moonDebug.stick.y=.9;moonDebug.stick.x=0;1");await g.wait_for_timeout(2500);print('back',await g.evaluate(q));await g.evaluate("moonDebug.stick.y=0;moonDebug.stick.x=.9;1");await g.wait_for_timeout(4000);print('right',await g.evaluate(q));await g.evaluate("moonDebug.stick.x=0;1");await g.screenshot(path='a2.png')
        await g.click('#act');await g.wait_for_timeout(4000);print('fly by hand',await g.evaluate(q));await g.click('#act')
        await g.evaluate("sim(300,m=>m.FL.ph==='desc'?undefined:false);1")
        for i in range(9): await g.wait_for_timeout(1300);print(await g.evaluate(q));(await g.screenshot(path='a3.png')) if i==0 else None
        await g.click('#act');await g.wait_for_timeout(600);await g.click('#act');await g.wait_for_timeout(5500);await g.click('#act')
        for i in range(9): await g.wait_for_timeout(1300);print(await g.evaluate(q));(await g.screenshot(path=f'a{4+i//2}.png')) if i in(1,3) else None
        await g.click('#optb') if await g.is_visible('#optb') else None;await g.wait_for_timeout(500);await g.screenshot(path='a6.png');await b.close()
asyncio.run(main())
