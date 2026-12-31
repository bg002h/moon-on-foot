import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874);g.set_default_timeout(200000);await g.wait_for_function('document.getElementById("load").hidden')
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.CB.ok===2');await g.tap('#mode');await g.wait_for_timeout(300);await g.tap('#act')
        print(await g.evaluate("""(()=>{const m=moonDebug,G=m.GO,C=m.CB,o={};G.nodraw=true;for(let i=0;i<20*900&&!(G.ph==='moon'&&G.u>20);i++){m.RD.cur=null;const k=G.ph;if(k!=='count')m.HM.fast=true;m.goTick(1/20);if(C.hold)o.held=1;o[k]=(o[k]||0)+1/20}G.nodraw=false;const s=C.s;return JSON.stringify(o)+' '+JSON.stringify(s)})()"""))
        await g.wait_for_timeout(1500);await g.screenshot(path='zu0.png');await g.evaluate("moonDebug.cbGo()");await g.tap('#act');await g.wait_for_function("moonDebug.FL.on&&document.getElementById('load').hidden&&moonDebug.CAB.ok===2",timeout=150000);await g.wait_for_timeout(3000);print(await g.evaluate("[moonDebug.FL.ph,moonDebug.CB.ok,moonDebug.HM.ph,moonDebug.CAB.g.visible,moonDebug.PZ.f,document.querySelector('#ctl').style.width].join()"));await g.screenshot(path='zu1.png');await b.close()
asyncio.run(main())
