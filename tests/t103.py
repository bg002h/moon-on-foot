import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);g.set_default_timeout(120000)
        await g.evaluate("moonDebug.S.gov=false;go(1,{rover:true}).then(()=>0)");await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden&&moonDebug.RV.ok===2',timeout=90000);await g.evaluate("moonDebug.homeGo('cap');1")
        await g.evaluate("""(()=>{const m=moonDebug,h=m.HM,D=1/60;m.S.on=false;h.quiet=1;let n=0;while(n<60*900&&h.ph!=='earth'){const k=h.ph;h.fast=true;if(h.on)m.homeTick(D);else{for(let j=10;j>0&&h.ph===k;j--)m.move(D);if(h.ph==='away'&&m.rov().y>15e5)m.homeSpace()}n++}h.quiet=0;m.homeTick(D);m.S.on=true;const c=h.car,q=h.pairs[1];[c.e,c.n]=m.rpOut(q,-150,12);c.h=Math.atan2(q.s,q.c);c.v=250;m.HM.dn=m.HM.tm-20;m.S.yaw=c.h;m.S.pitch=-.05;m.mode2();return 1})()""")
        await g.wait_for_timeout(500);await g.screenshot(path='zh2.png')
        await g.wait_for_function("moonDebug.HM.car.air");await g.wait_for_timeout(600);await g.screenshot(path='zh3.png')
        await g.wait_for_function("!moonDebug.HM.car.air");await g.wait_for_timeout(300);print('down',await g.evaluate("[moonDebug.HM.fast,document.querySelector('#act').hidden,document.querySelector('#cap').textContent,moonDebug.HM.car.y,moonDebug.HM.car.v].join(' | ')"));await g.screenshot(path='zh5.png')
        # out over the back, home again, then the Moon rover still works
        await g.tap('#homeb');await g.wait_for_timeout(500);print('map',await g.evaluate("moonDebug.S.on+' '+moonDebug.HM.ph"));await b.close()
asyncio.run(main())
