import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,740)
        print(await g.evaluate('''async()=>{const m=moonDebug,D=1/60,out=[];
        {await go(2,{rover:true});m.S.on=false;const v=m.rov();for(const s0 of[0,80,160,213,600,1200]){v.v=s0;v.y=v.hp+500;v.vy=0;v.air=true;v.T.identity?.();v.held=true;for(let i=0;i<6;i++)m.move(D);out.push('at '+s0+' m/s: '+((v.v-s0)/.1/9.807).toFixed(2)+' g measured')}v.held=false;v.burn=0;for(const s0 of[1200,80]){v.v=s0;m.stick.y=1;for(let i=0;i<6;i++)m.move(D);out.push('braking at '+s0+': '+((s0-v.v)/.1/9.807).toFixed(2)+' g')}m.stick.y=0;m.S.on=true}
        m.S.gov=false;await go(2,{rover:true});m.S.on=false;{const v=m.rov();v.v=0;v.held=false;v.burn=0;m.thrust();let t=0;const p=v.v;for(;t<5;t+=D)m.move(D);out.push('one tap: +'+(v.v*3.6).toFixed(0)+' km/h')}
        for(const s of[0,2,6]){await go(s,{rover:true});m.S.on=false;const v=m.rov();let t=0,h=0;v.held=true;for(;t<120&&v.v<1275&&Math.hypot(v.x,v.z)<74500;t+=D){m.move(D);h=Math.max(h,v.y-v.hp)}v.held=false;out.push('site '+s+': '+v.v.toFixed(0)+' m/s after '+t.toFixed(0)+' s, '+(Math.hypot(v.x,v.z)/1000).toFixed(0)+' km, highest '+h.toFixed(0)+' m')}
        m.S.on=true;return out.join(' | ')}'''));await b.close()
asyncio.run(main())
