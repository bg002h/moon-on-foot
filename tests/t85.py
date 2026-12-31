import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,740)
        print(await g.evaluate('''async()=>{const m=moonDebug,out=[],K=Math.PI/180;const ang=(a,b,c,d)=>Math.acos(Math.min(1,Math.sin(a*K)*Math.sin(c*K)+Math.cos(a*K)*Math.cos(c*K)*Math.cos((b-d)*K)))/K;
        for(const[h,w]of[[0,1],[30,1],[90,1],[90,60],[200,60]]){await go(0,{rover:true});m.S.on=false;let v=m.rov();m.stick.x=m.stick.y=0;v.held=false;v.burn=0;const r=1737400+40000;v.x=0;v.z=-60000;v.y=40000;v.hp=0;v.vy=0;v.v=Math.sqrt(4.9028e12/r);v.h=h*K;v.air=true;v.leap=0;v.y0=0;m.move(1/60);v=m.rov();const la=m.S.la,lo=m.S.lo,h0=v.h;v.warp=w;let n=0,o=[],mk=.25;
          while(v.leap<2*Math.PI&&n<2e6&&v.far){v.warp=w;m.move(1/60*(w===1?6:1));n++;const f=v.leap/(2*Math.PI);if(f>=mk){o.push((f*100).toFixed(0)+'%: '+ang(la,lo,m.S.la,m.S.lo).toFixed(1)+'deg');mk+=.25}}
          out.push('heading '+h+' x'+w+' from '+la.toFixed(2)+','+lo.toFixed(2)+' -> '+m.S.la.toFixed(2)+','+m.S.lo.toFixed(2)+' h '+(h0/K).toFixed(1)+' -> '+(v.h/K).toFixed(1)+' y '+(v.y/1000).toFixed(1)+' v '+v.v.toFixed(1)+' steps '+n+' | '+o.join(', '));m.S.on=true}
        return out.join('\\n')}'''));await b.close()
asyncio.run(main())
