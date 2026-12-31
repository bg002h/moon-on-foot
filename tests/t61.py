import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874);c=await g.context.new_cdp_session(g)
        T=lambda ty,pts:c.send('Input.dispatchTouchEvent',{'type':ty,'touchPoints':[{'x':x,'y':y,'id':i} for i,(x,y) in enumerate(pts)]})
        ST="(()=>{const m=moonDebug;return JSON.stringify({f:m.CT.facing,hold:m.CT.hold,yaw:+(m.S.yaw*57.3).toFixed(0),alt:Math.round(m.FL.agl),t:document.querySelector('#wname').textContent})})()"
        for name in('resting thumb','swipe'):
            await g.evaluate("moonDebug.CT.pz=true;go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000)
            await g.wait_for_function('moonDebug.CT.facing',timeout=30000);await T('touchStart',[(300,480)]);await T('touchMove',[(304,482)] if name!='swipe' else [(260,470)]);
            if name=='swipe': await T('touchMove',[(200,470)])
            for i in range(3): await g.wait_for_timeout(350);print(name,await g.evaluate(ST),flush=True)
            await T('touchEnd',[]);
            if name!='swipe': await g.screenshot(path='l3.png')
            await g.evaluate("moonDebug.leaveFlight&&moonDebug.leaveFlight();1")
        await b.close()
asyncio.run(main())
