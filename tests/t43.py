import asyncio
from t6 import *
from t9 import PILOT
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);await g.evaluate(PILOT)
        for i in (0,2): print(await g.evaluate('i=>mission(i)',i))
        # another site: no recordings, and the menu says so; landscape layout; switches off are remembered
        await g.evaluate("go(1,{descend:true}).then(()=>0)");await g.wait_for_timeout(4500);await g.screenshot(path='l1.png');await g.click('#optb');await g.wait_for_timeout(400);print((await g.inner_text('#onote')));await g.click('#osub');await g.click('#octl');await g.wait_for_timeout(400);print(await g.evaluate("[localStorage['moon-subs'],localStorage['moon-ctl'],document.getElementById('ctl').hidden].join()"));await g.click('#osub');await g.click('#octl');await g.click('#optb')
        await g.evaluate("go(0,{descend:true}).then(()=>0)");await g.wait_for_timeout(3500);await g.screenshot(path='l2.png')
        # teleport while a countdown is running: it must not launch from the map
        await g.evaluate("sim(300,m=>m.FL.ph==='desc'?undefined:false);moonDebug.doAct();moonDebug.board(moonDebug.gear().find(g=>g.k==='own:lm'));1");await g.wait_for_timeout(500);await g.click('#act');await g.wait_for_timeout(1500);await g.click('#back');await g.wait_for_timeout(1500);print('map open, still on pad:',await g.evaluate('moonDebug.FL.ph'),await g.is_visible('#sub'));await g.click('#goback');await g.wait_for_timeout(600);await g.click('#up');await g.wait_for_timeout(500);print('got out:',await g.evaluate('[moonDebug.FL.on,moonDebug.CT.cd]'));await b.close()
asyncio.run(main())
