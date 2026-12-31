import asyncio,sys
from t6 import *
async def main():
    async with async_playwright() as p:
        v='v' in sys.argv;w,h=(402,874) if v else (874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(250000);errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await g.wait_for_function('document.getElementById("load").hidden');await g.tap('#flyland');await g.wait_for_function('moonDebug.FL.on&&moonDebug.CAB.ok===2')
        await g.evaluate("(()=>{const m=moonDebug,F=m.FL;m.CT.pz=false;F.on=false;const q=m.gear().find(g=>g.t==='lm');m.board(q);F.ph='done';F.dk=[0,0,12];F.vc=.1;F.lc=.1;F.ax=[0,0,1];const c=m.csmNow();F.o={r:c.r.slice(),v:c.v.slice(),m:4000};F.view='in';m.mode2()})()")
        await g.wait_for_timeout(1500);await g.screenshot(path='zR0.png');print([await g.evaluate(f"document.getElementById('{i}').textContent+(document.getElementById('{i}').hidden?' (hidden)':'')") for i in('act','up','down','mode')])
        await g.tap('#act')
        for i in range(1,int(sys.argv[1])):
            await g.wait_for_timeout(1500);await g.screenshot(path=f'zR{i}.png')
            print(i,await g.evaluate("(()=>{const m=moonDebug,G=m.GO,X=m.XF;return [G.ph,G.view,G.bk,G.lk,X.on,X.st,+X.t.toFixed(1),X.k.toFixed(1),X.c.toFixed(1),X.l.toFixed(1),m.XT.ok,m.CB.ok,m.CB.wk,m.CB.e.toArray().map(v=>+v.toFixed(2)),m.S.pitch.toFixed(2),!document.getElementById('snap').hidden,document.getElementById('act').textContent,document.getElementById('cap').textContent]})()"),flush=True)
        await g.wait_for_function('!moonDebug.XF.on',timeout=200000);await g.wait_for_timeout(1500);print(await g.inner_text('#act'));await g.tap('#act');await g.wait_for_timeout(6000);await g.screenshot(path='zRa.png');print(await g.evaluate("[moonDebug.GO.ph,moonDebug.GO.d,moonDebug.CB.s.finSep1,document.getElementById('cap').textContent].join()"));await g.wait_for_function("moonDebug.GO.ph==='wt'");await g.wait_for_timeout(2000);await g.tap('#mode');await g.wait_for_timeout(1500);await g.screenshot(path='zRb.png');await g.tap('#back');await g.wait_for_timeout(1200);await g.screenshot(path='zRc.png')
        print(errs);await b.close()
asyncio.run(main())
