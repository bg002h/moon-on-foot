import asyncio
from t6 import *
ST="(()=>{const m=moonDebug,v=m.rov(),q=s=>{const e=document.querySelector(s);return e.hidden?'-':e.textContent};return JSON.stringify({v:v&&+v.v.toFixed(0),vy:v&&+v.vy.toFixed(0),km:v&&+(v.y/1000).toFixed(1),far:!!v?.far,warp:v?.warp,act:q('#act'),name:q('#wname'),pos:q('#wpos'),hint:document.querySelector('#hint').style.opacity==='1'?q('#hint'):''})})()"
FF="""(e=>{const m=moonDebug;m.S.on=false;let n=0;while(n<4e5&&!e(m.rov())){m.move(1/60);n++;if(!document.getElementById('load').hidden)break}m.S.on=true;return n})"""
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,740);await g.evaluate("moonDebug.S.gov=false;moonDebug.S.alt=true;go(1,{rover:true}).then(()=>0)");await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=60000)
        L=lambda:g.wait_for_function('document.getElementById("load").hidden&&moonDebug.S.drive',timeout=60000)
        await g.evaluate("moonDebug.rov().held=true;1")
        for i in range(4): await g.evaluate(FF+"(v=>v.v>1400&&!v.fire&&v.air||v.far)");await L()
        await g.evaluate("moonDebug.rov().held=false;moonDebug.rov().burn=0;1");await g.wait_for_timeout(900);print('booster cut ',await g.evaluate(ST));await g.screenshot(path='o1.png')
        for i in range(9):
            await g.evaluate(FF+"(v=>v.far&&v.y>17500)");await L()
            if await g.evaluate("!!moonDebug.rov().far"): break
        await g.wait_for_timeout(900);print('high        ',await g.evaluate(ST));await g.click('#act');await g.wait_for_timeout(1500);print('skip tapped ',await g.evaluate(ST),flush=True)
        await g.evaluate(FF+"(v=>v.y>200000)");await g.wait_for_timeout(900);print('200 km      ',await g.evaluate(ST));await g.screenshot(path='o2.png');await g.click('#mode');await g.evaluate("moonDebug.rov().warp=1;moonDebug.S.pitch=-.3;1");await g.wait_for_timeout(1200);await g.screenshot(path='o3.png');await g.click('#mode')
        await g.evaluate("moonDebug.rov().warp=60;1");await g.evaluate(FF+"(v=>v.vy<0&&v.y<30000)");await g.wait_for_timeout(600);print('coming down ',await g.evaluate(ST),flush=True)
        for i in range(25):
            await g.evaluate(FF+"(v=>!v.air&&!v.far)");await L()
            if not await g.evaluate("!!moonDebug.rov().far||moonDebug.rov().leap>1"): break
        await g.wait_for_timeout(900);print('touched down',await g.evaluate(ST),await g.evaluate("[moonDebug.S.la.toFixed(1),moonDebug.S.lo.toFixed(1)].join()"));await g.screenshot(path='o4.png');await b.close()
asyncio.run(main())
