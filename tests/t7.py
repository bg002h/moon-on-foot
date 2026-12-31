import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p);await g.screenshot(path='a.png')
        print(await g.evaluate('go(1)'));await g.wait_for_timeout(1500)
        await g.evaluate('''(()=>{const m=moonDebug,q=m.gear().find(g=>g.t==='lrv');m.S.x=q.x+1;m.S.z=q.z+2.6;m.S.y=m.height(m.S.x,m.S.z)+1.7})()''');await g.wait_for_timeout(2500)
        print('act',await g.inner_text('#act'));await g.click('#act');await g.wait_for_timeout(1500)
        await g.evaluate("moonDebug.stick.y=-1");await g.wait_for_timeout(9000);await g.evaluate("moonDebug.stick.x=.5");await g.wait_for_timeout(5000);await g.screenshot(path='b.png');print('drive',await g.inner_text('#wpos'),await g.evaluate('[moonDebug.rov().v,moonDebug.rov().y-moonDebug.height(moonDebug.rov().x,moonDebug.rov().z)]'))
        await g.evaluate("moonDebug.stick.y=moonDebug.stick.x=0");await g.click('#act');await g.wait_for_timeout(2500);await g.evaluate("moonDebug.S.yaw=moonDebug.rov().h+2.0;moonDebug.S.pitch=-.28;moonDebug.S.x-=1.5*Math.cos(moonDebug.rov().h)");await g.wait_for_timeout(2500);await g.screenshot(path='c.png')
        await g.evaluate("go(2,{descend:true})");await g.wait_for_timeout(3000);await g.screenshot(path='d.png');print('desc',await g.inner_text('#wpos'),'|',await g.inner_text('#cap'))
        await b.close()
asyncio.run(main())
