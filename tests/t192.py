# flight home, stepped. args: "a=js|b=js" [v] [c chip]
import asyncio,sys
from t6 import *
FX=".replace('G.nodraw=false;G.frz=true;m.goDraw(.001);m.goDraw(.001);m.goHud()','')"
SET=open('t170.py').read().split('SET="""')[1].split('"""')[0].replace("m.goView();","").replace("n++<60000","n++<30000").replace("G.nodraw=false;G.frz=true;m.goDraw(.001);m.goDraw(.001);","G.nodraw=false;G.frz=true;G.vz=G.vt=null;m.goDraw(.001);G.q=null;m.goDraw(.001);m.goDraw(.001);")
async def main():
    async with async_playwright() as p:
        w,h=(402,874) if 'v' in sys.argv[2:] else (874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(250000);errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:300]));g.on('console',lambda c:errs.append(c.text[:900]) if 'ERROR' in c.text or 'Error' in c.text and 'Failed to load' not in c.text else None)
        await g.wait_for_function('document.getElementById("load").hidden')
        c=sys.argv[sys.argv.index('c')+1] if 'c' in sys.argv else '2'
        await g.evaluate("document.querySelectorAll('#chips button')[%s].click()"%c);await g.wait_for_timeout(300);await g.screenshot(path='zmap.png')
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2&&moonDebug.CB.ok===2');await g.wait_for_timeout(600);await g.screenshot(path='zpad.png');await g.tap('#up');await g.evaluate(SET)
        print(await g.evaluate("(()=>{const H=moonDebug.GO.hm;return JSON.stringify({A:moonDebug.GO.hA*57.2958,tig:H.tig,qd:H.qd,hrs:(H.ta-H.t0)/3600,ga:H.ga*57.2958,v:H.v,vi:H.vi,range:H.range/1e3,time:H.time,gx:H.gx,n:H.c.length})})()"),errs,flush=True)
        for q in sys.argv[1].split('|'):
            n,js=q.split('=',1);await g.evaluate("(()=>{const m=moonDebug,G=m.GO,S=m.S,X=m.XF,F=m.FL;"+js+";return 1})()");await g.wait_for_timeout(500);await g.screenshot(path=f'z{n}.png');print(n,await g.evaluate("(()=>{const m=moonDebug,G=m.GO;return [G.ph,G.view,+(G.u||0).toFixed(1),+(G.d||0).toFixed(1),G.en?[(G.en.q|0),+G.en.g.toFixed(2),+(G.glow||0).toFixed(2),+G.uChar.value.toFixed(2)].join('/'):'',+m.S.yaw.toFixed(2),+m.S.pitch.toFixed(2),document.getElementById('cap').textContent,document.getElementById('hg').innerText.replace(/\\n/g,' '),document.getElementById('wpos').textContent,document.getElementById('act').hidden?'':document.getElementById('act').textContent].join(' | ')})()"),flush=True)
        print('ms',await g.evaluate("""(()=>{const m=moonDebug,g=m.ren.getContext(),b=new Uint8Array(4);const f=()=>{m.goDraw(.001);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b)};f();const t=performance.now();for(let i=0;i<4;i++)f();return Math.round((performance.now()-t)/4)})()"""));print(errs);await b.close()
if __name__=="__main__":asyncio.run(main())
