import asyncio,sys
from t6 import *
from t170 import SET
Q="(()=>{const m=moonDebug,$=i=>document.getElementById(i),t=i=>$(i).hidden?'-':$(i).textContent;return [m.GO.ph,m.FL.on,m.FL.ph,'k',m.OP.k,'can',m.aoCan(),'e',m.CW.e.toArray().map(v=>+v.toFixed(2)),m.S.yaw.toFixed(2),t('act'),t('up'),t('down'),t('mode'),t('hold'),$('cap').hidden?'':$('cap').textContent].join(' ')})()"
async def main():
    async with async_playwright() as p:
        v='v' in sys.argv;w,h=(402,874) if v else (874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(200000);errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:300]));g.on('console',lambda c:errs.append(c.text[:900]) if 'ERROR' in c.text or 'Shader Error' in c.text else None)
        async def pr(n):
            await g.screenshot(path=f'z{n}.png');print(n,await g.evaluate(Q),errs,flush=True)
        await g.wait_for_function('document.getElementById("load").hidden')
        if 'orb' in sys.argv:
            await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2&&moonDebug.CB.ok===2');await g.evaluate(SET);await g.evaluate("moonDebug.goLaunch();to('moon');window.__w=setInterval(()=>moonDebug.xtWant(),200);1");await g.wait_for_function('moonDebug.XT.ok===2');await g.evaluate("moonDebug.xGo(1);moonDebug.xSkip();moonDebug.GO.frz=false;1");await g.wait_for_timeout(1500);await pr('a')
            await g.tap('#up')
        else:
            await g.evaluate("document.querySelectorAll('#chips button')[%s].click()"%('2' if v else '0'));await g.tap('#go2 button:last-child') if False else await g.evaluate("moonDebug.land(moonDebug.SITES[%s].lat,moonDebug.SITES[%s].lon,{name:'x',site:moonDebug.SITES[%s]})"%((2,)*3 if v else (0,)*3));await g.wait_for_function('moonDebug.S.on&&document.getElementById("load").hidden');await g.wait_for_timeout(1500);await pr('s')
            await g.evaluate("(()=>{const m=moonDebug;m.CT.pz=false;m.board(m.gear().find(g=>g.t==='lm'))})()");await g.wait_for_function('moonDebug.CAB.ok===2&&moonDebug.CW.ok===2');await g.wait_for_function('moonDebug.aoCan()');await g.wait_for_timeout(600);await pr('a')
            # touch the eyepiece itself
            if v:
                q=await g.evaluate("(()=>{const m=moonDebug;m.CT.back=null;m.CT.face=false;m.S.yaw=.95;m.S.pitch=.5;return 1})()");await g.wait_for_timeout(500);x=await g.evaluate("(()=>{const m=moonDebug,v=m.AO.eye.clone().sub(m.CW.e);v.applyMatrix3(m.CAB.rm.value).applyMatrix3(m.U.uCB.value.clone().transpose());const s=innerHeight/2/m.cam.f;return [innerWidth/2-v.x/v.z*s,innerHeight/2+v.y/v.z*s]})()");await pr('e');print('eyepiece',x);await g.touchscreen.tap(*x)
            else:await g.tap('#down')
        await g.wait_for_timeout(600);await pr('b');await g.wait_for_function('moonDebug.OP.k===3');await g.wait_for_timeout(900);await pr('c')
        for i in range(6):
            await g.evaluate("document.querySelectorAll('#opy button')[%d].click()"%i);await g.wait_for_timeout(700);await pr('d%d'%i)
        # turn the cross-hairs onto a star
        for i in range(6):
            await g.evaluate("document.querySelectorAll('#opy button')[%d].click()"%i);await g.wait_for_timeout(400)
            if await g.evaluate('moonDebug.OP.see.length'):break
        a=await g.evaluate("(()=>{const s=moonDebug.OP.see[0];return [Math.atan2(s.x,-s.y)*57.29578,s.th,s.n]})()");print('star',a)
        import math
        c=await g.context.new_cdp_session(g);r=min(w,h)*.3;P=lambda d:{'x':w/2+r*math.sin(math.radians(d)),'y':h/2-r*math.cos(math.radians(d))}
        await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[P(0)]});n=max(4,int(abs(a[0])/8))
        for i in range(1,n+1):await c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[P(a[0]*i/n)]})
        await c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});await g.wait_for_timeout(600);await pr('t')
        await g.evaluate("moonDebug.AO.r=(%f)*12%%360"%0);await g.evaluate("(()=>{const m=moonDebug,s=m.OP.see[0];m.AO.r=((Math.atan2(s.x,-s.y)*57.29578-s.th*12)%360+720)%360;return 1})()");await g.wait_for_timeout(500);await pr('u')
        await g.tap('#mode');await g.wait_for_timeout(600);await pr('f')
        await g.tap('#back');await g.wait_for_timeout(900);await pr('g')
        await b.close()
asyncio.run(main())
