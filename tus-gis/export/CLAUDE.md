# Kullanici Tercihleri ve Proje Hafizasi

## Kullanici
- Turkce konus
- Izin isteme, direkt yap (bypassPermissions)
- Dosyalari SendUserFile ile gonder
- PDF telefonda acilabilir olsun (<=60 MB)
- Maksimum soru sayisi, kaliteli render, bastan savma yapma
- they/them pronouns

## Ana Proje: GIS Komitesi TUS Soru Kitabi
- Repo: `vy4kz587tj-design/A` → branch `claude/setup-claude-environment-1jh61r` → klasor `tus-gis/`
- Arel Donem II, 3. Ders Kurulu (GIS), Tusdata TTS tarzi tek kitap
- Dersler: Anatomi, Histoloji, Embriyoloji, Fizyoloji, Biyokimya, Mikrobiyoloji, Panel
- Son build: GIS_v22c.pdf (34 MB, ~3129 soru)

### Pipeline
- `python3 -I bin/mkall.py "GIS_vNN.pdf"` → tek PDF
- `bin/td.py` — Tusdata tarzi renderer (ReportLab, A4, 2 sutun, kremsi arka plan, kirmizi aksan)
- `bin/tus.py` — Font registry, draw/wrap, SS kirpma (kirmizi kutu + ok)
- `bin/bank_gis.py` — GIS filtresi (regex + Jaccard >=0.62 dedupe)
- `bin/mkbank.py` — Soru bankasi derleyici
- Ghostscript sikistirma: `gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -dCompatibilityLevel=1.5 -dPDFSETTINGS=/ebook -dColorImageResolution=150 -dColorImageDownsampleThreshold=1.0 -dDownsampleColorImages=true -dAutoFilterColorImages=false -dColorImageFilter=/DCTEncode -dJPEGQ=50 -dDetectDuplicateImages=true`
- Gerekli paketler: reportlab pdfplumber pypdf Pillow numpy scipy; sistem: poppler-utils tesseract-ocr tesseract-ocr-tur ghostscript qpdf liberation-fonts-common

### Soru Kaynaklari
- 1273 TUS cikmis (all_tt.json, 2006-2026)
- 6498 banka sorusu (banks/*.json) → 2345 GIS adayi (bank_cand.json)
- 38 komite slayti (k_an_*, k_hi_*, k_fz_*, k_bk_*, k_mb_*, k_em_*)
- 22 TUS kitabi (books/)
- 91 Netter flash card, 23 MB final, 84 sinav sorusu (sol/exam/)

### Google Drive ID'leri
- TUMTUS RAR: `1Wv3lke-wsSL9EAVdT0oh5FSDKH_8Brgw`
- Cikmis Sorular klasoru: `1-3QM--mfy42xXK6NJrS9bNcjWXhZA7yO`
- Soru bankalari: list.txt (22 PDF), kitaplar: books_list.txt (58 PDF + slayt)

### Ozel Skill'ler
- `slayt-soru-pdf-meditus` — Slayttan Meditus formati soru PDF uret (sari fosfor, renkli alti cizgi, kirmizi ok SS)
- `github-beceri-kutuphanesi` — 7 GitHub paketinden ~540 beceri (ECC, Superpowers, gstack, REA, OmniRoute, 9Router, MoneyPrinterTurbo)

### Export
- `tus-gis/export/EXPORT.md` — tam dokumantasyon, Drive ID'leri, pipeline, tercihler
- `tus-gis/export/.claude/` — settings + skill dosyalari

### Turkce Unicode
- `unicodedata.normalize("NFC", s).replace("I","I").replace("i","i").lower()` ile fold
- ValueError fix: `ai = "ABCDE".index(ans) if ans in "ABCDE" else 0`
