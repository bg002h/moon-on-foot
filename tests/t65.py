import asyncio
from t6 import *
ST="(()=>{const m=moonDebug;return JSON.stringify({hold:!!m.CT.hold,facing:!!m.CT.facing,yaw:+(m.S.yaw*57.3).toFixed(1),down:+(-m.FL.vy||0).toFixed(1),vz:+(m.FL.vz||0).toFixed(1),rod:m.CT.rod,f:m.CT.f,ring:m.CT.hi.n,up:document.querySelector('#up').className,dn:document.querySelector('#down').className,name:document.querySelector('#wname').textContent})})()"
async def main():
    async with async_playwright() as p:
        for(w,h)in((402,874),(874,402)):
            b,g=await boot(p,w,h);await g.evaluate("go(0,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);await g.wait_for_timeout(500)
            await g.wait_for_function('moonDebug.CT.hold',timeout=30000);await g.wait_for_function('!moonDebug.CT.hold',timeout=60000)
            await g.click('#act');await g.wait_for_timeout(400);print('tapped Fly by hand',await g.evaluate(ST));await g.wait_for_function('!moonDebug.CT.hold',timeout=60000);print('mine',await g.evaluate(ST))
            for id in('up','down'):
                x=await g.locator('#'+id).bounding_box();await g.mouse.move(x['x']+20,x['y']+20);await g.mouse.down()
                H=[]
                for i in range(8): await g.wait_for_timeout(150);H.append(await g.evaluate(ST))
                await g.screenshot(path=f'r{w}{id}.png');await g.mouse.up();print(id,'ever held/turned:',any('"hold":true' in q or '"facing":true' in q for q in H),'lit frames',sum('lit' in q for q in H),'of 8;',H[0],H[-1],flush=True)
            await b.close()
asyncio.run(main())
