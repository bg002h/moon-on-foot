import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p);c=await g.context.new_cdp_session(g);await g.evaluate("go(1).then(()=>0)");await g.wait_for_timeout(900)
        T=lambda k,pts:c.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[{'x':x,'y':y,'id':i} for i,x,y in pts]})
        for n,(x0,y0,x1,y1) in {'centre':(150,330,250,420),'left side':(60,300,150,400),'far-apart thumbs':(80,760,340,640)}.items():
            await T('touchStart',[(0,x0,y0),(1,x1,y1)]);mx,my=(x0+x1)/2,(y0+y1)/2
            for i in range(1,6): s=1+i*.2;await T('touchMove',[(0,mx+(x0-mx)*s,my+(y0-my)*s),(1,mx+(x1-mx)*s,my+(y1-my)*s)])
            print(n,await g.evaluate("[moonDebug.PZ.z.toFixed(2),moonDebug.stick.x.toFixed(2)].join()"));await T('touchEnd',[]);await g.wait_for_timeout(300);await g.evaluate('moonDebug.setZoom(1)')
        await b.close()
asyncio.run(main())
