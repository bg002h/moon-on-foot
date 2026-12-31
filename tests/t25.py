import asyncio
from t6 import *
J='''async([i,v0,up,stick,label])=>{const m=moonDebug;await go(i,{rover:true});const v=m.rov(),D=.016;let stops=0,sum=0,worst=9,n=0,fl=0;for(let k=0;k<20;k++){m.S.big=[];v.x=(k%5)*900-2000;v.z=(k/5|0)*1100-1700;v.h=k*1.3;const g=m.height(v.x,v.z,4);v.y=g+1;v.vy=up;v.v=v0;v.hp=undefined;v.air=true;v.wind=0;m.stick.y=stick;let t=0;while((t<1||!landed())&&t<200){m.move(D);t+=D}function landed(){return !v.air}const at=v.v;fl+=t;for(let q=0;q<.5;q+=D)m.move(D);const r=Math.min(at,v.v)/v0;sum+=r;worst=Math.min(worst,r);n++;if(r<.1)stops++}m.stick.y=0;return `${v0*3.6|0} km/h, ${(fl/n).toFixed(0)} s in the air, ${label}: keeps avg ${(sum/n*100).toFixed(0)}%, worst ${(worst*100).toFixed(0)}%, dead stops ${stops}/${n}`}'''
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        for a in ([2,40,12,0,'stick released'],[2,100,25,0,'stick released'],[3,100,25,0,'stick released'],[2,40,12,-.35,'light stick'],[0,100,25,-.6,'medium stick'],[3,60,25,-1,'full stick'],[3,150,40,-1,'full stick']): print(await g.evaluate(J,a))
        await b.close()
asyncio.run(main())
