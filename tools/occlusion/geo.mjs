import * as T from '/home/claude/moon/node_modules/three/build/three.module.js';import fs from 'fs';
const V3=T.Vector3,V2=T.Vector2,M4=T.Matrix4,UP=new V3(0,1,0),D2R=Math.PI/180,vA=new V3,GO={},HM={};
const src=fs.readFileSync('/home/claude/home/svgeo.js','utf8').split('/* painted skin, bare metal')[0];
const GG=new Function('T','V3','V2','M4','UP','D2R','vA','GO','HM',src+';return GG')(T,V3,V2,M4,UP,D2R,vA,GO,HM);
const ARMS=[[22.5,4.4],[40.5,3],[45.6,3],[57.5,3],[66,3],[74,4.2],[84.2,4.2],[97.4,3.4]].map(([y,r],i)=>[16.5-6.1-(y>86?2:y>70?3.3:5.03)-.6,i%3===2?3.6:3]);
const parts={s1:GG.s1(),ring:GG.ring(),s2:GG.s2(),cone:GG.cone(),s3:GG.s3(),p0:GG.petal(0),p1:GG.petal(1),p2:GG.petal(2),p3:GG.petal(3),csm:GG.csm(),les:GG.les(),tower:GG.tower(),pad:GG.pad()};
ARMS.forEach(([l,h],i)=>parts['arm'+i]=GG.arm(l,h));
/* each group is shaded together: [parts, reach in metres] */
const groups=[[['s1'],7],[['ring'],4],[['s2'],6],[['cone'],4],[['s3'],5],[['p0','p1','p2','p3'],4],[['csm'],2.2],[['les'],2],[['tower','pad'],14],...ARMS.map((_,i)=>[['arm'+i],4])];
const o=[];for(const[k,reach]of groups){let n=0;for(const q of k)n+=parts[q].attributes.position.count;const b=Buffer.alloc(16+n*24);b.writeInt32LE(n,0);b.writeFloatLE(reach,4);let f=16;const P=new Float32Array(n*6);let i=0;for(const q of k){const p=parts[q].attributes.position.array,m=parts[q].attributes.normal.array;for(let j=0;j<p.length;j+=3){P.set([p[j],p[j+1],p[j+2],m[j],m[j+1],m[j+2]],i);i+=6}}Buffer.from(P.buffer).copy(b,16);fs.writeFileSync(`/tmp/ao_${k[0]}.bin`,b);o.push([k[0],k,k.map(q=>parts[q].attributes.position.count)])}
fs.writeFileSync('/tmp/ao.json',JSON.stringify(o));console.log(o.map(q=>q[0]+' '+q[2].reduce((a,b)=>a+b)).join(', '));
