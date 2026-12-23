# deste deste: slayt okunurluğu → üretim → teslim dosyalarının kendisinin denetimi
cd /home/user/a/tus-gis; S=/tmp/claude-0/s/737002142336/scratchpad
for d in "$@"; do python3 -I bin/okunur.py $d 2>&1 | grep -v "^Syntax" | cut -c1-600; bash $S/uret.sh $d | grep -v "URETIM BITTI"; python3 -I bin/okunur.py --urun $d 2>&1 | grep -v "^Syntax" | cut -c1-600; done; echo HAT BITTI
