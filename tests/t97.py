import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,740);g.on('console',lambda m:print('CON',m.text[:500]) if m.type=='error' else None);g.on('pageerror',lambda e:print('PAGEERR',str(e)[:400]))
        R=lambda:g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden&&moonDebug.RV.ok===2',timeout=60000);Q=lambda n:g.evaluate("[moonDebug.RV.sc.children.length,moonDebug.rov()?.rv,moonDebug.rov()?.b.g.instanceCount,moonDebug.rov()?.d.a.visible].join()")
        await g.evaluate("moonDebug.S.gov=false;moonDebug.S.chase=true;go(1,{rover:true}).then(()=>0)");await R();await g.wait_for_timeout(500);print('one',await Q(1))
        await g.evaluate("(()=>{const v=moonDebug.rov();v.v=900;v.h=0;v.x=0;v.z=-74900;v.y=v.hp+2500;v.vy=40})()");await g.wait_for_function("Math.abs(moonDebug.rov()?.z)<40000&&document.getElementById('load').hidden",timeout=60000);await g.wait_for_timeout(500);print('new terrain',await Q(1))
        await g.evaluate("moonDebug.rov().v=0;1");await g.click('#act');await g.wait_for_timeout(900);print('got out',await Q(1),await g.evaluate("moonDebug.S.drive"));await g.screenshot(path='rv0.png')
        for s in(2,4,0): await g.evaluate(f"go({s},{{rover:true}}).then(()=>0)");await R();await g.wait_for_timeout(300);print('site',s,await Q(1))
        await g.evaluate("moonDebug.S.chase=false;1");await g.wait_for_timeout(500);print('seat',await Q(1));await g.evaluate("(()=>{const m=moonDebug;m.S.on=false;m.stick.x=.8;m.stick.y=-.4;for(let i=0;i<200;i++)m.move(1/60);m.S.on=true})()");await g.wait_for_timeout(600);print('steer',await g.evaluate("moonDebug.rov().st.toFixed(2)"));await g.evaluate("moonDebug.S.chase=true;moonDebug.S.yaw=moonDebug.rov().h+3.5;1");await g.wait_for_timeout(700);await g.screenshot(path='rv1.png')
        await b.close()
        # nothing loads: the simple rover must still be there
        b,g=await boot(p,402,740);await g.route('**/data/rover.json',lambda r:r.abort());await g.evaluate("go(1,{rover:true}).then(()=>0)");await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=60000);await g.wait_for_timeout(1500);print('no model file:',await g.evaluate("[moonDebug.RV.ok,!!moonDebug.rov().b,moonDebug.rov().rv].join()"));await b.close()
asyncio.run(main())
