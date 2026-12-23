# gözle kontrolden sonra son hat: bash son.sh [-u] <deste>...   -u: önce yeniden üretir; sonuç $S/oto/<deste>.urun, bitince "URUN BITTI"
cd /home/user/a/tus-gis; export S=/tmp/claude-0/s/737002142336/scratchpad; U=0; [ "$1" = "-u" ] && { U=1; shift; }
for d in "$@"; do rm -f $S/oto/$d.urun; while pgrep -f "oto.sh $d\$" > /dev/null; do sleep 2; done
  [ $U = 1 ] && bash $S/oto.sh $d > $S/oto/$d.uretlog 2>&1
  python3 -I bin/okunur.py --urun $d 2>&1 | grep -v "^Syntax" | cut -c1-420 > $S/oto/$d.urun.y; echo "URUN BITTI" >> $S/oto/$d.urun.y; mv $S/oto/$d.urun.y $S/oto/$d.urun; done
