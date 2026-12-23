#!/bin/bash
# ttsocr.sh <sayfa...>: TTS fizyoloji sayfalarını sütun sütun OCR'lar
S=/tmp/claude-0/s/737002142336/scratchpad/banka/ttsfz; cd $S
bir(){ n=$1; f=$(printf %03d $n); [ -s ocr/$f.txt ] && return; pdftoppm -f $n -l $n -r 200 -gray -png -singlefile indir.bin img/$f; w=$(identify -format %w img/$f.png); h=$(identify -format %h img/$f.png); : > ocr/$f.tmp
 for x in 0 1; do convert img/$f.png -crop $((w/2))x$((h*94/100))+$((x*w/2))+$((h*2/100)) +repage img/$f-$x.png; OMP_THREAD_LIMIT=1 tesseract img/$f-$x.png - -l tur --psm 4 2>/dev/null >> ocr/$f.tmp; done; mv ocr/$f.tmp ocr/$f.txt; rm -f img/$f*.png; }
export -f bir; export S; printf "%s\n" "$@" | xargs -P 2 -I{} bash -c 'cd '$S'; bir {}'; echo OCR BITTI
