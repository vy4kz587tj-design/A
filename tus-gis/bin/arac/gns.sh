# tahtadaki slaytlardan verilenleri çizer (tahtada olmayan kopyaları atlar): bash gns.sh <deste> <slayt,..> <çıktı.png> [genişlik] [sütun]
cd /home/user/a/tus-gis; S=/tmp/claude-0/s/737002142336/scratchpad; rm -f $3
V=$(python3 -I $S/sl.py $1 | tail -1); L=$(python3 -I -c "import sys; v=set(sys.argv[1].split(',')); a=sys.argv[2].split(','); print(','.join(x for x in a if x in v)); y=[x for x in a if x not in v]; print('tahtada yok:',y,file=sys.stderr) if y else 0" "$V" "$2")
python3 -I $S/gnslayt.py $1 $L $3 ${4:-900} ${5:-2} 2>&1 | tail -1
