import asyncio,sys
from t6 import *
KEY=sys.argv[1];W,H=(874,402) if len(sys.argv)>2 and sys.argv[2]=='l' else (402,740)
FF="(e=>{const m=moonDebug,D=1/60;m.S.on=false;let n=0;while(n<60*300&&!e(m)){if(m.HM.on)break;m.move(D);n++}m.S.on=true;return n})"
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,W,H);g.on('console',lambda m:print('CON',m.text[:700]) if m.type in('error','warning') and 'useProgram' not in m.text else None);g.on('pageerror',lambda e:print('PAGEERR',str(e)[:500]))
        await g.evaluate("moonDebug.S.gov=false;go(1,{rover:true}).then(()=>0)");await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=60000);await g.wait_for_timeout(700)
        await g.click('#homeb');await g.wait_for_timeout(500);await g.screenshot(path=f'z0.png');await g.click('#h'+KEY);await g.wait_for_timeout(600)
        await g.evaluate(FF+"(m=>m.HM.ph==='up'&&m.rov().y>4000)");await g.wait_for_timeout(700);await g.screenshot(path='z1.png')
        await g.evaluate(FF+"(m=>m.HM.ph==='tei'&&m.rov().v>2100)");await g.wait_for_timeout(700);await g.screenshot(path='z2.png')
        await g.evaluate(FF+"(m=>m.HM.ph==='away'&&m.rov().y>1499e3)");await g.wait_for_function('moonDebug.HM.on',timeout=30000);await g.wait_for_timeout(300);await g.evaluate("(()=>{const m=moonDebug,d=m.HM;m.S.on=false;d.quiet=1;while(d.t0<4.5)m.homeTick(1/30);d.quiet=0;m.homeTick(1/60);m.S.on=true})()");await g.wait_for_timeout(500);await g.screenshot(path='z3.png')
        async def till(e,n=60*400,dt='1/30'): return await g.evaluate("(e=>{const m=moonDebug,o=m.S.on;m.S.on=false;let n=0;const d=m.HM;d.quiet=1;while(n<%d&&!e(d)){m.homeTick(%s);n++}d.quiet=0;m.homeTick(1/60);m.S.on=true;return n})(%s)"%(n,dt,e))
        ST="(()=>{const h=moonDebug.HM;return JSON.stringify({ph:h.ph,e:h.e&&{h:Math.round(h.e.h),v:Math.round(h.e.v),g:+h.e.g.toFixed(1),q:Math.round(h.e.q)},dE:h.dE&&Math.round(h.dE/1e6),t:h.s&&(h.s.t/86400).toFixed(2),cap:document.querySelector('#cap').textContent,hg:document.querySelector('#hg').innerText.replace(/\\n/g,' ')})})()"
        async def shot(n): await g.wait_for_timeout(700);await g.screenshot(path=n,timeout=120000);print(n,await g.evaluate(ST),flush=True)
        await till("h=>h.dE<2.2e8");await shot('z4.png')
        await till("h=>h.dE<1.5e7",dt='1/30');await shot('z5.png')
        await till("h=>h.ph==='entry'&&h.e.q>75");await shot('z6.png')
        await till("h=>h.ph==='entry'&&h.e.h<45000&&h.e.v<4500");await shot('z7.png')
        await till("h=>h.ph==='chute'&&h.e.h<5000");await shot('z8.png')
        await till("h=>h.ph==='chute'&&h.e.h<1500");await shot('z9.png')
        await till("h=>h.ph==='chute'&&h.e.h<25");await shot('z10.png')
        await till("h=>h.ph==='earth'");await g.wait_for_timeout(600);await till("h=>h.tm>h.dn+6");await shot('z11.png')
        await g.evaluate("moonDebug.S.yaw=moonDebug.HM.car.h=150/57.3;moonDebug.HM.car.v=30;1");await shot('z12.png');await b.close()
asyncio.run(main())
