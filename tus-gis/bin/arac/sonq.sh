# kuyruk: $S/oto/sonq.txt'e satır ekle ("k1_x" = yalnız okunurluk, "-u k1_x" = önce yeniden üret); sırayla koşar
S=/tmp/claude-0/s/737002142336/scratchpad; n=0; while :; do n=$((n+1)); while [ "$(wc -l < $S/oto/sonq.txt)" -lt $n ]; do sleep 3; done; L=$(sed -n "${n}p" $S/oto/sonq.txt); bash $S/son.sh $L < /dev/null; echo "$L bitti"; done
