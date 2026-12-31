import asyncio
from t6 import *
# like a phone: cabin pictures arrive slowly, nothing in the test waits for them, and Resume is a real tap
ST="(()=>{const m=moonDebug,F=m.FL,r=m.RD.cur;return JSON.stringify({ph:F.ph,cab:m.CAB.ok,name:document.querySelector('#wname').textContent,btn:document.querySelector('#hold').hidden?'-':document.querySelector('#hold').textContent,agl:+(F.agl||0).toFixed(0),t:+(F.t||0).toFixed(1),cd:+m.CT.cd.toFixed(1),face:!!m.CT.facing,f:m.CT.f,say:document.querySelector('#sub').hidden?'':document.querySelector('#sub').textContent.slice(0,50)})})()"
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874)
        async def slow(r): await asyncio.sleep(14);await r.continue_()
        await g.route('**/data/c_f.jpg',slow)
        await g.evaluate("go(0,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.FL.on');await g.wait_for_timeout(900);print('loading ',await g.evaluate(ST),flush=True);await g.screenshot(path='q0.png');await g.wait_for_timeout(2500);print('loading ',await g.evaluate(ST),flush=True)
        async def pause(name):
            await g.wait_for_function('moonDebug.CT.hold',timeout=200000);print(name,'stops  ',await g.evaluate(ST),flush=True)
            await g.wait_for_function('moonDebug.CT.latch',timeout=200000);a=await g.evaluate(ST);await g.wait_for_timeout(2500);c=await g.evaluate(ST);print(name,'waiting',c,'STILL' if a==c else 'CHANGED from '+a,flush=True);await g.screenshot(path=f'q{name}.png')
            await g.click('#hold',force=True);await g.wait_for_timeout(1500);print(name,'resumed',await g.evaluate(ST),'yaw',await g.evaluate('(moonDebug.S.yaw*57.3).toFixed(0)'),flush=True)
        await pause('PRO')
        await g.click('#act',force=True);await pause('HAND');await g.click('#act',force=True);await pause('AUTO')
        await g.evaluate("sim(300,m=>m.FL.ph==='desc'?undefined:false);1");await pause('LANDED')
        await g.evaluate("moonDebug.doAct();moonDebug.board(moonDebug.gear().find(g=>g.k==='own:lm'));1");await pause('BOARD');await g.click('#act',force=True);await pause('SWITCHES');await pause('LAUNCHPRO');await g.wait_for_function("moonDebug.FL.ph==='ascent'",timeout=200000);print('lifted off',await g.evaluate(ST));await b.close()
asyncio.run(main())
