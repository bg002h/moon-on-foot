import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':402,'height':874},device_scale_factor=1,has_touch=True,is_mobile=True);g=await c.new_page()
        g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
        await g.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',lambda r:r.fulfill(path='node_modules/three/build/three.module.min.js',content_type='text/javascript'));await g.route('https://fonts.g*/**',lambda r:r.abort())
        await g.goto('http://localhost:8123/');await g.wait_for_selector('#load',state='hidden',timeout=120000)
        await g.click('#inrover');await g.wait_for_selector('#hud',state='visible',timeout=90000);await g.wait_for_timeout(2500);await g.click('#down');await g.wait_for_timeout(2500);print(await g.inner_text('#down'),await g.inner_text('#wpos'));await g.click('#back');await g.wait_for_timeout(500);await g.click('#land');await g.wait_for_selector('#hud',state='visible',timeout=90000);await g.wait_for_timeout(9000);print(await g.inner_text('#wname'),await g.inner_text('#wpos'));await g.click('#mode');await g.wait_for_timeout(1500);print(await g.inner_text('#mode'));await g.click('#mode');await g.click('#back');await g.wait_for_timeout(600)
        await g.click('#chips button:nth-child(2)');await g.click('#flyland');await g.wait_for_timeout(9000);print(await g.inner_text('#wname'),'|',await g.inner_text('#wpos'));await g.click('#act');await g.wait_for_timeout(700);print(await g.inner_text('#act'));await g.click('#back');await g.wait_for_timeout(600);print('map back',await g.is_visible('#map'));await b.close()
asyncio.run(main())
