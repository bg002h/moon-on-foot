import asyncio
from t6 import *
ST="(()=>{const m=moonDebug;return JSON.stringify({hold:!!m.CT.hold,latch:!!m.CT.latch,stop:!!m.FL.stop,turned:!!m.CT.facing,yaw:+(m.S.yaw*57.3).toFixed(0),vz:+(m.FL.vz||0).toFixed(1),f:m.CT.f,ring:m.CT.hi.n,up:document.querySelector('#up').className,dn:document.querySelector('#down').className,name:document.querySelector('#wname').textContent})})()"
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874);await g.evaluate("go(0,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000)
        await g.wait_for_function('moonDebug.CT.latch',timeout=90000);await g.click('#hold',force=True);await g.wait_for_timeout(500);await g.click('#act',force=True);await g.wait_for_function('moonDebug.CT.latch',timeout=90000);print('waiting for Resume',await g.evaluate(ST))
        async def press(id,name,n=10):
            x=await g.locator('#'+id).bounding_box();await g.mouse.move(x['x']+20,x['y']+20);await g.mouse.down();H=[]
            for i in range(n): await g.wait_for_timeout(200);H.append(await g.evaluate(ST))
            await g.screenshot(path=f'u{id}.png');await g.mouse.up();await g.wait_for_timeout(1500);e=await g.evaluate(ST);print(name,'| paused in',sum('"hold":true' in q or '"stop":true' in q for q in H),'turned in',sum('"turned":true' in q for q in H),'lit in',sum('lit' in q for q in H),'of',n,'|',H[-1],'| after release',e,flush=True)
        await press('up','SLOWER while paused by Fly by hand');await press('up','SLOWER in flight');await press('down','FASTER in flight')
        await g.click('#hold',force=True);await g.wait_for_timeout(300);print('manual pause',await g.evaluate(ST));await press('up','SLOWER during manual pause');await b.close()
asyncio.run(main())
