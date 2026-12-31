import asyncio
from t6 import *
DR='''async([i,th,sec])=>{const m=moonDebug;await go(i,{rover:true});const v=m.rov();m.S.big=[];const D=.016;v.h=0;m.stick.y=-th;let air=0,mh=0,hops=0,was=false,long=0,cur=0,mx=0;for(let t=0;t<sec;t+=D){const n=Math.max(1,Math.min(10,Math.ceil(D*Math.abs(v.v)/.4)));m.move(D);const h=v.y-m.height(v.x,v.z,4);mh=Math.max(mh,h);mx=Math.max(mx,v.v);if(v.air){air+=D;cur+=D;long=Math.max(long,cur)}else cur=0;if(v.air&&!was)hops++;was=v.air;if(![v.x,v.y,v.z,v.v,v.vy].every(isFinite))return 'NaN'}m.stick.y=0;return `top ${(mx*3.6).toFixed(0)} km/h, air ${(air/sec*100).toFixed(0)}%, highest ${mh.toFixed(1)} m, longest hop ${long.toFixed(1)} s, end ${(v.v*3.6).toFixed(0)} km/h, ${(v.odo/1000).toFixed(1)} km`}'''
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        await g.evaluate("moonDebug.S.gov=true")
        for i in (0,1,3): print('governed',i,await g.evaluate(DR,[i,1,40]))
        await g.evaluate("moonDebug.S.gov=false")
        for th in (.4,.6,1):
            for i in (0,2,3): print(th,i,await g.evaluate(DR,[i,th,60]))
        await b.close()
asyncio.run(main())
