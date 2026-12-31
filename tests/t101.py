# the lander in each place it appears
import asyncio,sys
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);g.set_default_timeout(120000);want=sys.argv[1] if len(sys.argv)>1 else 'pdao'
        site=int(sys.argv[2]) if len(sys.argv)>2 else 5
        await g.evaluate(f"go({site},{{}}).then(()=>0)");await g.wait_for_function('moonDebug.S.on&&document.getElementById("load").hidden');
        try:await g.wait_for_function('moonDebug.LND.ok===2||moonDebug.LND.err',timeout=90000)
        except Exception:print('timeout')
        print('state',await g.evaluate("JSON.stringify([moonDebug.LND.ok,moonDebug.LND.err,moonDebug.hw_().map(h=>h.lv||'-'),moonDebug.S.sun])"))
        await g.add_style_tag(content='#hud{opacity:0!important}');
        at="""((ang,r,up,pt=0)=>{const m=moonDebug,S=m.S,L=m.hw_().find(h=>h.lv);S.x=L.pos[0]+Math.cos(ang)*r;S.z=L.pos[2]+Math.sin(ang)*r;S.vx=S.vz=S.vy=0;S.fly=up>0;S.y=L.pos[1]+(up||2.2);m.mode2();const dx=L.pos[0]-S.x,dz=L.pos[2]-S.z;S.yaw=Math.atan2(dx,-dz);S.pitch=pt;return [S.x,S.y-L.pos[1]].join()})"""
        if 'p' in want:
            for i,a in enumerate(("(3.5,9,0,.12)","(2.4,5.5,0,.1)","(.6,11,0,.1)","(4.4,13,5.5,-.17)")):
                print(await g.evaluate(at+a));await g.wait_for_timeout(900);await g.screenshot(path=f'zp{i}.png')
        if 'd' in want or 'a' in want or 'o' in want:
            await g.evaluate(f"go({site},{{descend:true}}).then(()=>0)");await g.wait_for_timeout(1500);print(await g.evaluate("moonDebug.FL.ph+' '+moonDebug.desc_().map(o=>o&&o.lv).join()"))
            await g.evaluate("moonDebug.FL.view='out';moonDebug.mode2();1")
            for i,(y,pt) in enumerate(((.6,-.1),(2.6,-.15),(4.6,.12))):
                await g.evaluate(f"moonDebug.S.yaw={y};moonDebug.S.pitch={pt};1");await g.wait_for_timeout(700);await g.screenshot(path=f'zd{i}.png')
        await b.close()
asyncio.run(main())
