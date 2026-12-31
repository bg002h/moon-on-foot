import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p);await g.evaluate("moonDebug.radioWake()")
        await g.evaluate("go(0,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);await g.evaluate("sim(300,m=>m.FL.ph==='desc'?undefined:false);1");await g.wait_for_timeout(1500)
        q="JSON.stringify([moonDebug.FL.on,moonDebug.FL.ph,moonDebug.RD.ph,moonDebug.RD.b,moonDebug.RD.wait&&[moonDebug.RD.wait[0],moonDebug.RD.wait[1]-performance.now()|0],!!moonDebug.RD.cur,document.getElementById('sub').innerText])"
        print(await g.evaluate(q));await g.wait_for_timeout(9000);print(await g.evaluate(q));await g.click('#act')
        for i in range(5): await g.wait_for_timeout(700);print(await g.evaluate(q))
        await b.close()
asyncio.run(main())
