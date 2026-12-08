#!/bin/bash
# OCR all TTS books: tts_an, tts_fz, tts_bk → qb/ocrb/<name>/NNNN.txt
# Usage: bash bin/ocr_tts.sh [name ...]
# Default: all three TTS books
cd "$(dirname "$0")/.."
export OMP_THREAD_LIMIT=1

names="${@:-tts_an tts_fz tts_bk}"
for name in $names; do
  pdf="qb/$name.pdf"
  [ -f "$pdf" ] || { echo "SKIP $name: no PDF"; continue; }
  odir="qb/ocrb/$name"
  mkdir -p "$odir"
  pages=$(python3 -Ic "import pdfplumber; print(len(pdfplumber.open('$pdf').pages))")
  echo "$name: $pages pages → $odir"

  seq 1 $pages | xargs -P 4 -I{} bash -c '
    name="$1"; pg="$2"; odir="$3"; pdf="$4"
    out="$odir/$(printf "%04d" $pg).txt"
    [ -s "$out" ] && exit 0
    tmp="/tmp/ocr_${name}_${pg}"
    pdftoppm -f $pg -l $pg -r 170 -gray "$pdf" "$tmp" 2>/dev/null
    img=$(ls ${tmp}*.pgm ${tmp}*.ppm ${tmp}*.png 2>/dev/null | head -1)
    [ -z "$img" ] && exit 1
    tesseract "$img" "${out%.txt}" -l tur --psm 3 2>/dev/null
    rm -f ${tmp}*.pgm ${tmp}*.ppm ${tmp}*.png
    echo -ne "\r$name: $pg/$5  "
  ' _ "$name" {} "$odir" "$pdf" "$pages"
  echo ""
  echo "$name: done ($(ls $odir/*.txt 2>/dev/null | wc -l) pages OCR'd)"
done
