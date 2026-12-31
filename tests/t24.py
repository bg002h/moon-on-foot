import asyncio,sys
from t6 import *
LAND='''async([i,v0,vy0,stick,brk])=>{const m=moonDebug;await go(i,{rover:true});const v=m.rov(),D=.016,out=[];let worst=1,sum=0,n=0,stops=0,after=0;for(let k=0;k<24;k++){m.S.big=[];v.x=(k%6)*210-500;v.z=(k/6|0)*260-900;v.h=k*1.1;const g=m.height(v.x,v.z,4);v.y=g+2;v.vy=vy0;v.v=v0;v.hp=undefined;v.air=true;v.wind=stick?8:0;m.stick.y=stick;m.setVert(brk?1:0);let b=v.v,hit=false;for(let t=0;t<2;t+=D){const p=v.v,a=v.air;m.move(D);if(!hit&&Math.abs(v.v-b)>.0&&!v.air||(!hit&&v.vy>vy0+3)){hit=true}}const r=v.v/v0;worst=Math.min(worst,r);sum+=r;n++;if(v.v<2)stops++}m.stick.y=0;m.setVert(0);return `site ${i}, ${v0*3.6|0} km/h falling ${-vy0} m/s, stick ${stick}${brk?' brake':''}: 2 s later keeps avg ${(sum/n*100).toFixed(0)}%, worst ${(worst*100).toFixed(0)}%, dead stops ${stops}/24`}'''
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        for a in ([2,40,-20,0,0],[2,100,-30,0,0],[0,40,-20,0,0],[3,100,-40,0,0],[3,20,-10,0,0],[2,40,-20,-.6,0],[2,40,-20,0,1]): print(await g.evaluate(LAND,a))
        await b.close()
asyncio.run(main())
