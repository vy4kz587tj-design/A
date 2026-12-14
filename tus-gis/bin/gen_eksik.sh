#!/bin/bash
# Eksik full sorular için Gemini + PDF build + push
set -e
cd "$(dirname "$0")/.."

DECKS=(bk_karb hi_sindirim an_dil an_karaciger an_mide hi_gelisim)

for deck in "${DECKS[@]}"; do
  python3 -I -c "
import json,glob
files=glob.glob('qb/proto/${deck}_part*.json')+glob.glob('qb/proto/${deck}_bank*.json')
full=sum(1 for f in files for q in json.load(open(f)) if q.get('sec','full')!='practice')
prac=sum(1 for f in files for q in json.load(open(f)) if q.get('sec')=='practice')
nf=max(0,200-full); np=max(0,150-prac)
if nf>0 or np>0:
    print(f'EKSIK:{deck}:{nf}:{np}')
" 2>/dev/null | while IFS=: read tag d nf np; do
    [ "$tag" = "EKSIK" ] || continue
    echo "▶ $d → +${nf}F +${np}P"
    python3 -I bin/gensoru.py "$d" --full 200 --practice 150 --batch 10
    sleep 10
  done
done

echo "▶ PDF build..."
for deck in "${DECKS[@]}"; do
  pdf="out/SORU_${deck}.pdf"
  python3 -I bin/proto.py "$deck" 2>&1 | tail -1
  size=$(stat -c%s "$pdf" 2>/dev/null || echo 0)
  if [ "$size" -gt 62914560 ]; then
    gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -dCompatibilityLevel=1.5 \
       -dPDFSETTINGS=/ebook -dColorImageResolution=150 \
       -dAutoFilterColorImages=false -dColorImageFilter=/DCTEncode -dJPEGQ=50 \
       -sOutputFile="${pdf}.gs" "$pdf" && mv "${pdf}.gs" "$pdf"
  fi
done

cd /home/user/A
git add tus-gis/qb/proto/ tus-gis/out/
git diff --cached --name-only | grep -q . && git commit -m "$(cat <<'MSG'
Gemini: eksik full soru üretimi (gecelik)

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_014sq2A51fS3zRwgvtM3DY6E
MSG
)" && git push -q origin claude/setup-claude-environment-1jh61r || echo "Commit yok"

echo "✅ Tamamlandı"
