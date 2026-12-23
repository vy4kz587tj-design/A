# deste deste: soru denetimi → tahta PDF → GoodNotes → denetimler
cd /home/user/a/tus-gis; S=/tmp/claude-0/s/737002142336/scratchpad
for d in "$@"; do
  t=$(date +%s); K=$(python3 -I -c "import sys; sys.path.insert(0,'bin'); import proto; print(proto.DECKS['$d'][1])")
  python3 -I bin/soru.py $d 2>&1 | head -1 | cut -c1-150
  python3 -I bin/kitap.py $d 2>&1 | tail -2 | cut -c1-200 && python3 -I bin/gntahta.py $d 2>&1 | tail -1 | cut -c1-200
  python3 -I bin/denet.py $d 2>&1 | tail -1 | cut -c1-200; python3 -I $S/gndenet.py "out/BEYAZ TAHTA - $K.goodnotes" 2>&1 | tail -2 | cut -c1-200
  ls -la "out/BEYAZ TAHTA - $K.pdf" "out/BEYAZ TAHTA - $K.goodnotes" | awk '{printf "%.1f MB  ", $5/1e6}'; echo "| $d $(( $(date +%s)-t )) sn"
done; echo URETIM BITTI
