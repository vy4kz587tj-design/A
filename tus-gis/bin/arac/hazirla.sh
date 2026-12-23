#!/bin/bash
# hazirla.sh <deste>... : slayt metni (yoksa) → kalem izi temizliği → resim yazısı tazeleme
cd /home/user/a/tus-gis; S=/tmp/claude-0/s/737002142336/scratchpad
for d in "$@"; do t=$(date +%s)
  [ -f slides/txt/$d.txt ] || python3 -I bin/metin.py slides/$d.pdf $d 2>&1 | tail -1 | cut -c1-150
  python3 -I bin/fosforsil.py $d 2>&1 | grep -v Syntax | tail -2 | cut -c1-200
  python3 -I $S/ocrart.py $d 2>&1 | tail -1 | cut -c1-200; echo "| $d hazır $(( $(date +%s)-t )) sn"
done; echo HAZIRLIK BITTI
