import asyncio,sys
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);g.on('console',lambda m:print('CON',m.text[:900]) if m.type in('error','warning') and 'useProgram' not in m.text else None);g.on('pageerror',lambda e:print('PAGEERR',str(e)[:400]))
        await g.evaluate("moonDebug.S.gov=false;moonDebug.S.chase=true;go(1,{rover:true}).then(()=>0)");await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=60000)
        try: await g.wait_for_function('moonDebug.RV.ok===2||moonDebug.RV.err',timeout=60000)
        except Exception as e: print('no load')
        print(await g.evaluate("[moonDebug.RV.ok,moonDebug.RV.err,moonDebug.rov().rv].join()"))
        await g.add_style_tag(content='#hud{opacity:0}')
        V=sys.argv[1:] or ['3.6,-.14','0.5,-.1','5.3,-.2']
        for i,v in enumerate(V):
            y,pt=v.split(',')[:2];await g.evaluate(f"moonDebug.setZoom?.(1.9);moonDebug.S.chase=true;moonDebug.S.yaw=moonDebug.rov().h+{y};moonDebug.S.pitch={pt};1");await g.wait_for_timeout(1500);await g.screenshot(path=f'rv{i}.png',timeout=90000)
        await g.evaluate("moonDebug.setZoom?.(1);moonDebug.S.chase=false;moonDebug.S.yaw=moonDebug.rov().h+.1;moonDebug.S.pitch=-.42;1");await g.wait_for_timeout(1500);await g.screenshot(path='rv9.png',timeout=90000);await b.close()
asyncio.run(main())
