import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        print(await g.evaluate('''async()=>{const m=moonDebug,D=.016,o=[];await go(2,{rover:true});const v=m.rov();const fly=(v0,sx,sy,brk,sec)=>{m.S.big=[];v.x=v.z=0;v.y=m.height(0,0,4)+400;v.vy=5;v.v=v0;v.h=0;v.air=true;v.hp=undefined;v.wind=0;m.stick.x=sx;m.stick.y=sy;m.setVert(brk?1:0);for(let t=0;t<sec;t+=D)m.move(D);m.stick.x=m.stick.y=0;m.setVert(0)};
          for(const v0 of[20,40,160,320]){fly(v0,1,0,0,3);o.push(`air ${(v0*3.6).toFixed(0)} km/h, full right 3 s: turned ${(v.h*57.3).toFixed(0)} deg, speed ${(v.v*3.6).toFixed(0)}, jets L${v.jl} R${v.jr}`)}
          fly(160,-1,0,0,3);o.push('left: '+(v.h*57.3).toFixed(0));fly(160,0,.9,0,5);o.push('pull back 5 s from 576: '+(v.v*3.6).toFixed(0));fly(160,0,0,1,5);o.push('brake button: '+(v.v*3.6).toFixed(0));fly(10,0,1,0,6);o.push('low speed, held: '+v.v.toFixed(2)+' (no reverse)');fly(100,0,-1,0,3);o.push('forward stick in air: '+(v.v*3.6).toFixed(0)+' rf '+v.rf);return o.join('\\n')}'''))
        await g.evaluate("go(1).then(()=>0)");await g.click('#back');await g.wait_for_timeout(400);await g.click('#chips button:nth-child(2)');await g.click('#inrover');await g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=90000);await g.wait_for_timeout(800);await g.click('#mode')
        up="(()=>{const v=moonDebug.rov();v.y=moonDebug.height(v.x,v.z,4)+%s;v.vy=%s;v.v=25;v.air=true})()"
        await g.evaluate(up%('2.5','3'));await g.evaluate("moonDebug.stick.x=-1;moonDebug.S.yaw+=.5");await g.wait_for_timeout(700);await g.screenshot(path='a1.png')
        await g.evaluate("moonDebug.stick.x=0;moonDebug.stick.y=1;moonDebug.S.yaw+=1.9;moonDebug.S.pitch=-.15");await g.evaluate(up%('2.5','3'));await g.wait_for_timeout(700);await g.screenshot(path='a2.png')
        await g.evaluate("moonDebug.stick.y=0;moonDebug.stick.x=1;moonDebug.S.yaw=moonDebug.rov().h+.9;moonDebug.thrust()");await g.evaluate(up%('3','4'));await g.wait_for_timeout(3500);await g.evaluate(up%('3','4'));await g.wait_for_timeout(600);await g.screenshot(path='a3.png');print('tip',await g.inner_text('#hint'))
        await g.evaluate("moonDebug.stick.x=0;moonDebug.rov().v=0;moonDebug.rov().burn=0;moonDebug.S.yaw=moonDebug.rov().h+2.4;moonDebug.S.pitch=-.2");await g.wait_for_timeout(4000);await g.screenshot(path='a4.png');await b.close()
asyncio.run(main())
