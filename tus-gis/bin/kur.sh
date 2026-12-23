#!/bin/bash
# Verilen destelerin PDF'ini kurar; 60.000.000 baytı aşarsa önce hafif (JPEG q75, çözünürlük korunur),
# gerekirse güçlü gs sıkıştırma. Başarılıysa soru durumunu kaydeder (degisen.py).
# Kullanım: bash bin/kur.sh <deste>...   → "GÜNCEL PDF: tus-gis/out/SORU_<deste>.pdf"
cd "$(dirname "$0")/.."
LIM=60000000
gsz() {  # $1=pdf, sonra ek gs bayrakları
  local f="$1"; shift
  gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -dCompatibilityLevel=1.5 -dAutoFilterColorImages=false \
     -dColorImageFilter=/DCTEncode -dDetectDuplicateImages=true "$@" -sOutputFile="${f}.gs" "$f" && mv "${f}.gs" "$f"
}
for deck in "$@"; do
  [ -f "slides/${deck}.pdf" ] || { echo "– $deck: slayt PDF yok"; continue; }
  pdf="out/SORU_${deck}.pdf"
  once=$(stat -c%Y "$pdf" 2>/dev/null || echo 0)
  python3 -I bin/proto.py "$deck" 2>&1 | tail -1
  [ "$(stat -c%Y "$pdf" 2>/dev/null || echo 0)" -gt "$once" ] || { echo "⚠️ $deck: PDF kurulamadı (proto.py hatası), eskisi duruyor"; continue; }
  size=$(stat -c%s "$pdf" 2>/dev/null || echo 0)
  [ "$size" -gt $LIM ] && gsz "$pdf" -dDownsampleColorImages=false -dJPEGQ=75 && size=$(stat -c%s "$pdf")
  [ "$size" -gt $LIM ] && gsz "$pdf" -dPDFSETTINGS=/ebook -dColorImageResolution=150 \
      -dColorImageDownsampleThreshold=1.0 -dDownsampleColorImages=true -dJPEGQ=50 && size=$(stat -c%s "$pdf")
  if [ "$size" -gt 0 ] && [ "$size" -le $LIM ]; then
    flock .kilit_durum python3 -I bin/degisen.py --kaydet "$deck"; echo "GÜNCEL PDF: tus-gis/$pdf ($((size / 1000000)) MB)"
  else
    echo "⚠️ $deck: PDF kurulamadı ya da 60 MB üstü ($size bayt)"
  fi
done
