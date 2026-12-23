# deste deste: soru denetimi → tahta PDF → GoodNotes → denetimler
cd /home/user/a/tus-gis; S=/tmp/claude-0/s/737002142336/scratchpad
for d in "$@"; do
  t=$(date +%s); K=$(python3 -I -c "import sys; sys.path.insert(0,'bin'); import proto; print(proto.DECKS['$d'][1])")
  python3 -I bin/soru.py $d 2>&1 | head -1 | cut -c1-150
  python3 -I bin/kitap.py $d 2>&1 | tail -2 | cut -c1-200 && python3 -I bin/gntahta.py $d 2>&1 | tail -1 | cut -c1-200
  python3 -I bin/denet.py $d 2>&1 | tail -1 | cut -c1-200; python3 -I bin/arac/gnciz.py "out/BEYAZ TAHTA - $K.goodnotes" $S/ciz/$d.png 1800 - $S/gn/a.zip $S/gn/b.zip $S/gn2/neis.zip $S/gn2/fak.zip 2>&1 | cut -c1-400
  ls -la "out/BEYAZ TAHTA - $K.pdf" "out/BEYAZ TAHTA - $K.goodnotes" | awk '{printf "%.1f MB  ", $5/1e6}'; echo "| $d $(( $(date +%s)-t )) sn"
  for e in pdf goodnotes; do [ "$(stat -c %Y "out/BEYAZ TAHTA - $K.$e" 2>/dev/null || echo 0)" -ge "$t" ] || echo "!! ESKİ DOSYA KALDI: $K.$e"; done
done; echo URETIM BITTI
