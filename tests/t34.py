import asyncio
from t6 import *
async def main():
    async with async_playwright() as p:
        b,g=await boot(p)
        for w in (1,4,10):
            print(w,await g.evaluate('''async w=>{const m=moonDebug,F=m.FL,o=[];let bad=0;for(let i=0;i<12;i++){await go(i,{descend:true});let real=0,set=w,sl=0;while(F.ph==='desc'&&real<400){if(set>1&&real>.3){F.warp=set;set=0}m.step(.0167);real+=.0167;if(F.ph==='desc'&&w>1&&real>.4&&F.warp===1&&!sl)sl=F.agl}o.push(`${F.ph==='landed'?'ok':'LOST '+F.why} ${real.toFixed(0)}s ${F.res?F.res.vv.toFixed(2):''}m/s d${F.res?F.res.d.toFixed(0):''} slow@${sl.toFixed(0)}`);if(F.on)m.doAct()}return o.join(' | ')}''',w))
        print(await g.evaluate('''async()=>{const m=moonDebug,F=m.FL;await go(2,{descend:true});m.doAct();const a=F.warp;F.warp=4;m.mode2();const s=document.getElementById('mode').hidden;let n=0;F.vz=-8;while(F.ph==='desc'&&F.warp>1&&n++<9000)m.step(.0167);return ['manual start warp',a,'button hidden',s,'back to 1x at',F.agl.toFixed(0),F.ph].join(' ')}'''))
        # buttons for real: board, look, get out, board again, launch
        await g.evaluate("go(1).then(()=>0)");await g.evaluate("(()=>{const m=moonDebug,q=m.gear().find(g=>g.t==='lm');m.S.x=q.x+6;m.S.z=q.z;m.S.y=m.height(m.S.x,m.S.z)+1.7;m.S.ground=true})()")
        await g.wait_for_timeout(700);await g.evaluate("document.getElementById('hint').style.opacity=0");await g.click('#act');await g.wait_for_timeout(1500);await g.screenshot(path='a1.png');print(await g.inner_text('#pad'))
        await g.click('#up');await g.wait_for_timeout(1500);await g.screenshot(path='a2.png');print('after',await g.evaluate("[moonDebug.FL.on,(moonDebug.S.y-moonDebug.S.g).toFixed(2),moonDebug.S.ground]"),await g.inner_text('#act'))
        await g.click('#act');await g.wait_for_timeout(600);await g.click('#act');await g.wait_for_timeout(600);print('launch',await g.evaluate('moonDebug.FL.ph'),await g.is_visible('#up'))
        await g.evaluate("go(2,{descend:true}).then(()=>0)");await g.wait_for_timeout(500);await g.click('#mode');await g.wait_for_timeout(1500);await g.screenshot(path='a3.png');await g.click('#act');await g.click('#mode');await g.wait_for_timeout(1200);await g.screenshot(path='a4.png')
        # own lander: land, step out, board, get out; then teleport while aboard and get out
        print(await g.evaluate('''async()=>{const m=moonDebug,F=m.FL,o=[];await go(7,{descend:true});sim(300,m=>m.FL.ph==='desc'?undefined:false);m.doAct();m.board(m.gear().find(g=>g.k==='own:lm'));o.push(F.ph);return o.join()}'''))
        await g.click('#up');await g.wait_for_timeout(600);print('own out',await g.evaluate("[moonDebug.FL.on,moonDebug.gear().some(g=>g.k==='own:lm')]"),await g.inner_text('#act'));await g.click('#act');await g.wait_for_timeout(400);await g.click('#back');await g.wait_for_timeout(500);await g.click('#chips button:nth-child(7)');await g.click('#land');await g.wait_for_timeout(300);await g.wait_for_function('document.getElementById("load").hidden&&moonDebug.FL.on',timeout=90000);await g.wait_for_timeout(600);print('teleported',await g.evaluate('moonDebug.FL.ph'));await g.click('#up');await g.wait_for_timeout(700);print(await g.inner_text('#wname'),await g.evaluate("[moonDebug.FL.on,moonDebug.S.ground,Math.min(...moonDebug.gear().filter(g=>g.t==='lm').map(q=>Math.hypot(q.x-moonDebug.S.x,q.z-moonDebug.S.z))).toFixed(1)]"),await g.inner_text('#act'));await b.close()
asyncio.run(main())
