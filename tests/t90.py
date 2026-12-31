import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,740);g.on('console',lambda m:print('CON',m.text[:300]) if m.type in('error','warning') else None)
        for site in(0,1,3,5):
            print(await g.evaluate('''async(site)=>{const m=moonDebug,D=1/60,R=1737400,o=[];m.S.on=true;await go(site,{rover:true});m.S.gov=false;m.S.on=false;m.homeGo('cap');let last='',t=0,hi=0;const L=()=>{const v=m.rov();return m.HM.ph+' @'+t.toFixed(0)+'s v'+v.v.toFixed(0)+' vy'+v.vy.toFixed(0)+' y'+(v.y/1000).toFixed(1)+' lat'+m.S.la.toFixed(1)+' lon'+m.S.lo.toFixed(1)};
            let peri=9e9;for(let i=0;i<60*200;i++){m.move(D);t+=D;const v=m.rov();if(m.HM.ph!==last){last=m.HM.ph;o.push(L())}if(m.HM.ph==='orbit')peri=Math.min(peri,v.y);if(!isFinite(v.y))return 'NaN '+L();if(m.HM.ph==='away'&&v.y>15e5){o.push(L());break}if(m.HM.ph==='orbit'&&v.y<0){o.push('HIT '+L());break}}
            const v=m.rov(),s=m.HP.fromMoon(m.S.la,m.S.lo,v.h,v.v,v.vy,v.y),P=m.HP.plan(s,{la:28.615,lo:-80.69});o.push('end '+L()+' lowest orbit '+(peri/1000).toFixed(1)+' km; correction '+P.dvl.toFixed(1)+' m/s, days '+(P.ta/86400).toFixed(2)+' entry '+P.air.vi.toFixed(0)+' m/s g '+P.air.g.toFixed(1)+' range '+(P.air.range/1000).toFixed(0));m.homeEnd();m.S.on=true;return 'site '+site+'\\n   '+o.join('\\n   ')}''',site),flush=True)
        await b.close()
asyncio.run(main())
