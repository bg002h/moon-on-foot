import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874);g.set_default_timeout(200000)
        ready=lambda:g.wait_for_function('moonDebug.S.drive&&document.getElementById("load").hidden',timeout=90000)
        for key in('hou','cap'):
            await g.evaluate("moonDebug.S.gov=false;go(1,{rover:true}).then(()=>0)");await ready();await g.evaluate("moonDebug.homeGo('%s');1"%key)
            await g.evaluate("""(()=>{const m=moonDebug,h=m.HM,D=1/60;m.S.on=false;h.quiet=1;let n=0;while(n<60*900&&h.ph!=='earth'){const k=h.ph;h.fast=true;if(h.on)m.homeTick(D);else{for(let j=10;j>0&&h.ph===k;j--)m.move(D);if(h.ph==='away'&&m.rov().y>15e5)m.homeSpace()}n++}h.quiet=0;m.homeTick(D);return 1})()""")
            print(key,await g.evaluate("""(()=>{const m=moonDebug,h=m.HM,D=1/60;h.quiet=1;const c=h.car,v=m.rov(),o=[],h0=c.h;const rs=(a=0)=>{c.e=c.n=0;c.v=0;c.st=0;c.h=a;h.say=null;v.held=false;v.burn=0;m.stick.y=0;m.stick.x=0};
              for(const d of [0,45,90,135,180,225,270,315,h0*57.2958]){rs(d/57.2958);m.stick.y=-1;let mx=0,t2=0,br=0,vmin=0;for(let i=0;i<60*60;i++){const w=c.v;m.homeTick(D);if(c.v>mx){mx=c.v;t2=i/60}if(w>3&&c.v===0){vmin=w;}}const A='wheels '+(mx*3.6|0)+' km/h@'+t2.toFixed(0)+'s';const v0=c.v;
                rs(d/57.2958);m.stick.y=-1;v.held=true;let mb=0,tb=0,hit=0,far=0;for(let i=0;i<60*90;i++){const w=c.v;m.homeTick(D);if(c.v>mb){mb=c.v;tb=i/60}if(w>8&&c.v===0)hit=w}far=Math.hypot(c.e,c.n)/1000;v.held=false;o.push(d.toFixed(0)+'deg: '+A+(vmin?' HARDSTOP '+vmin.toFixed(1):'')+' | booster '+(mb*3.6|0)+' km/h@'+tb.toFixed(0)+'s, '+far.toFixed(0)+' km out'+(hit?' HARDSTOP '+hit.toFixed(1):''))}
              rs(h0);m.stick.y=-1;for(let i=0;i<60*8;i++)m.homeTick(D);m.stick.y=0;const e0=c.odo,v1=c.v;m.vert_(1);let n=0;while(c.v>.1&&n<9999){m.homeTick(D);n++}m.vert_(0);o.push('brake from '+(v1*3.6|0)+' in '+(n/60).toFixed(1)+' s, '+(c.odo-e0).toFixed(0)+' m');
              m.S.gov=true;rs(h0);m.stick.y=-1;v.held=true;let g=0;for(let i=0;i<60*30;i++){m.homeTick(D);g=Math.max(g,c.v)}o.push('governor '+(g*3.6).toFixed(0));m.S.gov=false;
              rs(270/57.3);c.v=300;m.stick.y=-1;v.held=true;const t=performance.now();for(let i=0;i<600;i++)m.homeTick(D);o.push('cost/frame '+((performance.now()-t)/600).toFixed(3)+' ms');v.held=false;h.quiet=0;m.homeTick(D);m.S.on=true;return o.join('\\n   ')})()"""))
            await g.wait_for_timeout(1500);await g.screenshot(path=f'e_{key}.png');await g.click('#homeb');await g.wait_for_timeout(400)
        await b.close()
asyncio.run(main())
