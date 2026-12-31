import asyncio,io
from t6 import *
from t170 import SET
from PIL import Image
async def main():
    async with async_playwright() as p:
        b,g=await boot(p,874,402);g.set_default_timeout(200000);await g.wait_for_function('document.getElementById("load").hidden')
        await g.tap('#golaunch');await g.wait_for_function('moonDebug.GO.ready&&moonDebug.LND.ok===2&&moonDebug.CB.ok===2');await g.evaluate(SET);await g.evaluate("moonDebug.goLaunch();to('moon');window.__w=setInterval(()=>moonDebug.xtWant(),200);1");await g.wait_for_function('moonDebug.XT.ok===2');await g.evaluate("moonDebug.xGo(1);moonDebug.xSkip();moonDebug.GO.frz=false;1");await g.wait_for_timeout(800);await g.tap('#up');await g.wait_for_function('moonDebug.OP.k===3')
        await g.evaluate("""(()=>{const m=moonDebug,gl=m.ren.getContext(),o=m.goDraw;window.bl=[];const r=requestAnimationFrame;const f=()=>{const w=gl.drawingBufferWidth,h=gl.drawingBufferHeight,b=new Uint8Array(4*w*8);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.readPixels(0,h/2|0,w,8,gl.RGBA,gl.UNSIGNED_BYTE,b);let s=0;for(let i=0;i<b.length;i+=4)s+=b[i];bl.push(s);if(bl.length<90)r(f)};r(f)})()""")
        L=[]
        for i in range(24):
            await g.evaluate("document.querySelectorAll('#opy button')[%d].click()"%(i%6));await g.wait_for_timeout(250);im=Image.open(io.BytesIO(await g.screenshot())).convert('L').crop((420,90,900,500));L.append(sum(im.histogram()[40:]))
        print('shots',L);print('frames',await g.evaluate('bl'));await b.close()
asyncio.run(main())
