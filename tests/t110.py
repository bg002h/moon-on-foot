import asyncio,sys
from t6 import *
async def main():
    async with async_playwright() as p:
        for w,h,t in((402,874,'p'),(874,402,'l')):
            b,g=await boot(p,w,h);await g.wait_for_function('document.getElementById("load").hidden',timeout=60000)
            await g.screenshot(path=f'zj{t}0.png');await g.tap('#helpb');await g.wait_for_timeout(500);await g.screenshot(path=f'zj{t}1.png')
            print(t,await g.evaluate("[document.documentElement.scrollWidth,document.querySelector('#hbody').scrollWidth,document.querySelector('#hbody').clientWidth].join()"))
            await g.tap('#hmis button:nth-child(4)');await g.evaluate("document.querySelector('#hbody').scrollTop=9999");await g.wait_for_timeout(200);await g.screenshot(path=f'zj{t}2.png')
            if t=='p':
                for f in('a15a1042610.mp3','weird name.mp3','bad.mp3'):
                    await g.set_input_files('#hfile',f'/tmp/up/{f}');await g.wait_for_timeout(1500)
                    if f.startswith('weird'):
                        await g.fill('#haskt','nope');await g.tap('#haskb');print(await g.inner_text('#hmsg'));await g.fill('#haskt','110:28:38');await g.tap('#haskb');await g.wait_for_timeout(800)
                    print(f,'->',await g.inner_text('#hmsg'))
                await g.evaluate("document.querySelector('#hadd').scrollIntoView()");await g.screenshot(path='zjp3.png')
                await g.reload();await g.wait_for_function('window.moonDebug&&moonDebug.UA.l.length>1',timeout=60000);print('after reload',await g.evaluate("moonDebug.UA.l.map(f=>f.n+' '+f.b+' '+f.s+' '+f.d.toFixed(1)).join(' | ')"))
            await b.close()
asyncio.run(main())
