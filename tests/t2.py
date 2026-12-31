import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=1.5,has_touch=True,is_mobile=True);g=await c.new_page()
        g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('LOG',m.text[:300]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
        await g.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',lambda r:r.fulfill(path='node_modules/three/build/three.module.min.js',content_type='text/javascript'));await g.route('https://fonts.g*/**',lambda r:r.abort())
        await g.goto('http://localhost:8123/');await g.wait_for_function('window.moonDebug',timeout=120000);await g.wait_for_timeout(1500)
        cd=await c.new_cdp_session(g)
        async def T(t,pts): await cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':i} for i,(x,y) in enumerate(pts)]})
        await g.touchscreen.tap(260,300);await g.wait_for_timeout(1200);print('free pick',await g.inner_text('#pname'),'|',await g.inner_text('#psub'))
        await T('touchStart',[(300,420)]);await T('touchMove',[(200,420)]);await T('touchMove',[(120,430)]);await T('touchEnd',[]);await g.wait_for_timeout(1500);print('spun to',await g.evaluate('[moonDebug.G.la,moonDebug.G.lo]'))
        await g.click('#chips button:nth-child(2)');await g.wait_for_timeout(1500);await g.click('#land');await g.wait_for_function('moonDebug.S.on&&document.getElementById("load").hidden&&!moonDebug.S.drop',timeout=90000)
        s='[moonDebug.S.x,moonDebug.S.z,moonDebug.S.y-moonDebug.S.g,moonDebug.S.yaw].map(v=>+v.toFixed(2))';print('landed',await g.evaluate(s))
        await T('touchStart',[(90,740)]);await T('touchMove',[(90,690)]);await g.wait_for_timeout(15000);print('walked',await g.evaluate(s));await T('touchEnd',[])
        await T('touchStart',[(330,400)]);await T('touchMove',[(250,400)]);await T('touchEnd',[]);print('look',await g.evaluate(s))
        await g.evaluate('moonDebug.S.yaw+=Math.PI;moonDebug.S.pitch=-.5');await g.wait_for_timeout(2500);await g.screenshot(path='a.png')
        await g.click('#up');ys=[]
        for _ in range(6): await g.wait_for_timeout(700);ys.append(await g.evaluate('+(moonDebug.S.y-moonDebug.S.g).toFixed(2)'))
        print('jump',ys)
        await g.evaluate('(()=>{const m=moonDebug.U.uEM.value.elements;moonDebug.S.yaw=Math.atan2(m[12],-m[14]);moonDebug.S.pitch=Math.asin(m[13]/100)})()');await g.wait_for_timeout(2500);await g.screenshot(path='b.png')
        await g.click('#sunb');await g.fill('#sun','100');await g.evaluate('moonDebug.S.pitch=0;moonDebug.S.yaw=3');await g.wait_for_timeout(4000);await g.screenshot(path='c.png')
        await g.set_viewport_size({'width':874,'height':402});await g.evaluate('document.getElementById("sunb").click();moonDebug.setSun(163)');await g.wait_for_timeout(4000);await g.screenshot(path='l1.png')
        await g.click('#back');await g.wait_for_timeout(1500);await g.screenshot(path='l2.png');print('frame px',await g.evaluate('document.documentElement.scrollWidth'))
        await b.close()
asyncio.run(main())
