# yeni ders: hazırlık → ilk üretim → sarısız etiketleri bul ve tamamla → (YENİ düzenle) üret, denetle, toplu sayfa: bash yeniders.sh <deste>...
cd /home/user/a/tus-gis; export S=/tmp/claude-0/s/737002142336/scratchpad
for d in "$@"; do t=$(date +%s); L=$S/oto/yeni_$d.txt; { bash bin/arac/hazirla.sh $d; bash $S/uret.sh $d 2>&1 | grep -v "extra bytes" | cut -c1-260
  python3 -I bin/arac/sarisiz.py $S/ss $d 2>&1 | grep -v "Warn\|extra bytes" | tail -2 | cut -c1-300 & python3 -I bin/arac/derin.py $S/ss $d 2>&1 | grep -v "Warn\|extra bytes" | tail -2 | cut -c1-300; wait
  python3 -I bin/arac/tamamla.py $S/ss $d 2>&1 | grep -v "Warn\|extra bytes" | tee -a $S/ss/zincir.log | tail -30 | cut -c1-400; } > $L 2>&1
  bash $S/oto.sh $d; python3 -I bin/arac/kesik.py $d --png $S/kesik > $S/kesik/$d.txt 2>/dev/null; echo "$d yeni ders hazır $(( $(date +%s)-t )) sn"; done
