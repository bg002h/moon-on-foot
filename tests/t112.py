import asyncio,sys
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);g.set_default_timeout(100000)
        await g.tap('#helpb');await g.set_input_files('#hfile','/tmp/up/a11a1023114-4746.mp3');await g.wait_for_timeout(2500);print(await g.inner_text('#hmsg'))
        print('join check',await g.evaluate("""(async()=>{const f=moonDebug.UA.l[0],A=new OfflineAudioContext(1,44100,44100),ix=f.ix;const at=async(q,len)=>{const i=Math.max(0,Math.floor(q/ix.f)-4),j=Math.ceil((q+len)/ix.f)+2,x=await A.decodeAudioData(f.u.slice(ix.o[i],ix.o[j]).buffer);const o=Math.round((q-i*ix.f)*x.sampleRate);return x.getChannelData(0).slice(o,o+Math.round(len*x.sampleRate))};
          const a=await at(860,10),c=await at(865,5);let best=[-9,0];const n=8000,s=Math.round(5*44100);for(let k=-3000;k<=3000;k+=1){let z=0,p=0,q=0;for(let i=0;i<n;i+=4){const u=a[s+i+3000+k],v=c[i+3000];z+=u*v;p+=u*u;q+=v*v}const r=z/Math.sqrt(p*q);if(r>best[0])best=[r,k]}return 'corr '+best[0].toFixed(4)+' shift '+(best[1]/44.1).toFixed(2)+' ms'})()"""))
        await g.tap('#hclose');await g.evaluate("document.querySelectorAll('#chips button')[2].click()");await g.wait_for_timeout(600);await g.tap('#flyland');await g.wait_for_function("moonDebug.FL.on&&document.getElementById('load').hidden");await g.wait_for_timeout(6000)
        T="(()=>{const t=moonDebug.uaNow();return [moonDebug.RD.ctx.state,t==null?null:new Date(t*1000).toISOString().slice(11,19)+' (+'+(t/3600/24|0)+'d)',moonDebug.FL.ph,moonDebug.FL.agl&&moonDebug.FL.agl.toFixed(0),document.querySelector('#sub').hidden?'':document.querySelector('#sub').innerText.replace(/\\n/g,' / '),moonDebug.UA.n.length].join(' | ')})()"
        print('start ',await g.evaluate(T))
        await g.wait_for_timeout(33000);print('+33 s ',await g.evaluate(T))
        await g.evaluate("moonDebug.CT.pz=false;1");await g.evaluate("sim(400,m=>{m.CT.hold=null;m.CT.latch=false;return m.FL.agl>1.7?undefined:false})");await g.wait_for_timeout(3500);print('contact',await g.evaluate(T));await g.wait_for_timeout(22000);print('landed ',await g.evaluate(T));await g.screenshot(path='zk0.png')
        await g.evaluate("document.querySelector('#act').click()");await g.wait_for_timeout(3000);print('outside',await g.evaluate(T));await b.close()
asyncio.run(main())
