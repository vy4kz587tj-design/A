#!/bin/bash
# Tüm desteler için Gemini ile 200 full + 150 practice soru üret, PDF üret, gönder
set -e
cd "$(dirname "$0")/.."

DECKS=(
  fz_beslenme fz_salgi fz_yapi fz_motilite fz_sindirim fz_emilim
  bk_protein bk_lipit
  hi_bagirsak
  an_periton an_arter an_pankreas
  mb_ozet mb_enterik mb_salmonella mb_lab mb_anaerob_gn mb_kivrik mb_kucuk
  mb_nonferm mb_neisseria mb_anaerop mb_sporlu mb_chlamydia mb_rickettsia mb_borrelia
)

for deck in "${DECKS[@]}"; do
  echo "==============================="
  echo "▶ $deck"
  python3 -I bin/gensoru.py "$deck" --full 200 --practice 150 --batch 15
  python3 -I bin/proto.py "$deck" 2>&1 | tail -1
  # 60MB üzerindeyse sıkıştır
  pdf="out/SORU_${deck}.pdf"
  size=$(stat -c%s "$pdf" 2>/dev/null || echo 0)
  if [ "$size" -gt 62914560 ]; then
    echo "  ⚡ Sıkıştırılıyor..."
    gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -dCompatibilityLevel=1.5 \
       -dPDFSETTINGS=/ebook -dColorImageResolution=150 \
       -dAutoFilterColorImages=false -dColorImageFilter=/DCTEncode -dJPEGQ=50 \
       -sOutputFile="${pdf}.gs" "$pdf" && mv "${pdf}.gs" "$pdf"
    echo "  ✅ Sıkıştırıldı: $(du -h $pdf | cut -f1)"
  fi
  echo "✅ $deck tamamlandı: $(du -h $pdf | cut -f1)"
done

echo ""
echo "🎉 Tüm desteler tamamlandı!"
cd ..
git add tus-gis/qb/proto/ tus-gis/out/
git commit -m "Gemini: tüm desteler 200F+150P" \
  -m "Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_014sq2A51fS3zRwgvtM3DY6E"
git push -q origin claude/setup-claude-environment-1jh61r
echo "✅ Git push tamamlandı"
