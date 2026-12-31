import sys,os
from PIL import Image
L=sys.argv[1:];o=Image.new('RGB',(1748,402*((len(L)+1)//2)))
for i,n in enumerate(L):
    if os.path.exists(f'z{n}.png'):o.paste(Image.open(f'z{n}.png').convert('RGB').resize((874,402)),(i%2*874,i//2*402))
o.save('m.png')
