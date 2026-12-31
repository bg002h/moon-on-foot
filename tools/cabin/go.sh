P=v/bin/python
F="lo0=-62 lo1=72 la0=-72 la1=58 w=3200 h=3104"
$P cabin.py -- light=in $F spp=40 out=f_in.png
$P cabin.py -- light=day $F spp=40 exp=-.7 out=f_day.png
$P cabin.py -- light=in w=4096 h=2048 spp=28 out=b_in.png
$P cabin.py -- light=day w=2048 h=1024 spp=40 exp=-.7 out=b_day.png
echo ALLDONE
