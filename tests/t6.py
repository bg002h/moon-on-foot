import asyncio,sys
from playwright.async_api import async_playwright
PRE='''window.go=async(i,o={})=>{const m=moonDebug,s=m.SITES[i];await m.land(s.lat,s.lon,{name:s.name,site:s,...o});m.S.drop=0;document.getElementById("hint").style.opacity=0;return 1};
window.sim=(sec,f)=>{const m=moonDebug;for(let t=0;t<sec;t+=.04){if(f&&f(m)===false)break;m.step(.04)}m.mode2();return m.FL.ph}'''
async def boot(p,w=402,h=874):
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1.5,has_touch=True,is_mobile=True);g=await c.new_page()
    g.on('pageerror',lambda e:print('ERR',str(e)[:600]));g.on('console',lambda m:print('LOG',m.text[:900]) if m.type in('error','warning') and 'ERR_FAILED' not in m.text and 'stall' not in m.text else None)
    await g.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',lambda r:r.fulfill(path='node_modules/three/build/three.module.min.js',content_type='text/javascript'));await g.route('https://fonts.g*/**',lambda r:r.abort())
    await g.goto('http://localhost:8123/');await g.wait_for_function('window.moonDebug',timeout=120000);await g.wait_for_timeout(1200);await g.evaluate(PRE);return b,g
