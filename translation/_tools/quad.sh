#!/bin/bash
# usage: quad.sh first last -> pg/q_N.png (4 pages per image at 85dpi)
P="/root/.claude/uploads/f065d6dd-19df-5a2b-945d-ef13dcec1577/081184e5-e8570714ac0a3d5213241157ec4665c1-1-710_compressed.pdf"
D=/tmp/claude-0/s/679074698787/scratchpad/pg
rm -f $D/q-*.png
pdftoppm -f $1 -l $2 -r 85 -gray -png "$P" $D/q
for ((n=$1;n<=$2;n+=4)); do
  fs=""; for ((k=n;k<n+4&&k<=$2;k++)); do f=$(printf "%s/q-%03d.png" $D $k); [ -f $f ] && fs="$fs $f"; done
  montage $fs -tile 4x1 -geometry +3+0 $D/q_$n.png
done
ls $D/q_*.png
