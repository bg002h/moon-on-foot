cd /home/claude/home; node geo.mjs >/dev/null; for f in /tmp/ao_*.bin; do ./ao $f ${f%.bin}.u8; done
python3 - <<'P'
import json,zlib,base64
o={};tot=0
for n,ks,cs in json.load(open('/tmp/ao.json')):
    d=open(f'/tmp/ao_{n}.u8','rb').read();i=0
    for k,c in zip(ks,cs):
        q=bytes((v+2)//4*4 if v<250 else 255 for v in d[i:i+c]);i+=c
        # delta per corner stream
        b=bytearray(c)
        for a in range(3):
            p=0
            for j in range(a,c,3): b[j]=(q[j]-p)&255;p=q[j]
        z=zlib.compress(bytes(b[0::3]+b[1::3]+b[2::3]),9)[2:-4];o[k]=base64.b64encode(z).decode();tot+=len(z)
json.dump(o,open('/home/claude/moon/site/data/ao.json','w'),separators=(',',':'));print('bytes',tot)
P
