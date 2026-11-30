#!/bin/bash
# Download all books and question banks in parallel
cd "$(dirname "$0")/.."
N=6  # parallel downloads

dl() {
  local name="$1" id="$2" dir="$3"
  local out="$dir/$name.pdf"
  [ -s "$out" ] && file "$out" | grep -q PDF && return 0
  for i in 1 2 3; do
    curl -sS -L --max-time 1800 -o "$out.part" \
      "https://drive.usercontent.google.com/download?id=${id}&export=download&confirm=t" 2>/dev/null
    if file "$out.part" 2>/dev/null | grep -q PDF; then
      mv "$out.part" "$out"
      echo "OK $(du -h "$out" | cut -f1) $name"
      return 0
    fi
    sleep $((i*3))
  done
  echo "FAIL $name"
  return 1
}
export -f dl

echo "=== Downloading books ==="
while read name id; do
  echo "$name $id books"
done < books_list.txt | xargs -P $N -n 3 bash -c 'dl "$@"' _

echo "=== Downloading question banks ==="
while read name id; do
  echo "$name $id qb"
done < list.txt | xargs -P $N -n 3 bash -c 'dl "$@"' _

echo "=== Done ==="
ls -la books/*.pdf 2>/dev/null | wc -l
ls -la qb/*.pdf 2>/dev/null | wc -l
