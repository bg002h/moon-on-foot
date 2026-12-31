import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        for(w,h)in((402,874),(402,740),(402,660),(740,340)):
            b,g=await boot(p,w,h);c=await g.context.new_cdp_session(g)
            await g.evaluate("go(0,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);await g.wait_for_function('moonDebug.CT.latch',timeout=120000);await g.wait_for_timeout(1500)
            a=await g.evaluate('moonDebug.ctlAt()')
            # what is really under a finger at and around the ringed key
            r=await g.evaluate("""a=>{const o=[];for(const[x,y]of[[0,0],[0,20],[0,-20],[20,0],[-20,0],[-30,30],[25,-25]]){const e=document.elementFromPoint(a[0]+x,a[1]+y);o.push(e?.id||e?.tagName+':'+e?.parentElement?.id)}return o.join()}""",a)
            print(w,h,'key at',[round(v) for v in a],'under finger:',r);await g.screenshot(path=f'w{h}.png')
            x,y=a[0]+6,a[1]+8;await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y,'id':1}]});await c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+5,'y':y+4,'id':1}]});await g.wait_for_timeout(120);await c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});await g.wait_for_timeout(700)
            print('   released:',not await g.evaluate('!!moonDebug.CT.latch'),flush=True);await b.close()
asyncio.run(main())
