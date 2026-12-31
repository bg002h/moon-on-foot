import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);g.on('console',lambda m:print('CON',m.text[:900]) if m.type in('error',) else None);g.on('pageerror',lambda e:print('PAGEERR',str(e)[:400]))
        await g.evaluate("moonDebug.S.gov=false;moonDebug.S.chase=true;go(2,{rover:true}).then(()=>0)");await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden&&moonDebug.RV.ok===2',timeout=60000)
        await g.add_style_tag(content='#hud{opacity:0}');await g.evaluate("moonDebug.setZoom(1.9);moonDebug.S.yaw=moonDebug.rov().h+.7;moonDebug.S.pitch=-.12;1");await g.wait_for_timeout(1500);await g.screenshot(path='rv0.png',timeout=90000)
        await g.evaluate("moonDebug.setZoom(1);moonDebug.homeGo('cap');1")
        await g.evaluate("(()=>{const m=moonDebug,D=1/30;m.S.on=false;let n=0;while(n++<9000&&!(m.HM.ph==='away'&&m.rov().y>15e5)){m.HM.fast=true;m.move(D)}m.homeSpace();m.S.on=true})()")
        TL=lambda e:g.evaluate("(e=>{const m=moonDebug,h=m.HM;m.S.on=false;h.quiet=1;let n=0;while(n++<60*400&&!e(h))m.homeTick(1/30);h.quiet=0;m.homeTick(1/60);m.S.on=true})("+e+")")
        await TL("h=>h.t0>4");await g.wait_for_timeout(900);await g.screenshot(path='rv1.png',timeout=90000)
        await TL("h=>h.ph==='entry'&&h.e.q>40");await g.wait_for_timeout(900);await g.screenshot(path='rv2.png',timeout=90000)
        await TL("h=>h.ph==='earth'&&h.tm>h.dn+6");await g.evaluate("moonDebug.setZoom(1.5);moonDebug.S.yaw=moonDebug.HM.car.h-.8;1");await g.wait_for_timeout(1200);await g.screenshot(path='rv9.png',timeout=90000);await b.close()
asyncio.run(main())
