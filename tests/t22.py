import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        ready="document.getElementById('load').hidden&&moonDebug.S.on"
        async def tele(chip): await g.click('#back');await g.wait_for_timeout(500);t=await g.inner_text('#trip');await g.click(f'#chips button:nth-child({chip})');await g.wait_for_timeout(300);await g.click('#land');await g.wait_for_function(ready,timeout=90000);await g.wait_for_timeout(1200);return t
        st="[moonDebug.S.name,moonDebug.riding(),moonDebug.FL.on&&moonDebug.FL.ph,moonDebug.rovs().map(r=>r.q.n).join('+'),+(moonDebug.S.y-moonDebug.S.g).toFixed(1)].join(' | ')"
        # on foot
        await g.click('#chips button:nth-child(2)');await g.click('#land');await g.wait_for_function(ready,timeout=90000);await g.wait_for_timeout(4500)
        await g.click('#back');await g.wait_for_timeout(700);await g.screenshot(path='a1.png');print('btns',await g.inner_text('#land'),await g.is_visible('#inrover'));await g.click('#goback');await g.wait_for_timeout(500);print('back',await g.evaluate(st))
        print(await tele(3),'=>',await g.evaluate(st))
        # loaner to Hadley (which has its own rover), then real one to Tycho
        await g.click('#back');await g.click('#inrover');await g.wait_for_function(ready+"&&moonDebug.S.drive",timeout=90000);await g.wait_for_timeout(800);await g.click('#mode')
        print(await tele(2),'=>',await g.evaluate(st));await g.screenshot(path='a2.png')
        await g.click('#act');await g.evaluate("(()=>{const m=moonDebug,q=m.gear().find(g=>g.k==='Apollo 15:lrv');m.S.x=q.x+1;m.S.z=q.z+2.6;m.S.y=m.height(m.S.x,m.S.z)+1.7})()");await g.wait_for_timeout(2000);await g.click('#act');await g.wait_for_timeout(600);print('now in',await g.evaluate("moonDebug.rov().q.n"))
        await g.click('#back');await g.wait_for_timeout(400);print(await g.inner_text('#trip'));await g.screenshot(path='a3.png');await g.click('#goback')
        print(await tele(7),'=>',await g.evaluate(st));await g.screenshot(path='a4.png');await g.click('#act');await g.wait_for_timeout(1500);print('cap',await g.inner_text('#cap'))
        # own free point on foot -> craft: landing in progress
        await g.click('#back');await g.click('#chips button:nth-child(4)');await g.click('#flyland');await g.wait_for_function(ready+"&&moonDebug.FL.on",timeout=90000);await g.evaluate("sim(70);1");x="[moonDebug.FL.ph,Math.round(moonDebug.FL.agl||0),moonDebug.FL.o&&Math.round(Math.hypot(...moonDebug.FL.o.v)),Math.round(moonDebug.FL.fuel||0)].join()"
        print('desc before',await g.evaluate(x));print(await tele(9),'=>',await g.evaluate(st),await g.evaluate(x));print('then',await g.evaluate("sim(200,m=>m.FL.ph==='desc'?undefined:false)"),await g.evaluate('moonDebug.FL.why||""'))
        print(await tele(12),'landed =>',await g.evaluate(st))
        await g.click('#act');await g.wait_for_timeout(1500);await g.click('#act');await g.wait_for_timeout(800);print('boarded',await g.evaluate(st));print(await tele(5),'pad =>',await g.evaluate(st))
        await g.click('#act');await g.evaluate("sim(60);1");o="[moonDebug.FL.ph,Math.round((Math.hypot(...moonDebug.FL.o.r)-1737400)/100)/10,Math.round(Math.hypot(...moonDebug.FL.o.v)),Math.round(moonDebug.FL.rng/100)/10].join()"
        print('ascent before',await g.evaluate(o));print(await tele(8),'=>',await g.evaluate(o))
        await g.evaluate("moonDebug.FL.warp=10;sim(80,m=>m.FL.ph==='ascent'?undefined:false);1");await g.wait_for_timeout(1500);print('orbit',await g.evaluate(o),await g.evaluate('moonDebug.FL.why||""'));print(await tele(1),'=>',await g.evaluate(o));await g.screenshot(path='l1.png')
        await g.evaluate("moonDebug.doAct();sim(120,m=>m.FL.ph==='coast'?undefined:false);moonDebug.doAct();sim(90,m=>m.FL.ph==='burn'?undefined:false);moonDebug.doAct();sim(120,m=>m.FL.ph==='chase'?undefined:false);moonDebug.doAct();sim(400,m=>m.FL.ph==='brake'?undefined:false);1");await g.wait_for_timeout(1000);print('rendezvous',await g.evaluate(o))
        dg="[moonDebug.dockGeo(moonDebug.csmNow()).rng,moonDebug.dockGeo(moonDebug.csmNow()).lat].map(v=>+v.toFixed(2)).join()"
        print('dock before',await g.evaluate(dg));print(await tele(3),'=>',await g.evaluate(o),await g.evaluate(dg));await g.screenshot(path='l2.png')
        await b.close()
asyncio.run(main())
