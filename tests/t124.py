import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874);g.set_default_timeout(200000);await g.wait_for_function('document.getElementById("load").hidden')
        await g.evaluate("document.querySelectorAll('#chips button')[5].click()");await g.wait_for_timeout(300);await g.tap('#golaunch');await g.wait_for_function("moonDebug.GO.ready&&moonDebug.RD.buf['Apollo 12 ^launch']");await g.tap('#act')
        for w in(14,8):
            await g.wait_for_timeout(w*1000);print(await g.evaluate("[moonDebug.GO.ph,moonDebug.GO.T.toFixed(1),((performance.now()-moonDebug.RD.cur.t0)/1000-10).toFixed(1),document.querySelector('#sub').innerText.replace(/\\n/g,' / ')].join(' | ')"));await g.screenshot(path=f'zs{w}.png')
        # leave, then the rover trip home must still find its airfield and pad
        await g.tap('#back');await g.wait_for_timeout(500);await g.evaluate("moonDebug.S.gov=false;go(1,{rover:true}).then(()=>0)");await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden&&moonDebug.RV.ok===2');await g.evaluate("moonDebug.homeGo('cap');1")
        print(await g.evaluate("""(()=>{const m=moonDebug,h=m.HM,D=1/60;h.quiet=1;let n=0;m.S.on=false;while(n<60*900&&h.ph!=='earth'){const k=h.ph;h.fast=true;if(h.on)m.homeTick(D);else{for(let j=10;j>0&&h.ph===k;j--)m.move(D);if(h.ph==='away'&&m.rov().y>15e5)m.homeSpace()}n++}h.quiet=0;m.homeTick(D);m.S.on=true;return h.ph+' world in '+(h.world.parent===h.sc)+' children '+h.world.children.length+' ramps '+h.pairs.length+' tower '+h.world.children.includes(m.GO.w)})()"""));await g.wait_for_timeout(1500);await g.screenshot(path='zs1.png')
        await g.tap('#back');await g.wait_for_timeout(400);await g.tap('#golaunch');await g.wait_for_function("moonDebug.GO.ready");await g.wait_for_timeout(1500);await g.screenshot(path='zs2.png');print('again',await g.evaluate("moonDebug.GO.ph"));await b.close()
asyncio.run(main())
