import json,subprocess,sys
pre='window.go=async(i)=>{const m=moonDebug,s=m.SITES[i];await m.land(s.lat,s.lon,{name:s.name,site:s});m.S.drop=0;document.getElementById("hint").style.opacity=0;return [m.gear().length,m.hw().map(h=>h.g.attributes.position.count/3)]};window.near=(t,d,a,p)=>{const m=moonDebug,q=m.gear().find(g=>g.t===t),S=m.S;S.x=q.x+Math.sin(a)*d;S.z=q.z-Math.cos(a)*d;S.y=m.height(S.x,S.z)+1.7;S.yaw=a+Math.PI;S.pitch=p;S.vx=S.vz=0;return Math.round(Math.hypot(q.x,q.z))};1'
json.dump([{"js":pre}]+json.loads(sys.argv[1]),open('st.json','w'))
