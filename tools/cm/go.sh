P=../cabin/v/bin/python
F="lo0=-62 lo1=70 la0=-58 la1=72"
$P cm.py -- light=in $F w=2904 h=2860 spp=36 out=f_in.png
$P cm.py -- light=day $F w=1452 h=1430 spp=40 out=f_day.png
$P cm.py -- light=in lo0=-180 lo1=180 la0=-90 la1=90 w=2560 h=1280 spp=22 out=b_in.png
$P cm.py -- light=day lo0=-180 lo1=180 la0=-90 la1=90 w=1280 h=640 spp=30 out=b_day.png
$P cm.py -- light=in probe=1 spp=64
$P cm.py -- light=day probe=1 spp=64
$P cm.py -- light=in ctl=1 fx=22 spp=36
$P cm.py -- light=day ctl=1 fx=22 spp=36
echo ALLDONE
