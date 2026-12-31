import asyncio
from t6 import *
B='''async([i,v0,brk])=>{const m=moonDebug;await go(i,{rover:true});const v=m.rov(),D=.016;let s=0,w=0;for(let k=0;k<8;k++){m.S.big=[];v.x=(k%4)*1500-2000;v.z=(k/4|0)*2000-1000;v.h=k*1.7;v.y=m.height(v.x,v.z,4);v.vy=0;v.hp=undefined;v.air=false;v.wind=0;v.v=v0;m.stick.y=0;m.setVert(brk?1:0);let t=0;while(Math.abs(v.v)>.3&&t<400){m.move(D);t+=D}s+=t;w=Math.max(w,t)}m.setVert(0);return `site ${i} from ${v0*3.6|0} km/h ${brk?'braking':'coasting'}: avg ${(s/8).toFixed(0)} s, longest ${w.toFixed(0)} s`}'''
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        for a in ([2,5,1],[2,37,1],[3,37,1],[2,160,1],[3,160,1],[2,37,0]): print(await g.evaluate(B,a))
        await b.close()
asyncio.run(main())
