import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);g.set_default_timeout(150000)
        await g.evaluate("go(5,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.LND.ok===2');await g.add_style_tag(content='#hud{opacity:0!important}')
        print('landed',await g.evaluate("(()=>{moonDebug.held=0;return sim(400,m=>{m.CT.q.length=0;m.CT.cd=0;m.CT.hold=null;return m.FL.ph==='desc'?undefined:false})})()"))
        await g.evaluate("document.querySelector('#act').click()");await g.wait_for_timeout(800)
        for i,(a,r,up,pt) in enumerate(((.7,11,0,.24),(3.7,10,0,.25),(1.0,8,6.4,-.12))):
            print(await g.evaluate("""((ang,r,up,pt)=>{const m=moonDebug,S=m.S,o=m.desc_()[0].a.material.uniforms.uAnc.value;const X=S.lx??S.x,Z=S.z;const ox=window.ox??=[S.x+o.x,S.z+o.z,S.y-1.7+0];window.ox=ox;S.x=ox[0]+Math.cos(ang)*r;S.z=ox[1]+Math.sin(ang)*r;S.vx=S.vz=S.vy=0;S.fly=up>0;S.y=ox[2]+(up||2);m.mode2();S.yaw=Math.atan2(ox[0]-S.x,-(ox[1]-S.z));S.pitch=pt;return [m.FL.on,S.x,S.z].join()})(%s,%s,%s,%s)"""%(a,r,up,pt)));await g.wait_for_timeout(1000);await g.screenshot(path=f'zg{i}.png')
        # lift-off and orbit, seen from outside
        await g.evaluate("go(0,{}).then(()=>0)");await g.wait_for_timeout(2500);await g.evaluate("moonDebug.board(moonDebug.gear().find(x=>x.t==='lm'));1") if await g.evaluate("!!moonDebug.gear") else print('no gear hook')
        print(await g.evaluate("moonDebug.FL.ph"));await g.evaluate("moonDebug.FL.view='out';moonDebug.mode2();moonDebug.S.yaw=.7;moonDebug.S.pitch=-.05;1");await g.wait_for_timeout(900);await g.screenshot(path='zg3.png')
        await b.close()
asyncio.run(main())
