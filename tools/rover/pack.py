import numpy as np,json,zlib,base64,sys
from PIL import Image
D='/home/claude/moon/site/data/'
def img(a,n,q):Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).save(D+n,quality=q,subsampling=(1 if '_c' in n else 0),optimize=True)
meta={};blob=b''
for w in('body','wheel','man'):
    c,rm,n,ao=[np.load(f'b_{w}_{k}.npy').astype(np.float32) for k in('color','rm','normal','ao')]
    img(np.clip(c,0,1)**(1/2.2),f'r_{w}_c.jpg',82)
    v=n*2-1;v=np.stack([v[...,0],v[...,2],-v[...,1]],2);L=np.linalg.norm(v,axis=2,keepdims=True);v=np.where(L>.2,v/np.maximum(L,1e-4),np.array([0,1,0]));img(v*.5+.5,f'r_{w}_n.jpg',82)
    img(np.stack([np.sqrt(np.clip(ao[...,0],0,1)),rm[...,1],rm[...,2]],2),f'r_{w}_m.jpg',74)
    z=np.load(f'm_{w}.npz');P=z['p'];part=z['part'];lo=P.min(0);hi=P.max(0);q=np.round((P-lo)/(hi-lo)*65535).astype(np.uint16);uv=np.round(np.clip(z['uv'],0,1)*65535).astype(np.uint16);nn=np.round(np.clip(z['n'],-1,1)*127).astype(np.int8)
    order=np.argsort(np.repeat(part.reshape(-1,3)[:,0],3),kind='stable');q,uv,nn,tg,part=q[order],uv[order],nn[order],z['tag'][order].astype(np.uint8),part[order]
    # wires need true normals; elsewhere the map holds them, so vertices can merge
    n2=np.where((tg==9)[:,None],nn,(nn//24)*24);key=np.concatenate([q.astype(np.int32),uv.astype(np.int32),n2.astype(np.int32),tg[:,None].astype(np.int32),part[:,None].astype(np.int32)],1);u,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.ravel()
    # keep first-use order for compact indices
    o=np.argsort(first);rk=np.empty_like(o);rk[o]=np.arange(len(o));idx=rk[inv].astype(np.uint32);f=first[o];gr=[int((part==k).sum()) for k in range(int(part.max())+1)]
    d=np.diff(idx.astype(np.int64),prepend=0);dz=((d<<1)^(d>>63)).astype(np.uint32)
    def by(a):
        a=np.ascontiguousarray(a);b=a.view(np.uint8).reshape(a.shape[0]*(a.shape[1] if a.ndim>1 else 1),a.itemsize);return b.T.tobytes()
    qd=np.diff(q[f].astype(np.int32),axis=0,prepend=0).astype(np.uint16);ud=np.diff(uv[f].astype(np.int32),axis=0,prepend=0).astype(np.uint16)
    seg=[by(qd.T.reshape(-1)),by(ud.T.reshape(-1)),nn[f].T.tobytes(),tg[f].tobytes(),by(dz)]
    meta[w]=dict(nv=len(f),ni=len(idx),lo=[round(float(x),5) for x in lo],hi=[round(float(x),5) for x in hi],groups=gr,at=len(blob));blob+=b''.join(seg);print(w,len(f),'verts',len(idx)//3,'tris',gr)
z=zlib.compress(blob,9);open(D+'rover.json','w').write(json.dumps(dict(m=meta,d=base64.b64encode(z).decode())));print('mesh',len(z)//1024,'KB')
