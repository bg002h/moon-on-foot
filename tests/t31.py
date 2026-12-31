import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        print(await g.evaluate('''async()=>{const m=moonDebug,D=.016,o=[];await go(2,{rover:true});const v=m.rov();for(const[v0,sx]of[[20,1],[160,1],[100,0]]){v.x=0;v.z=6;v.hp=m.height(0,6,4);v.y=v.hp+400;v.vy=5;v.v=v0;v.h=0;v.air=true;v.wind=0;m.stick.x=sx;for(let t=0;t<3;t+=D)m.move(D);o.push(`over the lander, ${v0*3.6|0} km/h stick ${sx}: now ${(v.v*3.6).toFixed(1)}`)}m.stick.x=0;return o.join('\\n')}'''));await b.close()
asyncio.run(main())
