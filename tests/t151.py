import asyncio,sys
from t6 import *
async def main():
    async with async_playwright() as p:
        w,h=(402,874) if 'v' in sys.argv[2:] else (874,402)
        b,g=await boot(p,w,h);g.set_default_timeout(150000);await g.wait_for_function('document.getElementById("load").hidden')
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2&&moonDebug.CB.ok===2');await g.evaluate("moonDebug.CT.pz=false;moonDebug.goView();1");await g.wait_for_function('moonDebug.CB.wk!==1&&moonDebug.CB.wk!==0');print('float',await g.evaluate("moonDebug.CB.wk"));await g.wait_for_timeout(800)
        await g.evaluate("window.look=(y,p,e,z=1)=>{const m=moonDebug;m.S.yaw=y/57.3;m.S.pitch=p/57.3;m.CB.e.set(...(e||[0,0,0]));m.setZoom(z)};1")
        # steer with the stick itself: seat to seat, down through the gap, up the tunnel
        await g.evaluate("""(()=>{const m=moonDebug,C=m.CB,D=57.3;window.fly=(y,p,sx,sy,sec)=>{m.S.yaw=y/D;m.S.pitch=p/D;C.back=null;m.stick.x=sx;m.stick.y=-sy;for(let i=0;i<sec*60;i++)m.cbMove(1/60);m.stick.x=m.stick.y=0;return C.e.toArray().map(v=>v.toFixed(2)).join()};return 1})()""")
        for n,a in(('right to the far seat','0,0,1,0,4'),('back to the middle','0,0,-1,0,1.2'),('nose toward the panel','0,0,0,1,2'),('look down-forward and go','0,-55,0,1,3'),('level, into the tunnel','0,0,0,1,4'),('back out','0,0,0,-1,3'),('look up and go','0,75,0,1,4'),('home','-90,0,0,1,3'),('into the wall','-90,0,0,1,3'),('window','60,45,0,1,3')): print(n,await g.evaluate(f"fly({a})"))
        print(await g.evaluate("(()=>{const C=moonDebug.CB;let bad=0,R=n=>{let q=[0,0,0];return q};C.e.set(0,0,0);let mn=[9,9,9],mx=[-9,-9,-9];for(let k=0;k<400;k++){fly(Math.random()*360,Math.random()*180-90,Math.random()*2-1,Math.random()*2-1,.7);C.e.toArray().forEach((v,i)=>{mn[i]=Math.min(mn[i],v);mx[i]=Math.max(mx[i],v);if(!isFinite(v))bad++})}return 'random walk '+mn.map(v=>v.toFixed(2))+' to '+mx.map(v=>v.toFixed(2))+' bad '+bad})()"))
        # a real thumb on the stick, then a control while deep in the tunnel and one from the middle seat
        await g.evaluate("moonDebug.CB.e.set(0,0,0);moonDebug.S.yaw=0;moonDebug.S.pitch=0;1");cd=await g.context.new_cdp_session(g);P=lambda t,x,y:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y}] if t!='touchEnd' else []})
        await P('touchStart',86,760);await P('touchMove',128,760);await g.wait_for_timeout(2500);await P('touchEnd',0,0);print('thumb',await g.evaluate("moonDebug.CB.e.toArray().map(v=>v.toFixed(2)).join()+' yaw '+moonDebug.S.yaw.toFixed(2)"))
        await g.evaluate("moonDebug.CT.pz=true;moonDebug.goLaunch();moonDebug.RD.cur=null;moonDebug.GO.T=41;moonDebug.GO.ph='sic';moonDebug.mode2();1");await g.wait_for_function("moonDebug.CB.latch");await g.wait_for_timeout(2500);print('from the middle: stops',await g.evaluate("moonDebug.CB.f+' '+moonDebug.CB.hold"));await g.screenshot(path='zq0.png');await g.tap('#hold')
        await g.evaluate("moonDebug.CB.e.set(.6,-.73,-1.0);moonDebug.RD.cur=null;moonDebug.GO.T=119.5;moonDebug.S.yaw=0;moonDebug.S.pitch=0;1");await g.wait_for_function("moonDebug.CB.f==='lvRates'",timeout=60000);await g.wait_for_timeout(2500);print('from the tunnel: no stop',await g.evaluate("moonDebug.CB.f+' '+moonDebug.CB.hold+' '+moonDebug.GO.T.toFixed(0)+' '+moonDebug.CB.s.lvRates"));await g.screenshot(path='zq1.png')
        await g.tap('#mode');await g.wait_for_timeout(600);print('outside',await g.evaluate("moonDebug.CB.e.length()+' '+document.querySelector('#stick').style.visibility"));await g.tap('#back');await g.wait_for_timeout(500);print('map',await g.evaluate("[moonDebug.CB.wk,moonDebug.CB.ok,moonDebug.S.on].join()"))
        await b.close()
asyncio.run(main())
