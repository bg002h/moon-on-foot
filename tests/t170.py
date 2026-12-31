import asyncio,sys
from t6 import *
SET="""(()=>{const m=moonDebug,G=m.GO;m.CT.pz=false;m.goView();G.frz=true;window.adv=(sec,st=1/20,draw=1)=>{m.RD.cur=null;G.frz=false;for(let i=0;i<sec/st&&G.on;i++){G.nodraw=i<sec/st-1;m.goTick(st)}G.nodraw=false;G.frz=true;if(G.on&&draw){G.vz=G.vt=null;m.goDraw(.001);G.q=null;m.goDraw(.001);m.goDraw(.001);m.goHud()}};window.to=(ph,f)=>{let n=0;G.frz=false;G.nodraw=true;while(G.on&&!(G.ph===ph&&(!f||f(G)))&&n++<60000){m.RD.cur=null;m.goTick(.05)}G.nodraw=false;G.frz=true;m.goDraw(.001);m.goDraw(.001);m.goHud()};return 1})()"""
async def main():
    async with async_playwright() as p:
        w,h=(402,874) if 'v' in sys.argv[2:] else (874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(250000);errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:300]));g.on('console',lambda c:errs.append(c.text[:300]) if c.type in('error','warning') and 'tunnel' in c.text or 'ERROR' in c.text else None)
        await g.wait_for_function('document.getElementById("load").hidden')
        if 'c' in sys.argv: await g.evaluate("document.querySelectorAll('#chips button')[%s].click()"%sys.argv[sys.argv.index('c')+1])
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2&&moonDebug.CB.ok===2');await g.evaluate(SET)
        await g.evaluate("moonDebug.goLaunch();to('moon');1");await g.evaluate("window.__w=setInterval(()=>moonDebug.xtWant(),200)");await g.wait_for_function('moonDebug.XT.ok===2||moonDebug.XT.ok===-1');print('tunnel',await g.evaluate('moonDebug.XT.ok'),errs,flush=True)
        for q in sys.argv[1].split('|'):
            n,js=q.split('=',1);r=await g.evaluate("(()=>{const m=moonDebug,G=m.GO,S=m.S,X=m.XF,F=m.FL;"+js+";return 1})()");await g.wait_for_timeout(700);await g.screenshot(path=f'z{n}.png');print(n,await g.evaluate("(()=>{const m=moonDebug,G=m.GO,X=m.XF;return [G.ph,G.view,X.on,X.st,+X.t.toFixed(2),X.k,X.c,X.l,m.CB.e.toArray().map(v=>+v.toFixed(2)),m.CW.e.toArray().map(v=>+v.toFixed(2)),+m.S.pitch.toFixed(2),(G.lt2||0).toFixed(1),(G.tau||0).toFixed(0),document.getElementById('cap').textContent]})()"),flush=True)
        print(errs);await b.close()
if __name__=="__main__":asyncio.run(main())
