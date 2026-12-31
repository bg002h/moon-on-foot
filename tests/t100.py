# ramps: jumps at several speeds, sides and back, landing, splashdown, pictures
import asyncio,sys
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);g.set_default_timeout(200000)
        ready=lambda:g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=90000)
        for key in sys.argv[1].split(','):
            await g.evaluate("moonDebug.S.gov=false;go(1,{rover:true}).then(()=>0)");await ready();await g.wait_for_function('moonDebug.RV.ok===2',timeout=60000);await g.evaluate("moonDebug.homeGo('%s');1"%key)
            await g.evaluate("""(()=>{const m=moonDebug,h=m.HM,D=1/60;m.S.on=false;h.quiet=1;let n=0;while(n<60*900&&h.ph!=='earth'){const k=h.ph;h.fast=true;if(h.on)m.homeTick(D);else{for(let j=10;j>0&&h.ph===k;j--)m.move(D);if(h.ph==='away'&&m.rov().y>15e5)m.homeSpace()}n++}h.quiet=0;m.homeTick(D);h.quiet=1;
              window.put_=(i,X,w,v,dh=0,yo=0,pt=-.1)=>{const c=h.car,q=h.pairs[i];Object.assign(c,{rp:null,air:false,att:null,y:0,pt:0,v,st:0,vh:0,vy:0});[c.e,c.n]=m.rpOut(q,X,w);const H=Math.atan2(q.s,q.c)+dh;c.h=H;m.S.yaw=H+yo;m.S.pitch=pt;h.say=null;h.fast=false;const r=m.rov();r.held=false;r.burn=0;m.stick.x=m.stick.y=0;m.vert_(0);return c};return 1})()""")
            print(key,await g.evaluate("""(()=>{const m=moonDebug,h=m.HM,D=1/60,o=[];const run=(i,X,w,v,f,T=90)=>{const c=put_(i,X,w,v);let t=0,mx=0,g=0,vz=0,x0=c.e,y0=c.n;while(t<T){const a=c.air,vy=c.vy;if(f)f(c,t);m.homeTick(D);t+=D;mx=Math.max(mx,c.y);if(c.air)g=1;if(a&&!c.air){vz=vy;break}if(!isFinite(c.e+c.y+c.v))return 'NaN'}return(g?'flew ':'no flight ')+t.toFixed(1)+' s, peak '+mx.toFixed(1)+' m, touch '+vz.toFixed(1)+' m/s, v '+c.v.toFixed(0)+', away '+Math.hypot(c.e-x0,c.n-y0).toFixed(0)+' m, say '+(h.say&&h.say[0])};
              for(let i=0;i<h.pairs.length;i++)for(const w of[-12,12])for(const v of i?[77,256]:[25,36,77,150,256])o.push('pair'+i+(w<0?' 45 ':' 90 ')+v+': '+run(i,-5-v*.05,w,v,c=>{m.stick.y=-.0},90));
              {const top=(b)=>{put_(0,-2200,12,0);const c=h.car;c.h=(h.key==='cap'?-30:-90)*Math.PI/180;m.stick.y=b===1?0:-1;m.rov().held=b>0;let mx=0,t9=0;const L=h.pairs;h.pairs=[];for(let i=0;i<60*30;i++){m.homeTick(D);if(c.v>mx+.3){mx=c.v;t9=i/60}}h.pairs=L;m.rov().held=false;return (mx*3.6).toFixed(0)+' km/h at '+t9.toFixed(1)+' s'};o.push('TOP wheels '+top(0)+' | booster '+top(1)+' | both '+top(2));
              const tap=(w,hold)=>{put_(0,-1400,w,0);const c=h.car;m.stick.y=-1;let t=0,mx=0,vl=0,s0=0;while(t<120){m.rov().held=hold?!c.air:false;const a=c.air;m.homeTick(D);t+=D;if(!a&&c.air){vl=Math.hypot(c.vh,c.vy);s0=t}mx=Math.max(mx,c.y);if(a&&!c.air)break}return 'launch '+(vl*3.6|0)+' km/h, '+mx.toFixed(0)+' m high, '+(t-s0).toFixed(0)+' s, '+(h.say&&h.say[0])};for(const w of[-12,12])o.push((w<0?'45':'90')+' runway wheels: '+tap(w,0)+' || booster: '+tap(w,1))}
              o.push('back wall: '+run(0,140,12,-0,(c,t)=>{if(t===0){c.h+=Math.PI;c.v=80}},3)+' X '+m.rpIn(h.pairs[0],h.car.e,h.car.n).map(v=>v.toFixed(1)));
              o.push('side: '+run(0,40,60,0,(c,t)=>{if(t===0){c.h-=Math.PI/2;c.v=60}},3)+' X '+m.rpIn(h.pairs[0],h.car.e,h.car.n).map(v=>v.toFixed(1)));
              o.push('drive from runway middle: '+(()=>{const q=h.pairs[0];const c=put_(0,-2200,12,0);m.stick.y=-1;m.rov().held=true;let t=0;while(!c.air&&t<60){m.homeTick(D);t+=D}return 'launch at '+t.toFixed(1)+' s, '+(Math.hypot(c.vh,c.vy)*3.6|0)+' km/h'})());h.quiet=0;m.homeTick(D);return o.join('\\n  ')})()"""))
            for n,js in(('0',"put_(0,-130,0,0)"),('1',"put_(0,-60,-12,0);moonDebug.S.yaw+=.5"),('2',"(()=>{const c=put_(0,-6,12,60);for(let i=0;i<60*1.05;i++)moonDebug.homeTick(1/60)})()"),('3',"(()=>{const c=put_(0,-6,-12,90);for(let i=0;i<60*1.5;i++)moonDebug.homeTick(1/60);moonDebug.S.yaw+=.9})()"),('4',"put_(0,150,10,0,Math.PI+.35)")):
                await g.evaluate("moonDebug.HM.quiet=0;moonDebug.S.on=true;%s;moonDebug.mode2();1"%js);await g.wait_for_timeout(400);await g.screenshot(path=f'z{key}{n}.png')
        await b.close()
asyncio.run(main())
