import asyncio,sys
from t6 import *
from t170 import SET
Q="(()=>{const m=moonDebug,G=m.GO,X=m.XF,F=m.FL,$=i=>document.getElementById(i),t=i=>$(i).hidden?'-':$(i).textContent;return [G.ph,G.view,'lk',G.lk,'X',X.on&&X.st,'lt',(G.lt2||0).toFixed(1),'FL',F.on,F.ph,m.S.on,t('act'),t('down'),t('mode'),t('hold'),$('cap').textContent.slice(0,70)].join(' ')})()"
async def main():
    async with async_playwright() as p:
        v='v' in sys.argv;w,h=(402,874) if v else (874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(250000);errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:300]))
        st=lambda n:g.evaluate(Q)
        async def pr(n):print(n,await g.evaluate(Q),errs,flush=True)
        await g.wait_for_function('document.getElementById("load").hidden');await g.evaluate("document.querySelectorAll('#chips button')[2].click()");await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2&&moonDebug.CB.ok===2');await g.evaluate(SET)
        await g.evaluate("moonDebug.goLaunch();to('moon');moonDebug.GO.frz=false;1");await pr('moon')
        await g.tap('#act');await pr('go');await g.wait_for_function('moonDebug.XF.st>=1');await pr('hatch')
        await g.wait_for_function('!moonDebug.XF.on');await pr('seat')
        c=await g.context.new_cdp_session(g);X,Y=90,h-90
        await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':X,'y':Y}]});await c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':X+50,'y':Y}]});await g.wait_for_timeout(2500);await c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});print('walked',await g.evaluate('moonDebug.CW.e.toArray().map(v=>+v.toFixed(2))'));await g.screenshot(path='zW.png')
        await g.tap('#mode');await g.wait_for_timeout(900);await pr('outside');await g.screenshot(path='zO.png');await g.tap('#mode');await g.wait_for_timeout(500);await pr('inside')
        await g.tap('#down');await g.wait_for_timeout(800);await pr('back');await g.wait_for_function('!moonDebug.XF.on');await g.wait_for_timeout(300);await pr('couch')
        await g.tap('#act');await g.wait_for_timeout(3000);await g.tap('#act');await g.wait_for_timeout(500);await pr('skipped')
        await g.tap('#act');await g.wait_for_timeout(3000);await pr('undock');await g.screenshot(path='zU.png')
        await g.tap('#hold');await g.wait_for_timeout(300);await pr('paused');x=await g.evaluate('moonDebug.GO.lt2');await g.wait_for_timeout(1000);print('held',x==await g.evaluate('moonDebug.GO.lt2'));await g.tap('#hold')
        await g.tap('#act');await pr('ludicrous');await g.wait_for_function("moonDebug.GO.lt2>=24");await pr('coast');
        for i in range(60):
            if await g.evaluate("moonDebug.GO.ph!=='ldr'"):break
            if await g.evaluate("moonDebug.CT.latch"):await pr('stop');await g.tap('#hold')
            await g.wait_for_timeout(900)
        await pr('after');await g.wait_for_function("moonDebug.FL.on&&moonDebug.FL.ph==='desc'");await g.wait_for_timeout(2500);await pr('desc');print('snap hidden',await g.evaluate("document.getElementById('snap').hidden&&!document.getElementById('load').classList.contains('thru')"));await g.screenshot(path='zP.png')
        await g.tap('#back');await g.wait_for_timeout(1200);await pr('map');await g.screenshot(path='zM.png')
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.CB.ok===2');await g.evaluate("moonDebug.goLaunch();to('moon');moonDebug.GO.frz=false;1");await g.tap('#act');await g.wait_for_timeout(2500);await g.tap('#back');await g.wait_for_timeout(1000);await pr('map mid-crossing')
        print(errs);await b.close()
asyncio.run(main())
