import asyncio
from t6 import *
ST="(()=>{const m=moonDebug;return JSON.stringify({waiting:!!m.CT.latch,moved:+m.CW.e.length().toFixed(2),yaw:+(m.S.yaw*57.3).toFixed(0),pitch:+(m.S.pitch*57.3).toFixed(0),at:(m.ctlAt()||[]).map(Math.round),f:m.CT.f})})()"
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,740);c=await g.context.new_cdp_session(g)
        T=lambda t,x=None,y=None:c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[] if x is None else [{'x':x,'y':y,'id':1}]})
        async def tap(x,y): await T('touchStart',x,y);await g.wait_for_timeout(80);await T('touchMove',x+4,y+3);await T('touchEnd');await g.wait_for_timeout(700)
        async def walk(dx,dy,ms): await T('touchStart',80,600);await T('touchMove',80+dx,600+dy);await g.wait_for_timeout(ms);await T('touchEnd');await g.wait_for_timeout(600)
        async def swipe(dx,dy):
            await T('touchStart',300,420)
            for i in range(1,9): await T('touchMove',300+dx*i/8,420+dy*i/8);await g.wait_for_timeout(40)
            await T('touchEnd');await g.wait_for_timeout(500)
        S=lambda:g.evaluate(ST)
        async def start():
            await g.evaluate("moonDebug.leaveFlight?.();go(0,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2&&moonDebug.CW.ok===2',timeout=90000);await g.wait_for_function('moonDebug.CT.latch',timeout=150000);await g.wait_for_timeout(1500)
        async def go_(name,*mv):
            await start()
            for m in mv: await m
            s=await S();a=await g.evaluate('moonDebug.ctlAt()');await g.screenshot(path=f'x{name[:4]}.png')
            if a and 0<a[0]<402 and 0<a[1]<740: await tap(a[0],a[1]);print(name,s,'-> released' if not await g.evaluate('!!moonDebug.CT.latch') else '-> STUCK',flush=True)
            else: print(name,s,'control is off the screen',flush=True)
        k=__import__('sys').argv[1]
        if k=='1': await go_('walked',walk(0,-45,3500))
        if k=='2': await go_('swiped',swipe(-60,50))
        if k=='3': await go_('both',walk(40,20,3500),swipe(50,-40))
        if k=='4': await start();await walk(0,45,2500);await g.click('#hold',force=True);await g.wait_for_timeout(500);print('Resume after moving ->','released' if not await g.evaluate('!!moonDebug.CT.latch') else 'STUCK',await S())
        await b.close()
asyncio.run(main())
