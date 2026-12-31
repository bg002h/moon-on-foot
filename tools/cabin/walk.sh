P=v/bin/python
$P cabin.py -- light=in eye=.72,-.55,.05 w=1024 h=512 spp=6 out=w2_t.png
$P cabin.py -- light=in eye=1.44,0,0 w=1024 h=512 spp=6 out=w1_t.png
echo DRAFT
$P cabin.py -- light=in eye=.72,-.55,.05 w=4096 h=2048 spp=18 out=w2_in.png
$P cabin.py -- light=day eye=.72,-.55,.05 w=2048 h=1024 spp=24 exp=-.7 out=w2_day.png
$P cabin.py -- light=in eye=1.44,0,0 w=3072 h=1536 spp=22 out=w1_in.png
$P cabin.py -- light=day eye=1.44,0,0 w=1536 h=768 spp=24 exp=-.7 out=w1_day.png
echo ALLDONE
