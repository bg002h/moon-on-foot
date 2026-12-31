import asyncio,sys
from t6 import *
async def main():
    async with async_playwright() as p:
        w,h=(402,874) if 'v' in sys.argv[2:] else (874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(200000);await g.wait_for_function('document.getElementById("load").hidden')
        if 'c' in sys.argv: await g.evaluate("document.querySelectorAll('#chips button')[%s].click()"%sys.argv[sys.argv.index('c')+1])
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2&&moonDebug.CB.ok===2')
        await g.evaluate("""(()=>{const m=moonDebug,G=m.GO;m.CT.pz=false;m.goView();G.frz=true;window.adv=(sec,st=1/20)=>{const r=m.RD.cur;m.RD.cur=null;G.frz=false;for(let i=0;i<sec/st&&G.on;i++){G.nodraw=i<sec/st-1;m.goTick(st)}G.nodraw=false;G.frz=true;m.goDraw(.001);m.goDraw(.001)};window.to=(ph,f)=>{let n=0;const r=m.RD.cur;G.frz=false;G.nodraw=true;while(m.GO.on&&!(m.GO.ph===ph&&(!f||f(G)))&&n++<40000){m.RD.cur=null;m.goTick(.05)}G.nodraw=false;G.frz=true;m.goDraw(.001);m.goDraw(.001)};window.op=(k,t)=>{const O=m.OP;if(!O.k){O.w={e:m.CB.e.clone(),y:0,p:0};}if(O.k!==k){if(!O.k)m.opOpen(k);else document.getElementById('up').click()}if(t)m.opAim(t);};return 1})()""")
        await g.wait_for_function('moonDebug.CB.wk===2')
        for q in sys.argv[1].split('|'):
            n,js=q.split('=',1);r=await g.evaluate("(()=>{const m=moonDebug,G=m.GO,S=m.S,h=m.HM,O=m.OP;"+js+";return 1})()");await g.wait_for_timeout(1500)
            if 'op(' in js: await g.wait_for_function('moonDebug.OP.k&&moonDebug.OP.sl===0',timeout=60000)
            await g.wait_for_timeout(1500);await g.screenshot(path=f'z{n}.png');print(n,flush=True,*[await g.evaluate("(()=>{const m=moonDebug,G=m.GO;return [G.ph,G.T.toFixed(0),(G.dE||0).toFixed(0),(G.dM||0).toFixed(0),m.OP.k,m.OP.tg,m.OP.k?m.opWhat():'',m.HM.stN]})()")])
        await b.close()
asyncio.run(main())
