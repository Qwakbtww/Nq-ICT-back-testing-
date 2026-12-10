#!/bin/bash
# usage: pairs.sh firstPDF lastPDF  -> pg/pair_N.png (two pages side-by-side)
P="/root/.claude/uploads/f065d6dd-19df-5a2b-945d-ef13dcec1577/081184e5-e8570714ac0a3d5213241157ec4665c1-1-710_compressed.pdf"
D=/tmp/claude-0/s/679074698787/scratchpad/pg
pdftoppm -f $1 -l $2 -r 100 -gray -png "$P" $D/p
for ((n=$1;n<=$2;n+=2)); do
  a=$(printf "%s/p-%03d.png" $D $n); b=$(printf "%s/p-%03d.png" $D $((n+1)))
  [ -f "$b" ] || b=""
  montage $a $b -tile 2x1 -geometry +4+0 $D/pair_$n.png
done
