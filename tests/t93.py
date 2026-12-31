import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,740);g.on('pageerror',lambda e:print('PAGEERR',str(e)[:300]))
        for k,h in(('hou',100),('cap',240),('cap',60)):
            await g.evaluate("moonDebug.S.on&&0;moonDebug.homeEnd();moonDebug.HM.gone=false;moonDebug.S.on=true;go(1,{rover:true}).then(()=>0)");await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=60000)
            await g.evaluate("k=>{moonDebug.homeGo(k);}",k);await g.wait_for_function('k=>moonDebug.HM.tex["e_"+k+".png"]?.ok',arg=k,timeout=30000);print(k,h,await g.evaluate("""([k,hd])=>{const m=moonDebug,h=m.HM,D=1/30;m.homeGo(k);m.S.on=false;h.quiet=1;let n=0;while(n<60*400&&h.ph!=='earth'){h.fast=true;if(h.on)m.homeTick(D);else{m.move(D);if(h.ph==='away'&&m.rov().y>15e5)m.homeSpace()}n++}const c=h.car;c.e=k==='hou'?0:600*Math.sin(hd/57.3);c.n=k==='hou'?0:600*Math.cos(hd/57.3);c.h=hd/57.3;h.box=[];n=0;m.stick.y=-1;while(n<30*900&&!(h.say&&/Water/.test(h.say[0]))){m.homeTick(D);c.h=hd/57.3;n++}m.stick.y=0;m.S.chase=true;m.S.yaw=c.h;m.S.pitch=-.35;h.quiet=0;m.homeTick(D);m.S.on=true;return 'shore at '+(Math.hypot(c.e,c.n)/1000).toFixed(1)+' km '+(h.say||['none'])[0]}""",[k,h]));await g.wait_for_timeout(900);await g.screenshot(path=f'z{k}{h}.png',timeout=90000)
        await b.close()
asyncio.run(main())
