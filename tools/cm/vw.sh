i=0; for v in "$@"; do ../cabin/v/bin/python cm.py -- light=${L:-in} spp=${SPP:-10} $v out=v_$i.png 2>&1 | grep -E "Error|error|line [0-9]" ; i=$((i+1)); done
