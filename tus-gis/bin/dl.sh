#!/bin/bash
# dl.sh <drive_file_id> <out.pdf>  — public-link direct download (bypasses the 10 MB connector limit)
id="$1"; out="$2"
[ -s "$out" ] && file "$out" | grep -q PDF && { echo "have $out"; exit 0; }
for i in 1 2 3; do
  curl -sS -L --max-time 1800 -o "$out.part" "https://drive.usercontent.google.com/download?id=${id}&export=download&confirm=t" && \
  file "$out.part" | grep -q PDF && { mv "$out.part" "$out"; echo "ok $(du -h "$out" | cut -f1) $out"; exit 0; }
  echo "retry $i for $id: $(file "$out.part" | cut -c1-120)"; sleep $((i*5))
done
exit 1
