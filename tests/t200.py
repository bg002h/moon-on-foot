# the whole mission by the skip button, real taps
import asyncio,sys,time
from t6 import *
async def main():
    async with async_playwright() as p:
        v='v' in sys.argv;w,h=(402,874) if v else (874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(120000);errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:400]))
        Q="(()=>{const m=moonDebug,$=i=>document.getElementById(i),t=i=>$(i).hidden?'-':$(i).textContent;return [m.HM.ph,m.GO.ph,m.FL.on?m.FL.ph:'-',t('skip'),t('act'),t('hold'),t('up'),t('down'),t('mode'),'|',$('cap').textContent.slice(0,90),errs_()].join(' ; ')})()".replace(',errs_()','')
        ph="(()=>{const m=moonDebug;return m.HM.ph==='go'?m.GO.ph:m.HM.ph||(m.FL.on?m.FL.ph:'')})()"
        k=0
        async def shot(n):
            await g.screenshot(path=f'zK{n}.png')
        async def skip(until,mid=None):
            nonlocal k
            for _ in range(14):
                a=await g.evaluate(ph)
                if a in until: return
                await g.wait_for_function("!document.getElementById('skip').hidden&&!document.getElementById('skip').disabled")
                await g.wait_for_timeout(700);await shot(k);k+=1
                lab=await g.inner_text('#skip');t=time.time();await g.tap('#skip')
                if mid==a: await g.wait_for_timeout(450);await shot('m'+a)
                await g.wait_for_function("!moonDebug.SK.on");print(f'{a:7s} {lab!r} {time.time()-t:.1f}s ->',await g.evaluate(Q),errs,flush=True)
                await g.wait_for_timeout(300)
        await g.wait_for_function('document.getElementById("load").hidden');await g.evaluate("document.querySelectorAll('#chips button')[0].click()")
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2&&moonDebug.CB.ok===2');await g.wait_for_timeout(500);print('pad',await g.evaluate(Q))
        if 'in' in sys.argv: await g.tap('#mode');await g.wait_for_timeout(600)
        await g.tap('#act');await g.wait_for_function("moonDebug.GO.ph==='sic'");await skip(['moon'],'sic')
        await g.tap('#act');await g.wait_for_timeout(1500);print('to lander',await g.evaluate(Q));await g.wait_for_function('moonDebug.XF.on');await g.tap('#act');await g.wait_for_timeout(900)
        print('in lander',await g.evaluate(Q));await g.tap('#act');await skip(['landed'],'desc');await g.wait_for_timeout(900);await shot('L');print('res',await g.evaluate("JSON.stringify(moonDebug.FL.res)"))
        await g.tap('#act');await g.wait_for_timeout(800);print('outside',await g.evaluate(Q))
        await g.evaluate("(()=>{const m=moonDebug;m.board(m.gear().find(g=>g.k==='own:lm'));return 1})()");await g.wait_for_timeout(800);await g.tap('#act');await g.wait_for_timeout(600);await g.tap('#act');await g.wait_for_timeout(1500);print('up',await g.evaluate(Q))
        await skip(['done'],'chase');await g.wait_for_timeout(700);await shot('D');print('dock',await g.evaluate("[moonDebug.FL.vc,moonDebug.FL.lc,moonDebug.FL.t/3600].join()"))
        await g.tap('#act');await g.wait_for_function("moonDebug.GO.ph==='moon'&&moonDebug.XF.on");await g.wait_for_timeout(500);await g.tap('#act');await g.wait_for_timeout(700);print('ship',await g.evaluate(Q))
        await g.tap('#act');await skip(['spl'],'ent');await g.wait_for_timeout(2500);await shot('S');print('end',await g.evaluate(Q),errs);await b.close()
if __name__=="__main__":asyncio.run(main())
