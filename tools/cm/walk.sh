P=../cabin/v/bin/python; A="lo0=-180 lo1=180 la0=-90 la1=90"
$P cm.py -- light=in lo0=22 lo1=62 la0=-58 la1=-22 w=880 h=792 spp=36 out=n_in.png
$P cm.py -- light=day lo0=22 lo1=62 la0=-58 la1=-22 w=440 h=396 spp=40 out=n_day.png
$P cm.py -- light=in $A eye=.6,.70,-.84 w=2560 h=1280 spp=22 out=w2_in.png
$P cm.py -- light=in $A eye=1.2,0,0 w=2560 h=1280 spp=22 out=w1_in.png
$P cm.py -- light=in $A w=2560 h=1280 spp=20 out=b2_in.png
$P cm.py -- light=day $A eye=.6,.70,-.84 w=1280 h=640 spp=26 out=w2_day.png
$P cm.py -- light=day $A eye=1.2,0,0 w=1280 h=640 spp=26 out=w1_day.png
$P cm.py -- light=day $A w=1280 h=640 spp=26 out=b2_day.png
echo ALLDONE
