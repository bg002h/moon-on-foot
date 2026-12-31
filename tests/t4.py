import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=1.5,has_touch=True,is_mobile=True);g=await c.new_page()
        g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('LOG',m.text[:300]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
        await g.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',lambda r:r.fulfill(path='node_modules/three/build/three.module.min.js',content_type='text/javascript'));await g.route('https://fonts.g*/**',lambda r:r.abort())
        await g.goto('http://localhost:8123/');await g.wait_for_function('document.getElementById("load").hidden',timeout=120000);await g.wait_for_timeout(1500)
        cd=await c.new_cdp_session(g)
        async def T(t,pts): await cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':i} for i,(x,y) in enumerate(pts)]})
        await g.set_viewport_size({'width':874,'height':402});await g.wait_for_timeout(1500);await g.screenshot(path='l2.png');print('frame px',await g.evaluate('document.documentElement.scrollWidth'))
        await b.close()
asyncio.run(main())
