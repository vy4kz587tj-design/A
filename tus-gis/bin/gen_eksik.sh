#!/bin/bash
# Gecelik: eski soruları ters kontrol et (elenenleri çıkar) → eksikleri Gemini'ye yazdır
# (her yeni soru da ters kontrolden geçer) → değişen destelerin PDF'ini kur → push
cd "$(dirname "$0")/.."
exec 9>.kilit; flock -w 10800 9 || { echo "başka iş sürüyor, çıkılıyor"; exit 1; }

DECKS=($(ls qb/proto/*_part*.json qb/proto/*_bank*.json 2>/dev/null | sed -E 's#.*/(.*)_(part|bank).*#\1#' | sort -u))

echo "▶ Ters kontrol (eski sorular, gece başına 1500)..."
python3 -I bin/dogrula.py "${DECKS[@]}" --limit 1500 --red 2>&1 | tail -3

for deck in "${DECKS[@]}"; do
  read nf np < <(python3 -I -c "
import json,glob
fs=glob.glob('qb/proto/${deck}_part*.json')+glob.glob('qb/proto/${deck}_bank*.json')
qs=[q for f in fs for q in json.load(open(f))]
print(max(0,200-sum(q.get('sec','full')!='practice' for q in qs)), max(0,150-sum(q.get('sec')=='practice' for q in qs)))")
  [ "$nf" -gt 0 ] || [ "$np" -gt 0 ] || continue
  [ -f "slides/${deck}.pdf" ] || continue
  echo "▶ $deck → +${nf}F +${np}P"
  python3 -I bin/gensoru.py "$deck" --full 200 --practice 150 --batch 10 2>&1 | tail -3
  sleep 10
done

echo "▶ İpucu onarımı (doğru şıkkı belirgin uzun sorular, gece başına 300; geçmezse orijinal kalır)..."
python3 -I bin/onar.py "${DECKS[@]}" --limit 300 2>&1 | tail -1

echo "▶ PDF build (yalnız sorusu değişen desteler)..."
for deck in $(python3 -I bin/degisen.py "${DECKS[@]}"); do
  pdf="out/SORU_${deck}.pdf"
  python3 -I bin/proto.py "$deck" 2>&1 | tail -1
  size=$(stat -c%s "$pdf" 2>/dev/null || echo 0)
  if [ "$size" -gt 62914560 ]; then
    gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -dCompatibilityLevel=1.5 \
       -dPDFSETTINGS=/ebook -dColorImageResolution=150 \
       -dAutoFilterColorImages=false -dColorImageFilter=/DCTEncode -dJPEGQ=50 \
       -sOutputFile="${pdf}.gs" "$pdf" && mv "${pdf}.gs" "$pdf"
  fi
  size=$(stat -c%s "$pdf" 2>/dev/null || echo 0)
  if [ "$size" -gt 0 ] && [ "$size" -le 62914560 ]; then
    python3 -I bin/degisen.py --kaydet "$deck"; echo "GÜNCEL PDF: tus-gis/$pdf"
  fi
done

cd /home/user/A
git add tus-gis/qb/ tus-gis/out/
git diff --cached --name-only | grep -q . && git commit -qm "$(cat <<'MSG'
Gecelik: ters kontrol + eksik soru üretimi + ipucu onarımı

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_014sq2A51fS3zRwgvtM3DY6E
MSG
)" && git push -q origin claude/setup-claude-environment-1jh61r || echo "Commit yok"

echo "✅ Tamamlandı"
