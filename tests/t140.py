# inside the command module: views, controls, pause and touch, in the order they really happen
import asyncio,sys
from t6 import *
ST="(()=>{const m=moonDebug,C=m.CB,G=m.GO;return [G.ph,'T'+G.T.toFixed(1),'f='+C.f,'hi='+C.hi.n,'hold='+C.hold,'latch='+C.latch,'fac='+C.fac,'q'+C.q.length,'yaw '+(m.S.yaw*57.3).toFixed(0)+' '+(m.S.pitch*57.3).toFixed(0),document.querySelector('#ctl').hidden?'':document.querySelector('#ctl').innerText.replace(/\\n/g,' / '),document.querySelector('#hold').textContent].join(' | ')})()"
async def main():
    async with async_playwright() as p:
        v='v' in sys.argv;b,g=await boot(p,*((402,874) if v else (874,402)));g.set_default_timeout(200000);await g.wait_for_function('document.getElementById("load").hidden')
        i=int(next((a[1:] for a in sys.argv if a[0]=='s'),0));
        if i:await g.evaluate(f"document.querySelectorAll('#chips button')[{i}].click()");await g.wait_for_timeout(300)
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.CB.ok===2');await g.wait_for_timeout(800);await g.tap('#mode');await g.wait_for_timeout(2500);await g.screenshot(path='zc0.png');print(await g.evaluate(ST))
        await g.evaluate("""(()=>{const m=moonDebug,G=m.GO,C=m.CB;window.until=(f,max=400,st=1/20)=>{G.nodraw=true;let n=0;while(n++<max/st&&!f()){m.RD.cur=null;m.goTick(st)}G.nodraw=false;return n*st};window.tapCtl=()=>{const h=C.latch;m.cbTouch();return h};return 1})()""")
        await g.tap('#act');await g.evaluate("until(()=>moonDebug.GO.T>5)");await g.wait_for_timeout(1500);await g.screenshot(path='zc1.png');print(await g.evaluate(ST))
        steps=int(next((a[1:] for a in sys.argv if a[0]=='n'),60));shots={int(x) for a in sys.argv if a[0]=='p' for x in a[1:].split(',')};last=None
        for k in range(steps):
            r=await g.evaluate("(()=>{const m=moonDebug,C=m.CB,t=until(()=>C.latch||m.GO.ph==='moon'&&m.GO.u>30,500);return [t.toFixed(1),C.latch].join()})()");s=await g.evaluate(ST);print(k,r,s)
            if k in shots:await g.wait_for_timeout(1800);await g.screenshot(path=f'zp{k}.png')
            if 'true' not in r:break
            T0=await g.evaluate("moonDebug.GO.T+(moonDebug.GO.ct||0)+moonDebug.GO.d")
            if k%7==3:await g.evaluate("until(()=>false,3)");T1=await g.evaluate("moonDebug.GO.T+(moonDebug.GO.ct||0)+moonDebug.GO.d");print('   time stands still:',abs(T1-T0)<1e-6)
            await g.evaluate("tapCtl()")
        await b.close()
asyncio.run(main())
