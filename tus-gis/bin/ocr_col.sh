#!/bin/bash
# OCR TTS books with column splitting: crop LEFT half only (questions), skip RIGHT (explanations)
# Usage: bash bin/ocr_col.sh [name ...]
cd "$(dirname "$0")/.."
export OMP_THREAD_LIMIT=1

names="${@:-tts_an tts_fz tts_bk}"
for name in $names; do
  pdf="qb/$name.pdf"
  [ -f "$pdf" ] || { echo "SKIP $name: no PDF"; continue; }
  odir="qb/ocrc/$name"
  mkdir -p "$odir"
  pages=$(python3 -Ic "import pdfplumber; print(len(pdfplumber.open('$pdf').pages))")
  echo "$name: $pages pages → $odir (left-column OCR)"

  seq 1 $pages | xargs -P 4 -I{} bash -c '
    name="$1"; pg="$2"; odir="$3"; pdf="$4"
    out="$odir/$(printf "%04d" $pg).txt"
    [ -s "$out" ] && exit 0
    tmp="/tmp/ocrc_${name}_${pg}"
    pdftoppm -f $pg -l $pg -r 200 -gray "$pdf" "$tmp" 2>/dev/null
    img=$(ls ${tmp}*.pgm ${tmp}*.ppm ${tmp}*.png 2>/dev/null | head -1)
    [ -z "$img" ] && exit 1
    # Crop left 55% of image (questions column)
    w=$(identify -format "%w" "$img" 2>/dev/null)
    if [ -n "$w" ]; then
      cw=$((w * 55 / 100))
      convert "$img" -crop ${cw}x0+0+0 "${tmp}_left.pgm" 2>/dev/null
      if [ -f "${tmp}_left.pgm" ]; then
        tesseract "${tmp}_left.pgm" "${out%.txt}" -l tur --psm 6 2>/dev/null
      else
        tesseract "$img" "${out%.txt}" -l tur --psm 6 2>/dev/null
      fi
    else
      tesseract "$img" "${out%.txt}" -l tur --psm 6 2>/dev/null
    fi
    rm -f ${tmp}*.pgm ${tmp}*.ppm ${tmp}*.png
    echo -ne "\r$name: $pg/$5  "
  ' _ "$name" {} "$odir" "$pdf" "$pages"
  echo ""
  echo "$name: done ($(ls $odir/*.txt 2>/dev/null | wc -l) pages)"
done
