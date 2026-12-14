#!/bin/bash
# Tüm destelerdeki soruları ters kontrolden geçirir (limitsiz, --red); gece göreviyle aynı kilidi kullanır.
cd "$(dirname "$0")/.."
exec 9>.kilit; flock -w 10800 9 || { echo "başka iş sürüyor"; exit 1; }
DECKS=($(ls qb/proto/*_part*.json qb/proto/*_bank*.json 2>/dev/null | sed -E 's#.*/(.*)_(part|bank).*#\1#' | sort -u))
python3 -I bin/dogrula.py "${DECKS[@]}" --red "$@"
