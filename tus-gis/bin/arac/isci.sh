#!/bin/bash
# isci.sh : $S/kuyruk.txt'nin ilk satırındaki desteyi alır, çalışan hat sayısı 4'ün altındaysa hat.sh ile üretir; kuyruk boşken bekler
S=/tmp/claude-0/s/737002142336/scratchpad
touch $S/kuyruk.txt
while [ ! -e $S/kuyruk.dur ]; do
  n=$(pgrep -f "^bash .*/hatk?.sh " | wc -l)
  if [ -s $S/kuyruk.txt ] && [ "$n" -lt 3 ]; then
    d=$(flock $S/kuyruk.kilit bash -c "head -1 $S/kuyruk.txt; sed -i 1d $S/kuyruk.txt")
    if [[ "$d" == !* ]]; then d=${d#!}; bash $S/hatk.sh $d > $S/hatlog/$d.log 2>&1; else [ -n "$d" ] && bash $S/hat.sh $d > $S/hatlog/$d.log 2>&1; fi
  else sleep 10; fi
done
