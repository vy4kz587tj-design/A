# yeni adla üretilen dosyayı eksiz ada da koyar, denetler: bash yeni.sh <deste>
cd /home/user/a/tus-gis; S=${S:-/tmp/s}; N=$(python3 -I -c "import sys; sys.path.insert(0,'bin'); import proto; print(proto.DECKS['$1'][1])" 2>/dev/null)
cp "out/BEYAZ TAHTA - $N (YENİ).goodnotes" out/.g.tmp && mv out/.g.tmp "out/BEYAZ TAHTA - $N.goodnotes"; cp "out/BEYAZ TAHTA - $N.pdf" "out/BEYAZ TAHTA - $N (YENİ).pdf"
GN_DESTE=$1 python3 -I bin/arac/gndenet.py "out/BEYAZ TAHTA - $N (YENİ).goodnotes" $S/gn/a.zip $S/gn/b.zip $S/gn2/fak.zip $S/gn2/neis.zip 2>&1 | grep -v Warn | grep -v "TAMAM *$\|✔" | tail -4
python3 -I bin/arac/tasma.py $1 2>&1 | grep -v Warn | tail -1; python3 -I bin/arac/bosalt.py $1 2>&1 | grep -v Warn | tail -1; python3 -I $S/tm/dpi.py $1 2>&1 | grep -v Warn | tail -2; ls -la out/ | grep "$N (YENİ)" | awk '{print $5}'
