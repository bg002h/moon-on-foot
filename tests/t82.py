import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        for(w,h)in((402,740),(874,402)):
            b,g=await boot(p,w,h);await g.evaluate("moonDebug.S.gov=false;go(2,{rover:true}).then(()=>0)");await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=60000)
            if w<500:
                x=await g.locator('#down').bounding_box();await g.mouse.move(x['x']+20,x['y']+20);await g.mouse.down();a=[]
                for i in range(4): await g.wait_for_timeout(900);a.append(await g.evaluate("[moonDebug.rov().v.toFixed(0),moonDebug.rov().fire,(moonDebug.rov().burn||0).toFixed(1)].join('/')"))
                await g.mouse.up();await g.wait_for_timeout(300);print('hold Thrust',a,'released',await g.evaluate("[!!moonDebug.rov().held,(moonDebug.rov().burn||0).toFixed(1)].join()"))
                print(await g.evaluate('''()=>{const m=moonDebug,D=1/60,o=[];m.S.on=false;const v=m.rov(),run=(e,x=200)=>{let t=0;while(t<x&&!e()){m.move(D);t+=D}return t.toFixed(0)};v.v=1280;v.x=v.z=0;v.burn=0;m.stick.y=1;const x0=[v.x,v.z];o.push('brake 1280 to 5: '+run(()=>Math.abs(v.v)<5)+' s, '+(Math.hypot(v.x-x0[0],v.z-x0[1])/1000).toFixed(1)+' km');m.stick.y=0;
                  v.v=1000;v.h=0;v.burn=0;let s=run(()=>0,10);o.push('coasting 10 s from 1000: '+v.v.toFixed(0)+' air '+v.air);m.stick.x=1;const h=v.h;v.y=v.hp+3000;v.vy=0;run(()=>0,5);o.push('turned in 5 s at speed: '+((v.h-h)*57.3).toFixed(0)+' deg');m.stick.x=0;
                  m.S.gov=true;v.v=0;v.y=v.hp;v.vy=0;run(()=>0,3);v.held=true;run(()=>0,8);o.push('realistic: thrust '+v.v.toFixed(1));v.held=false;v.burn=0;m.stick.y=-1;run(()=>0,30);o.push('wheels '+v.v.toFixed(1));m.stick.y=0;m.S.gov=false;m.S.on=true;return o.join(' | ')}'''))
                await g.evaluate("(()=>{const v=moonDebug.rov();v.v=900;v.h=0;v.x=0;v.z=-74900;v.y=v.hp+2500;v.vy=40;v.burn=6;moonDebug.S.yaw=0})()");await g.wait_for_timeout(300);print('before',await g.evaluate("[moonDebug.rov().v.toFixed(0),moonDebug.rov().vy.toFixed(0),moonDebug.rov().z.toFixed(0)].join()"))
                await g.wait_for_function("Math.abs(moonDebug.rov()?.z)<40000&&document.getElementById('load').hidden",timeout=60000);print('new terrain',await g.evaluate("(()=>{const v=moonDebug.rov();return [v.v.toFixed(0),v.vy.toFixed(0),'height '+(v.y-v.hp).toFixed(0),'air '+v.air,'burn '+(v.burn||0).toFixed(1)].join()})()"))
            await g.evaluate("(()=>{const v=moonDebug.rov();v.v=1270;v.burn=9;v.h=0;v.x=0;v.z=0;v.y=v.hp+60;v.vy=6;moonDebug.S.yaw=0;moonDebug.S.pitch=-.08})()");await g.wait_for_timeout(900);await g.screenshot(path=f'j{w}.png')
            await g.evaluate("(()=>{const v=moonDebug.rov();v.v=200;v.burn=0})()");await g.wait_for_timeout(500);await g.screenshot(path=f'k{w}.png');await b.close()
asyncio.run(main())
