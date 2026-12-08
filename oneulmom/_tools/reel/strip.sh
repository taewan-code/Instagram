#!/bin/bash
# strip.sh <video> <out.jpg> [times...]
F=$1; O=$2; shift 2; ts=${@:-"0.5 2 3.5 5 7"}
rm -f /tmp/g/s_*.png; i=0
for t in $ts; do ffmpeg -v error -y -ss $t -i "$F" -frames:v 1 -vf scale=216:-1 /tmp/g/s_$(printf %02d $i).png; i=$((i+1)); done
python3 -c "
import glob
from PIL import Image
fs=sorted(glob.glob('/tmp/g/s_*.png')); ims=[Image.open(f) for f in fs]
c=Image.new('RGB',(216*len(ims),ims[0].height)); [c.paste(m,(k*216,0)) for k,m in enumerate(ims)]; c.save('$O')"
