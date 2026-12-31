import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        print(await g.evaluate('''async()=>{const m=moonDebug,D=.016,o=[];await go(2,{rover:true});const v=m.rov();for(const[v0,sx]of[[20,1],[160,1],[160,-1],[100,0]]){v.x=v.z=0;v.y=m.height(0,0,4)+400;v.vy=5;v.v=v0;v.h=0;v.air=true;v.hp=undefined;v.wind=0;m.stick.x=sx;for(let t=0;t<3;t+=D)m.move(D);o.push(`${v0*3.6|0} km/h stick ${sx}: turned ${(v.h*57.3).toFixed(0)}, now ${(v.v*3.6).toFixed(0)}`)}m.stick.x=0;v.x=v.z=0;v.x=8;v.h=-Math.PI/2;v.y=m.height(8,0,4);v.vy=0;v.air=false;v.hp=undefined;v.v=10;for(let t=0;t<1.5;t+=D)m.move(D);o.push('drive at lander on ground: x='+v.x.toFixed(1)+' v='+v.v.toFixed(1)+' (still blocked)');v.y+=60;v.vy=2;v.v=5;return o.join('\\n')}'''))
        await g.wait_for_timeout(9000);print('tip:',await g.inner_text('#hint'));await b.close()
asyncio.run(main())
