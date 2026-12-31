import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,740)
        print(await g.evaluate('''async()=>{const m=moonDebug,D=1/60,out=[];const wait=async()=>{for(let i=0;i<400&&document.getElementById('load').hidden===false;i++)await new Promise(r=>setTimeout(r,25))};
        for(const site of[0,1,2,4,6]){m.S.gov=false;m.S.stop=false;await go(site,{rover:true});m.S.on=false;m.stick.x=m.stick.y=0;let v=m.rov(),t=0,mx=0,hi=0,cut=null,loads=0,done=0,best=0,far=0,f0=0;v.held=true;
          for(;t<40000;){v=m.rov();const a=v.leap||0;m.S.on=false;if(v.far){v.warp=60;far++}const w=v.far?60*Math.min(5,Math.max(1,v.y/3e5)):1;m.move(D);t+=D*w;if(document.getElementById('load').hidden===false){loads++;await wait();m.S.on=false}v=m.rov();mx=Math.max(mx,Math.hypot(v.v,v.vy));hi=Math.max(hi,v.y);
            if(!cut&&v.air&&v.v>1400&&!v.fire){cut={t:+t.toFixed(0),v:v.v.toFixed(0),vy:v.vy.toFixed(0),h:(v.y-v.hp).toFixed(0),pred:m.leapOf().toFixed(4)};v.held=false}
            if(cut&&!(v.leap>0)&&a>0){done=a/(2*Math.PI);break}best=Math.max(best,a/(2*Math.PI))}
          v.held=false;v.burn=0;out.push('site '+site+': cut '+JSON.stringify(cut)+' top '+mx.toFixed(0)+' m/s, highest '+(hi/1000).toFixed(0)+' km, loads '+loads+', leapt '+(100*done).toFixed(1)+'% (best '+(100*best).toFixed(1)+'%) in '+(t/60).toFixed(0)+' min, end at '+m.S.la.toFixed(1)+','+m.S.lo.toFixed(1));m.S.on=true}
        return out.join('\\n')}'''));await b.close()
asyncio.run(main())
