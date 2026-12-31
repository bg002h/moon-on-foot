P=../cabin/v/bin/python
$P tun.py -- eye=.6,2.0,-.72 patch=f w=1280 spp=22 out=t2f.png
$P tun.py -- eye=.6,.75,-.72 patch=f w=1280 spp=22 out=t1f.png
$P tun.py -- eye=.6,2.95,-.72 patch=f w=1280 spp=22 out=t3f.png
$P tun.py -- eye=.6,2.95,-.72 patch=b w=1280 spp=22 out=t3b.png
$P tun.py -- eye=.6,2.0,-.72 patch=b w=1280 spp=22 out=t2b.png
$P tun.py -- eye=.6,.75,-.72 w=2048 spp=20 out=t1p.png
$P tun.py -- eye=.6,2.0,-.72 w=2048 spp=20 out=t2p.png
$P tun.py -- eye=.6,2.95,-.72 w=2048 spp=20 out=t3p.png
echo ALLDONE
