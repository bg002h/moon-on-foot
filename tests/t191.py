# real taps: pad -> skip to trip home -> fly home from the left seat, touching or resuming at each stop
import asyncio,sys,time
from t6 import *
async def main():
    async with async_playwright() as p:
        w,h=(402,874) if 'v' in sys.argv else (874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(250000);errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:400]))
        await g.wait_for_function('document.getElementById("load").hidden');await g.evaluate("document.querySelectorAll('#chips button')[2].click()")
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2&&moonDebug.CB.ok===2');await g.wait_for_timeout(500);await g.screenshot(path='zq0.png');await g.tap('#up');await g.wait_for_timeout(1200)
        await g.tap('#mode');await g.wait_for_timeout(1200);await g.screenshot(path='zq1.png');await g.tap('#act');t0=time.time();last='';n=2;stops=0;i=0
        while time.time()-t0<float(sys.argv[1]):
            s=await g.evaluate("(()=>{const m=moonDebug,G=m.GO,C=m.CB;return [G.ph,m.cbHeld(),C.f||'',C.txt?C.txt[0]:'',+(G.u||0).toFixed(1),document.getElementById('hold').textContent,document.getElementById('act').hidden?'':document.getElementById('act').textContent,C.latch]})()")
            if s[0]!=last:
                print(round(time.time()-t0,1),s,flush=True);last=s[0];await g.wait_for_timeout(900);await g.screenshot(path=f'zq{chr(97+i)}.png');i+=1
            if s[1] and s[7]:
                stops+=1;print('  stop',round(time.time()-t0,1),s[0],s[3],flush=True)
                if stops in(3,8,13,20): await g.wait_for_timeout(700);await g.screenshot(path=f'zs{stops}.png')
                await g.tap('#hold');await g.wait_for_timeout(250)
            if s[0]=='spl' and s[4]>30: break
            await g.wait_for_timeout(200)
        await g.screenshot(path='zq9.png');print('end',await g.evaluate("[moonDebug.GO.ph,moonDebug.GO.u]"),'stops',stops,errs);await g.tap('#mode');await g.wait_for_timeout(1500);await g.screenshot(path='zq8.png');await g.tap('#act');await g.wait_for_timeout(800);await g.screenshot(path='zq7.png');print(await g.evaluate("[moonDebug.HM.ph,moonDebug.GO.on,document.querySelector('#map').hidden]"),errs);await b.close()
asyncio.run(main())
