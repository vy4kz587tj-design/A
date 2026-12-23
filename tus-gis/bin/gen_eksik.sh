#!/bin/bash
# Zamanlanmış iş (03:04 ve 12:04 TR; Gemini günlük kotası 11:00'de yenilenir):
# ters kontrol → çıkmış/banka soruları (slaytta karşılığı olanlar) → eksik üretim → ipucu onarımı → değişen PDF'ler → push.
# Araç arka plan sınırı 2 sa: Gemini adımları en çok 85 dk (timeout), PDF kurulumu her durumda yapılır.
cd "$(dirname "$0")/.."
exec 9>.kilit; flock -w 600 9 || { echo "⚠️ başka iş sürüyor (kilit), çıkılıyor"; exit 1; }
BITIS=$((SECONDS + ${SURE_DK:-85} * 60))   # SURE_DK: Gemini adımları için dakika bütçesi
kalan() { local k=$((BITIS - SECONDS)); echo $((k > 60 ? k : 60)); }
sure_var() { [ $SECONDS -lt $BITIS ]; }
yazar_var() { python3 -I -c "import sys;sys.path.insert(0,'bin');import gensoru as G;sys.exit(0 if any(not G.kota_bitti(m) for m in G.WRITERS) else 1)"; }

DECKS=($(ls qb/proto/*_part*.json qb/proto/*_bank*.json 2>/dev/null | sed -E 's#.*/(.*)_(part|bank).*#\1#' | sort -u))

if [ "${TERS:-1}" = 1 ]; then   # TERS=0: elle çalıştırmada hakem kotasını üretime sakla
  echo "▶ Ters kontrol (eski sorular, en çok 1500)..."
  timeout $(kalan) python3 -I bin/dogrula.py "${DECKS[@]}" --limit 1500 --red 2>&1 | tail -3
fi
echo "▶ Terfi (açıklamalı soru 200'e, alıştırma 150 altına inmeden)..."
python3 -I bin/terfi.py 2>&1 | tail -1

if yazar_var; then
  sure_var && { echo "▶ Çıkmış TUS + banka soruları (slaytta karşılığı olanlar)..."
    timeout $(kalan) python3 -I bin/banka_deste.py "${DECKS[@]}" --limit 300 2>&1 | tail -2; }
  for deck in "${DECKS[@]}"; do
    sure_var && yazar_var || { echo "⚠️ süre ya da yazar kotası bitti; üretim sonraki çalıştırmada sürecek"; break; }
  read nf np < <(python3 -I -c "
import json,glob
fs=glob.glob('qb/proto/${deck}_part*.json')+glob.glob('qb/proto/${deck}_bank*.json')
qs=[q for f in fs for q in json.load(open(f))]
print(max(0,200-sum(q.get('sec','full')!='practice' for q in qs)), max(0,150-sum(q.get('sec')=='practice' for q in qs)))")
  [ "$nf" -gt 0 ] || [ "$np" -gt 0 ] || continue
    [ -f "slides/${deck}.pdf" ] || continue
    echo "▶ $deck → +${nf}F +${np}P"
    timeout $(kalan) python3 -I bin/gensoru.py "$deck" --full 200 --practice 150 --batch 10 2>&1 | tail -3
  done
  sure_var && { echo "▶ İpucu onarımı..."; timeout $(kalan) python3 -I bin/onar.py "${DECKS[@]}" --limit 300 2>&1 | tail -1; }
  sure_var && { echo "▶ Şık açıklamaları (eksik olanlar)..."; timeout $(kalan) python3 -I bin/sik_aciklama.py --is 4 --sure $(( $(kalan) / 60 )) 2>&1 | tail -1; }
else
  echo "⚠️ yazar modellerin günlük kotası bitti (11:00 TR'de yenilenir); yalnız denetim + PDF"
fi

echo "▶ PDF (yalnız sorusu değişen desteler)..."
bash bin/kur.sh $(python3 -I bin/degisen.py "${DECKS[@]}")

cd /home/user/A
git add tus-gis/qb/ tus-gis/out/
git diff --cached --name-only | grep -q . && git commit -qm "$(cat <<'MSG'
Zamanlanmış iş: ters kontrol + çıkmış/banka + eksik üretim + ipucu onarımı

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_014sq2A51fS3zRwgvtM3DY6E
MSG
)" && git push -q origin claude/setup-claude-environment-1jh61r || echo "Commit yok"

echo "✅ Tamamlandı"
