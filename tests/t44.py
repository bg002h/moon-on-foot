import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);await g.evaluate("moonDebug.radioWake()");await g.evaluate("go(0,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);await g.wait_for_timeout(3600);await g.screenshot(path='l1.png');await g.click('#act');await g.wait_for_timeout(1200);await g.screenshot(path='l2.png');await b.close()
asyncio.run(main())
