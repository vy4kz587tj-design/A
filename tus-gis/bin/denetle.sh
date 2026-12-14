#!/bin/bash
# Tüm destelerdeki soruları ters kontrolden geçirir (--red); her deste bitince sonucu commit+push eder
# (sunucu kapanırsa hakem kararları kaybolmasın). Gece göreviyle aynı kilidi kullanır.
cd "$(dirname "$0")/.."
exec 9>.kilit; flock -w 10800 9 || { echo "başka iş sürüyor"; exit 1; }
DECKS=($(ls qb/proto/*_part*.json qb/proto/*_bank*.json 2>/dev/null | sed -E 's#.*/(.*)_(part|bank).*#\1#' | sort -u))
for d in "${DECKS[@]}"; do
  python3 -I bin/dogrula.py "$d" --red "$@" 2>&1 | grep -E "^(TOPLAM|⚠️|–)" | sed "s/^/$d: /"
  git add qb/ && git diff --cached --quiet || { git commit -qm "Ters kontrol: $d

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_014sq2A51fS3zRwgvtM3DY6E" && git push -q origin claude/setup-claude-environment-1jh61r; }
done
