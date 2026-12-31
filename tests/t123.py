import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874);g.set_default_timeout(200000);await g.wait_for_function('document.getElementById("load").hidden');await g.screenshot(path='zr0.png')
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready');await g.wait_for_timeout(2000);await g.screenshot(path='zr1.png');await g.wait_for_function("moonDebug.RD.buf['Apollo 17 ^launch']",timeout=20000)
        await g.tap('#act');await g.wait_for_timeout(9000);t="(()=>{const G=moonDebug.GO,R=moonDebug.RD;return [G.ph,G.T.toFixed(1),R.cur?((performance.now()-R.cur.t0)/1000-10).toFixed(1):'-',!!R.src,document.querySelector('#sub').innerText.replace(/\\n/g,' / ')].join(' | ')})()"
        print(await g.evaluate(t));await g.wait_for_timeout(8000);print(await g.evaluate(t));await g.screenshot(path='zr2.png')
        await g.tap('#mode');await g.wait_for_timeout(1500);print('view',await g.evaluate("moonDebug.GO.view+' '+document.querySelector('#mode').textContent"));await g.screenshot(path='zr3.png')
        await g.tap('#act');await g.wait_for_timeout(2500);print('fast',await g.evaluate(t),await g.inner_text('#act'))
        await g.tap('#back');await g.wait_for_timeout(600);print('map',await g.evaluate("[moonDebug.S.on,moonDebug.HM.ph,moonDebug.GO.on,document.querySelector('#map').hidden,document.querySelector('#sub').hidden,document.querySelector('#golaunch').hidden,document.querySelector('#hg').hidden].join()"))
        # a site nobody flew to, straight through to the landing
        await g.evaluate("document.querySelectorAll('#chips button')[6].click()");await g.wait_for_timeout(300);await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready');await g.wait_for_timeout(500);print('crew',await g.inner_text('#hg'))
        await g.tap('#act');await g.evaluate("(()=>{const m=moonDebug,G=m.GO;G.nodraw=true;for(let i=0;i<30*700&&G.ph!=='moon';i++)m.goTick(1/30);G.nodraw=false;return 1})()");await g.wait_for_timeout(1500);print(await g.evaluate("moonDebug.GO.ph"));await g.screenshot(path='zr4.png');await g.tap('#act')
        await g.wait_for_function("moonDebug.FL.on&&document.getElementById('load').hidden",timeout=120000);await g.wait_for_timeout(2500);print('landing',await g.evaluate("[moonDebug.FL.ph,moonDebug.HM.ph,moonDebug.HM.on,moonDebug.S.on,document.querySelector('#sub').className].join()"));await g.screenshot(path='zr5.png');await b.close()
asyncio.run(main())
