import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p);c=await g.context.new_cdp_session(g)
        async def touch(kind,pts): await c.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':[{'x':x,'y':y,'id':i} for i,x,y in pts]})
        q="JSON.stringify({z:+moonDebug.PZ.z.toFixed(2),stick:[moonDebug.stick.x,moonDebug.stick.y].map(v=>+v.toFixed(2)),yaw:+moonDebug.S.yaw.toFixed(3)})"
        await g.evaluate("go(1).then(()=>0)");await g.wait_for_timeout(900);await g.screenshot(path='a1.png')
        async def pinch(x0,y0,x1,y1,k,steps=6,gap=0):
            await touch('touchStart',[(0,x0,y0)]);await g.wait_for_timeout(gap) if gap else None;await touch('touchStart',[(0,x0,y0),(1,x1,y1)]);mx,my=(x0+x1)/2,(y0+y1)/2
            for i in range(1,steps+1): s=1+(k-1)*i/steps;await touch('touchMove',[(0,mx+(x0-mx)*s,my+(y0-my)*s),(1,mx+(x1-mx)*s,my+(y1-my)*s)])
            await touch('touchEnd',[(1,mx+(x1-mx)*k,my+(y1-my)*k)]);await touch('touchEnd',[]);await g.wait_for_timeout(300)
        await pinch(260,300,320,380,3);print('right side pinch',await g.evaluate(q));await g.wait_for_timeout(500);await g.screenshot(path='a2.png');await g.click('#zoomb');print('reset',await g.evaluate(q))
        await pinch(150,330,250,420,2.2);print('centre pinch, both at once',await g.evaluate(q));await g.evaluate('moonDebug.setZoom(1)')
        # two thumbs: move and look at the same time must not zoom
        await touch('touchStart',[(0,86,760)]);await touch('touchStart',[(0,86,760),(1,330,600)]);
        for i in range(1,6): await touch('touchMove',[(0,86,760-9*i),(1,330-12*i,600)])
        print('two thumbs',await g.evaluate(q));await touch('touchEnd',[]);await g.wait_for_timeout(200);print('released',await g.evaluate(q))
        await g.evaluate("go(1,{rover:true}).then(()=>{moonDebug.S.chase||0})");await g.wait_for_timeout(700);await pinch(250,250,330,330,2);await g.wait_for_timeout(500);await g.screenshot(path='a3.png');print('rover',await g.evaluate(q))
        await g.evaluate("go(1,{descend:true}).then(()=>0)");await g.wait_for_function('moonDebug.CAB.ok===2',timeout=60000);print('after boarding',await g.evaluate(q));await g.evaluate('moonDebug.S.yaw=.72;moonDebug.S.pitch=-.18');await pinch(120,330,220,420,2.6);await g.wait_for_timeout(700);await g.screenshot(path='a4.png');print('cabin',await g.evaluate(q));await b.close()
asyncio.run(main())
