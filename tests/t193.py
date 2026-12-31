import asyncio,sys,time
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);g.set_default_timeout(90000);errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:400]));g.on('console',lambda c:errs.append(c.text[:500]) if 'ERROR' in c.text else None)
        await g.wait_for_function('document.getElementById("load").hidden');await g.evaluate("document.querySelectorAll('#chips button')[0].click()")
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2&&moonDebug.CB.ok===2');await g.wait_for_timeout(500);await g.tap('#up');await g.wait_for_timeout(800);await g.tap('#act');t0=time.time();last='';shot=0
        while time.time()-t0<240:
            s=await g.evaluate("(()=>{const G=moonDebug.GO;return [G.ph,moonDebug.HM.fast,+(G.u||0).toFixed(1),(document.getElementById('sub').hidden?'':document.getElementById('sub').innerText.replace(/\\n/g,' / '))]})()")
            if s[0]!=last: print(round(time.time()-t0,1),s,flush=True);last=s[0]
            if s[3] and s[3]!=shot: print('   radio',s[0],s[3]);shot=s[3]
            if not s[1] and s[0]!='spl' and s[2]>.6: await g.tap('#act')
            if s[0]=='hom' and s[2]>6 and not getattr(main,'o',0):
                main.o=1;await g.tap('#mode');await g.wait_for_timeout(900);await g.tap('#up');await g.wait_for_timeout(2500);await g.screenshot(path='zv0.png');print('scope',await g.evaluate("[moonDebug.OP.k,document.getElementById('cap').textContent]"));await g.tap('#mode');await g.wait_for_timeout(2500);await g.tap('#mode');await g.wait_for_timeout(500)
            if s[0]=='spl' and s[2]>12: break
            await g.wait_for_timeout(150)
        await g.wait_for_timeout(500);await g.screenshot(path='zv1.png');await g.tap('#act');await g.wait_for_timeout(700);await g.screenshot(path='zv2.png')
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready');await g.wait_for_timeout(1500);await g.screenshot(path='zv3.png');await g.evaluate("(()=>{const m=moonDebug;m.goLaunch();m.goNext('coast');m.GO.ct=9000;m.GO.dE=3e7;m.GO.dM=3.5e8;m.GO.view='chase';return 1})()");await g.wait_for_timeout(1500);await g.screenshot(path='zv4.png')
        await g.tap('#back');await g.wait_for_timeout(500);await g.tap('#inrover');await g.wait_for_function('moonDebug.S.drive',timeout=90000);await g.wait_for_timeout(1500);await g.evaluate("(()=>{const m=moonDebug;m.homeGo('hou');m.homeSpace();m.HM.plan&&(m.HM.ph='entry');m.HM.e=m.HP.airStart(m.HM.plan.air.v,m.HM.plan.air.ga);for(let i=0;i<1500;i++)m.HP.airStep(m.HM.e);m.HM.dep=1;m.HM.sh.visible=true;return 1})()");await g.wait_for_timeout(1800);await g.screenshot(path='zv5.png');print(errs);await b.close()
asyncio.run(main())
