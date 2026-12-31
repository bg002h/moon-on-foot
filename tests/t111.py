import asyncio,sys
from t6 import *
JS="""(()=>{const m=moonDebug,o=[];let f=performance.now();const real=performance.now.bind(performance);performance.now=()=>f;m.CT.pz=false;let last=null,ua=null,cs=0,cg=0;const D=1/60;let n=0;const L=()=>m.FL.agl;
 while(n++<60*420&&m.FL.on&&(m.FL.ph==='desc'||m.FL.ph==='landed')){m.CT.hold=null;m.CT.latch=false;m.step(D);f+=1000*D;m.radioTick();const c=m.RD.cur;const id=c?Object.entries(m.RADIO[c.b].c).find(e=>e[1]===c.c)[0]:null;if(id!==last){if(id)o.push(id+'@'+(L()==null?'-':L().toFixed(1))+'m t'+(n/60|0));last=id}if(m.FL.ph==='landed'){if(!cg)cg=n;if(n-cg>60*32)break}}
 performance.now=real;return m.FL.b+': '+o.join(', ')+' | landed t'+(cg/60|0)})()"""
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);g.set_default_timeout(100000)
        names=await g.evaluate("moonDebug.SITES?moonDebug.SITES.map(s=>s.n):null")
        idx=await g.evaluate("[...document.querySelectorAll('#chips button')].map((x,i)=>i+':'+x.textContent)");print(idx)
        for i in map(int,sys.argv[1].split(',')):
            await g.evaluate(f"go({i},{{descend:true}}).then(()=>0)");await g.wait_for_function("moonDebug.FL.on&&document.getElementById('load').hidden");print(await g.evaluate(JS),flush=True)
            print('  step out:',await g.evaluate("""(()=>{const m=moonDebug;let f=performance.now();const real=performance.now.bind(performance);performance.now=()=>f;document.querySelector('#act').click();let r=[],l=null;for(let n=0;n<60*30;n++){f+=1000/60;m.radioTick();const id=m.RD.cur?Object.entries(m.RADIO[m.RD.cur.b].c).find(e=>e[1]===m.RD.cur.c)[0]:null;if(id!==l){if(id)r.push(id+'@'+(n/60).toFixed(1));l=id}}performance.now=real;return r.join()+' '+m.FL.on})()"""))
        await b.close()
asyncio.run(main())
