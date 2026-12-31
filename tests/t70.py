import asyncio
from t6 import *
ST="(()=>{const m=moonDebug;return JSON.stringify({hold:!!m.CT.hold,latch:!!m.CT.latch,f:m.CT.f,t:+(m.FL.t||0).toFixed(1),cd:+m.CT.cd.toFixed(1),yaw:+(m.S.yaw*57.3).toFixed(0),key:m.CT.s['k:PRO'],q:m.CT.q.length})})()"
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874);c=await g.context.new_cdp_session(g)
        async def tap(x,y):
            await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y,'id':1}]});await c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
        W=lambda e,t=200000:g.wait_for_function(e,timeout=t)
        async def at(): return await g.evaluate('moonDebug.ctlAt()')
        await g.evaluate("go(0,{descend:true}).then(()=>0)");await W('moonDebug.CAB.ok===2');await W('moonDebug.CT.latch')
        a=await at();print('PRO at',[round(v) for v in a],await g.evaluate(ST));await g.screenshot(path='v1.png')
        await tap(60,420);await g.wait_for_timeout(700);print(' tapped elsewhere  ',await g.evaluate(ST))
        await tap(a[0],a[1]);await g.wait_for_timeout(700);print(' touched the keypad',await g.evaluate(ST),flush=True)
        await g.wait_for_timeout(1500);await g.click('#act',force=True);await W('moonDebug.CT.latch');a=await at();print('MODE at',[round(v) for v in a]);await g.screenshot(path='v2.png');await tap(a[0]+14,a[1]-10);await g.wait_for_timeout(700);print(' touched the switch',await g.evaluate(ST),flush=True)
        await g.click('#act',force=True);await W('moonDebug.CT.latch');x=await g.locator('#ctl').bounding_box();await tap(x['x']+50,x['y']+60);await g.wait_for_timeout(700);print(' touched the box   ',await g.evaluate(ST),flush=True)
        await g.evaluate("sim(300,m=>m.FL.ph==='desc'?undefined:false);1");await W('moonDebug.CT.latch');await g.click('#hold',force=True)
        await g.evaluate("moonDebug.doAct();moonDebug.board(moonDebug.gear().find(g=>g.k==='own:lm'));1");await W('moonDebug.CT.latch');await g.click('#act',force=True)
        await W("moonDebug.CT.f==='masterArm'&&moonDebug.CT.facing&&!moonDebug.CT.far");a=await at();await tap(a[0],a[1]);await g.wait_for_timeout(500);print('LAUNCH touched the first switch early',await g.evaluate(ST));await W('!moonDebug.CT.hold');print(' set finished by itself',await g.evaluate(ST),await g.evaluate('[moonDebug.CT.s.masterArm,moonDebug.CT.s.engArm].join()'));await W('moonDebug.CT.latch');a=await at();print('LAST KEY at',[round(v) for v in a]);await tap(a[0],a[1]);await W("moonDebug.FL.ph==='ascent'");print(' lifted off');await b.close()
asyncio.run(main())
