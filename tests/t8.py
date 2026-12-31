import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        for i in (0,1,2,3,4,5,6,8,9,11):
            print(i,await g.evaluate('''async i=>{const m=moonDebug;await go(i,{descend:true});const h0=Math.round(m.FL.o.r[1]-1737400);let mt=0,mn=1e9;const ph=sim(400,m=>{if(m.FL.ph!=='desc')return false;mn=Math.min(mn,m.FL.agl)});const r=m.FL.res||{};return [m.S.name,ph,m.FL.why||'',Math.round(m.FL.t)+'s',JSON.stringify(r,(k,v)=>typeof v==='number'?+v.toFixed(2):v),'tg slope'].join(' | ')}''',i))
        # manual: take over at 150 m, crude pilot
        print('manual',await g.evaluate('''async()=>{const m=moonDebug;await go(2,{descend:true});m.FL.why='';sim(300,m=>m.FL.agl<260&&m.FL.tgo<40?false:undefined);const a0=[m.FL.agl,m.FL.hv,m.FL.vv].map(v=>+v.toFixed(1));m.doAct();const ph=sim(300,m=>{if(m.FL.ph!=='desc')return false;const w=m.FL.agl>60?-5:m.FL.agl>12?-2.2:-.9;m.setVert(m.FL.vz>w+.2?-1:m.FL.vz<w-.2?1:0)});m.setVert(0);return [a0,ph,m.FL.why,JSON.stringify(m.FL.res)]}'''))
        print('crash',await g.evaluate('''async()=>{const m=moonDebug;await go(2,{descend:true});sim(80);m.doAct();const ph=sim(200,m=>{if(m.FL.ph!=='desc')return false;m.setVert(-1)});m.setVert(0);return [ph,m.FL.why]}'''))
        await b.close()
asyncio.run(main())
