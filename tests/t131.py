import asyncio,sys
from t6 import *
async def main():
    async with async_playwright() as p:
        w,h=(402,874) if 'v' in sys.argv[2:] else (874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(150000);await g.wait_for_function('document.getElementById("load").hidden')
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2');await g.wait_for_timeout(1500)
        # freeze the clock: advance by hand, then draw
        await g.evaluate("""(()=>{const m=moonDebug;window.real=m.ren;const G=m.GO;window.adv2=1;window.adv=(sec,st=1/20)=>{G.frz=false;for(let i=0;i<sec/st&&G.on;i++){G.nodraw=i<sec/st-1;m.goTick(st)}G.nodraw=false;G.vz=G.vt=null;m.goDraw(.001);G.frz=true};return 1})()""")
        for q in sys.argv[1].split('|'):
            n,js=q.split('=',1);r=await g.evaluate("(()=>{const m=moonDebug,G=m.GO,S=m.S,h=m.HM;"+js+";return G.ph+' T'+G.T.toFixed(0)+' '+(G.ct||0).toFixed(0)})()");await g.wait_for_timeout(900);await g.evaluate("moonDebug.HM.say=null;moonDebug.goHud();moonDebug.goDraw(.001);1") if False else None;await g.screenshot(path=f'z{n}.png');print(n,r,await g.evaluate('(()=>{const G=moonDebug.GO,e=moonDebug.HM.eu;return [G.vz,G.vt,G.v.position.toArray().map(x=>x.toFixed(0)),e.uH.value.toFixed(0),moonDebug.HM.uS.value.toArray().map(x=>x.toFixed(2)),moonDebug.ren.info.render.triangles].join(" | ")})()'))
        await b.close()
asyncio.run(main())
