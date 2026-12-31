import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=1.5,has_touch=True,is_mobile=True);g=await c.new_page()
        g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('LOG',m.text[:300]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
        await g.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',lambda r:r.fulfill(path='node_modules/three/build/three.module.min.js',content_type='text/javascript'));await g.route('https://fonts.g*/**',lambda r:r.abort())
        await g.goto('http://localhost:8123/');await g.wait_for_function('window.moonDebug',timeout=120000);await g.wait_for_timeout(1500);await g.screenshot(path='a.png')
        n=await g.locator('#chips button').count()
        for i in range(n):
            await g.evaluate(f'document.querySelectorAll("#chips button")[{i}].click()');print(await g.inner_text('#pname'),'|',await g.inner_text('#plist'))
        await g.evaluate('document.querySelectorAll("#chips button")[1].click()');await g.click('#land');await g.wait_for_function('moonDebug.S.on&&document.getElementById("load").hidden&&!moonDebug.S.drop',timeout=90000);await g.wait_for_timeout(1500)
        await g.screenshot(path='b.png');print('goal',await g.inner_text('#goal'),await g.inner_text('#items'))
        await g.click('#items');await g.wait_for_timeout(500);await g.screenshot(path='c.png')
        await g.locator('#rows .go',has_text='Magnetometer').click();await g.wait_for_timeout(1500);print('goal',await g.inner_text('#goal'),'sheet hidden',await g.is_hidden('#sheet2'))
        near='''(k,d)=>{const m=moonDebug,q=m.gear().find(g=>g.t===k),S=m.S;S.x=q.x+d;S.z=q.z+1;S.y=m.height(S.x,S.z)+1.7;S.yaw=-1.4;S.pitch=-.2;S.vx=S.vz=0}'''
        await g.evaluate(f'({near})("lsm",3)');await g.wait_for_timeout(3000);print('cap',await g.inner_text('#cap'),'| goal',await g.inner_text('#goal'),'|',await g.inner_text('#items'));await g.screenshot(path='d.png')
        await g.click('#radar');await g.click('#radar');await g.wait_for_timeout(800)
        await g.set_viewport_size({'width':874,'height':402});await g.wait_for_timeout(2500);await g.screenshot(path='l1.png');await g.click('#items');await g.wait_for_timeout(500);await g.screenshot(path='l2.png')
        await g.locator('#rows .ck').nth(3).click();print('manual',await g.inner_text('#lprog'));await g.click('#lclose')
        await g.reload();await g.wait_for_function('window.moonDebug',timeout=120000);await g.evaluate('document.querySelectorAll("#chips button")[1].click()');print('after reload',await g.inner_text('#plist'))
        await g.evaluate('document.querySelectorAll("#chips button")[6].click()');await g.click('#land');await g.wait_for_function('moonDebug.S.on&&!moonDebug.S.drop',timeout=90000);await g.wait_for_timeout(1500);print('tycho',await g.inner_text('#goal'))
        print('overflow',await g.evaluate('document.documentElement.scrollWidth-innerWidth'));await b.close()
asyncio.run(main())
