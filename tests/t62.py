import asyncio
from t6 import *
SN="""(()=>{const m=moonDebug,o={};const w=(p,v,d)=>{if(typeof v==='number')o[p]=+v.toPrecision(9);else if(typeof v==='string'||typeof v==='boolean')o[p]=v;else if(v&&typeof v==='object'&&d<3&&!v.isObject3D&&!v.nodeType&&!v.isTexture&&!v.isMaterial&&!(ArrayBuffer.isView(v)&&v.length>40))for(const k in v){if(Object.keys(o).length>4000)return;try{w(p+'.'+k,v[k],d+1)}catch{}}};
for(const k of['FL','CT','S'])w(k,m[k],0);for(const e of document.querySelectorAll('[id]'))if(e.children.length===0&&e.textContent.trim()&&e.textContent.length<200&&!e.closest('[hidden]'))o['#'+e.id]=e.textContent;return o})()"""
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,402,874)
        async def cmp(name):
            await g.wait_for_function('moonDebug.CT.hold&&moonDebug.CT.facing&&!moonDebug.CT.far',timeout=40000);a=await g.evaluate(SN);await g.wait_for_timeout(700);c=await g.evaluate(SN);print(name,'hold still',c.get('CT.hold'));print('   ',[f"{k}:{a.get(k)}>{c[k]}" for k in c if a.get(k)!=c[k]][:60],flush=True)
        await g.evaluate("moonDebug.CT.pz=true;go(0,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);await cmp('LANDING')
        await g.evaluate("sim(300,m=>m.FL.ph==='desc'?undefined:false);1");await cmp('LANDED')
        await b.close()
asyncio.run(main())
