import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,740)
        print(await g.evaluate('''async()=>{const m=moonDebug,D=1/60,out=[];
        for(const site of[0,1,2,4,6])for(const mode of['wheels']){m.S.gov=false;await go(site,{rover:true});m.S.on=false;const v=m.rov();m.stick.x=0;m.stick.y=mode==='thrust'?0:-1;let mx=0,alt=0,air=0,t=0,bad=0,hit={},maxvy=0,J=0,y0=v.y;
          for(;t<240;t+=D){if(mode!=='wheels')v.held=true;const lv=v.v;if(Math.hypot(v.x,v.z)>74500)break;m.move(D);J=Math.max(J,v.v-lv);if(!isFinite(v.y+v.v))bad++;mx=Math.max(mx,Math.abs(v.v));for(const q of[160,300,320,640,1000,1270])if(!hit[q]&&v.v>=q)hit[q]=t.toFixed(0);alt=Math.max(alt,v.y-v.hp);if(v.air)air+=D;maxvy=Math.max(maxvy,Math.abs(v.vy))}
          v.held=false;m.stick.y=0;let jerk=0;out.push(site+' '+mode+': max '+mx.toFixed(0)+' m/s, reached '+JSON.stringify(hit)+' ran '+t.toFixed(0)+' s, '+(Math.hypot(v.x,v.z)/1000).toFixed(0)+' km, highest '+alt.toFixed(0)+' m, in air '+(100*air/t).toFixed(0)+'%, vy '+maxvy.toFixed(0)+' end v '+v.v.toFixed(0)+' bad '+bad+' biggest shove '+(J*60/9.81).toFixed(0)+' g');m.S.on=true}
        return out.join('\\n')}'''));await b.close()
asyncio.run(main())
