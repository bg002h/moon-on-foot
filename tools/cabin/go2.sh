P=v/bin/python
F="lo0=-62 lo1=72 la0=-72 la1=58"
$P cabin.py -- light=day $F w=1600 h=1552 spp=44 exp=-.7 out=f_day.png
$P cabin.py -- light=in w=3072 h=1536 spp=22 out=b_in.png
$P cabin.py -- light=day w=1536 h=768 spp=30 exp=-.7 out=b_day.png
echo ALLDONE
