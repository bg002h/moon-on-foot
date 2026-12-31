import asyncio,sys
from t6 import *
async def main():
    async with async_playwright() as p:
        v='v' in sys.argv;w,h=(402,874) if v else (874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(200000);errs=[];g.on('pageerror',lambda e:errs.append(str(e)))
        await g.wait_for_function('document.getElementById("load").hidden')
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.CB.ok===2')
        await g.evaluate("(()=>{const m=moonDebug;m.RD.cur=null;m.goView();m.goLaunch();m.CT.pz=false;m.GO.nodraw=true;let n=0;while(m.GO.ph!=='orbit'&&n++<9000){m.RD.cur=null;m.goTick(.1)}m.GO.nodraw=false})()")
        st=lambda:g.evaluate("(()=>{const m=moonDebug,O=m.OP,q=O.q;return {k:O.k,go:!!O.go,e:m.CB.e.toArray().map(v=>+v.toFixed(2)),yp:[m.S.yaw.toFixed(2),m.S.pitch.toFixed(2)],up:document.getElementById('up').textContent+(document.getElementById('up').hidden?' hidden':''),mode:document.getElementById('mode').textContent,opt:!document.getElementById('opt').hidden,f:+m.cam.f.toFixed(4),T:+m.GO.T.toFixed(1),o:O.o.map(v=>+v.toFixed(4)),held:m.cbHeld(),w:m.OP.k?m.opWhat():''}})()")
        await g.wait_for_function('moonDebug.CB.wk===2');print('seat',await st())
        await g.tap('#up');await g.wait_for_timeout(900);print('glide',await st());await g.screenshot(path='zA.png')
        await g.wait_for_function('moonDebug.OP.k===1');await g.wait_for_timeout(800);print('in',await st());await g.screenshot(path='zB.png')
        await g.tap('#hold');await g.wait_for_timeout(600);a=await st();await g.wait_for_timeout(1500);print('pause',a['T'],(await st())['T'],a['held'])
        await g.tap('#oxs');await g.wait_for_timeout(3500);print('star',await st())
        await g.tap('#up');await g.wait_for_timeout(1200);print('sext',await st());await g.screenshot(path='zC.png')
        c=await g.context.new_cdp_session(g);X,Y=w/2,h/2-60
        await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':X,'y':Y}]})
        for i in range(8):await c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':X+i*8,'y':Y+i*5}]})
        await c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});await g.wait_for_timeout(700);print('drag',await st())
        await g.tap('#hold');await g.tap('#mode');await g.wait_for_timeout(500);print('leaving',await st());await g.screenshot(path='zD.png');await g.wait_for_function('!moonDebug.OP.go');print('seat',await st())
        await g.tap('#up');await g.wait_for_function('moonDebug.OP.k===1');await g.tap('#mode');await g.wait_for_timeout(600);await g.tap('#mode');await g.wait_for_timeout(600);print('outside',await st(),await g.evaluate('moonDebug.GO.view'));await g.screenshot(path='zE.png')
        await g.tap('#mode');await g.wait_for_timeout(500);await g.wait_for_function('moonDebug.CB.wk===2')
        # float down and touch an eyepiece
        await g.evaluate("(()=>{const m=moonDebug;m.CB.e.set(.6,-.84,-.70);const v=[.765-.6,-1.31+.84,-.009];m.S.yaw=Math.atan2(v[0],-v[2]);m.S.pitch=Math.atan2(v[1],Math.hypot(v[0],v[2]))+.0})()");await g.wait_for_timeout(800);await g.screenshot(path='zF.png');await g.touchscreen.tap(w/2,h/2);await g.wait_for_timeout(400);await g.wait_for_function('moonDebug.OP.k>0');print('eyepiece',await st())
        await g.tap('#back');await g.wait_for_timeout(1500);print('map',await st(),errs);await g.screenshot(path='zG.png')
        await b.close()
asyncio.run(main())
