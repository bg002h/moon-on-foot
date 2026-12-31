import os
from PIL import Image
D='/home/claude/moon/site/data/'
def im(n,w,h):
    p=f'/home/claude/cm/{n}.png'
    try:
        i=Image.open(p).convert('RGBA');b=Image.new('RGBA',i.size,(0,0,0,255));b.alpha_composite(i);return b.convert('RGB').resize((w,h),Image.LANCZOS)
    except Exception as e:print('missing',n);return Image.new('RGB',(w,h),(90,95,92))
a=Image.new('RGB',(2048,3072))
for k in range(3):a.paste(im(f't{k+1}p',2048,1024),(0,k*1024))
a.save(D+'tun_a.jpg',quality=86)
p=Image.new('RGB',(3840,2560))
for k in range(3):
    p.paste(im(f't{k+1}f',1280,1280),(k*1280,0))
    if k:p.paste(im(f't{k+1}b',1280,1280),(k*1280,1280))
p.save(D+'tun_p.jpg',quality=88);print([os.path.getsize(D+n) for n in('tun_a.jpg','tun_p.jpg')])
