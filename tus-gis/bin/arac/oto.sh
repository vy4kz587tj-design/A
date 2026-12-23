# etiketi tamamlanan dersleri sırayla üretir, denetler, bütün slaytlarını toplu sayfaya çizer: bash oto.sh <deste>...
cd /home/user/a/tus-gis; export S=/tmp/claude-0/s/737002142336/scratchpad
for d in "$@"; do
  while ! grep -q "^$d eklenen" $S/ss/zincir.log; do sleep 3; done
  O=$S/oto/$d.txt; { python3 -I bin/arac/etkaz.py $d; python3 -I bin/arac/tasma.py --sil $d 2>&1 | grep -v Warn | cut -c1-900
  GN_AD_EKI=" (YENİ)" bash $S/uret.sh $d 2>&1 | grep -v "extra bytes" | cut -c1-260
  bash bin/arac/yeni.sh $d
  python3 -I bin/arac/kirli.py $S/ss $d 2>/dev/null | cut -c1-200; python3 -I -c "
import json; J=json.load(open('$S/ss/kirli_$d.json')); print('LEKE',{p:[[round(v) for v in b[:4]]+[b[4]] for b in L if b[4]>=0.35] for p,L in J.items() if any(b[4]>=0.35 for b in L)})"; } > $O 2>&1
  V=$(python3 -I $S/sl.py $d 2>/dev/null | tail -1); python3 -I -c "
import sys; L=sys.argv[1].split(','); n=30
for i in range(0,len(L),n): print(','.join(L[i:i+n]))" "$V" > $S/oto/$d.sl; i=0
  while read -r q; do i=$((i+1)); bash $S/gns.sh $d $q $S/oto/${d}_$i.png 520 5 > /dev/null 2>&1 < /dev/null; done < $S/oto/$d.sl
  echo "SAYFA $i" >> $O; echo "$d uretildi"
done
