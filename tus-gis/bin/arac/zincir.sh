cd /home/user/a/tus-gis; S=/tmp/claude-0/s/737002142336/scratchpad
for d in "$@"; do while [ ! -s $S/ss/derin_$d.json ] || [ ! -s $S/ss/$d.json ]; do sleep 3; done; python3 -I bin/arac/tamamla.py $S/ss $d 2>&1 | grep -v "Warn\|extra bytes"; done; echo ZINCIR BITTI
