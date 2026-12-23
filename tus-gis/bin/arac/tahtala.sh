# kitap PDF'i güncel desteler: yalnız tahta PDF + .goodnotes yeniden kurulur ve yapısı denetlenir (deste başına birkaç saniye)
cd /home/user/a/tus-gis; S=/tmp/claude-0/s/737002142336/scratchpad
for d in "$@"; do K=$(python3 -I -c "import sys; sys.path.insert(0,'bin'); import proto; print(proto.DECKS['$d'][1])")
  { python3 -I bin/tahta.py $d 2>&1 | grep -v "excess bytes\|extra bytes" | tail -1 | sed 's/.*BEYAZ/BEYAZ/' | cut -c1-200; python3 -I bin/gntahta.py $d 2>&1 | grep -v "excess bytes\|extra bytes" | tail -1 | sed 's/.*BEYAZ/BEYAZ/' | cut -c1-200
    python3 -I bin/arac/gnciz.py "out/BEYAZ TAHTA - $K.goodnotes" $S/ciz/$d.png 1800 - $S/gn/a.zip $S/gn/b.zip $S/gn2/neis.zip $S/gn2/fak.zip 2>&1 | cut -c1-300; } > $S/hatlog/tahta_$d.log 2>&1; done
