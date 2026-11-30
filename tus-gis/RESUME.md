# GİS komitesi – TUS çıkmışları 2006-2026 soru bankası (devam notu)
İstek: her soru bankası/kitap taransın; yalnız Anatomi, Histoloji-Embriyoloji, Fizyoloji, Biyokimya (GİS + metabolizma). Ders ders PDF, şık şık çözüm + SS (komite slaytı > TUS kitabı).
## Durum
- [x] TÜMTUS rar (Drive 1Wv3lke-wsSL9EAVdT0oh5FSDKH_8Brgw) → qb/tumtus; bin/tt_parse.py (metin), bin/ocr_parse.py (2011 ilk, 2022 ilk OCR) → qb/tt/*.json; bin/tt_gis.py → qb/all_tt.json (ders sınırları: 2006-11 AN1-10/FHE11-20/BK21-40; 2012-23i AN1-14/FHE15-32/BK33-54; 2023s-26 AN1-13/FHE14-28/BK29-46)
- [x] Anatomi: sel/an.txt (124 soru, 12 konu) + sol/an_tt1-3.py → out/GIS Anatomi ... 124 soru.pdf (gönderildi)
- [x] Histoloji-Embriyoloji 30 soru (sel/he.txt, sol/he_tt1.py) · Fizyoloji 43 soru (sel/fz.txt, sol/fz_tt1.py) — gönderildi
- [ ] Biyokimya-Metabolizma (BK aralığı) → sel/bk.txt + sol/bk_tt*.py
- [ ] Soru bankaları (qb/*.pdf: tts_*, meditus, tusem, klinisyen, tusworld, tbk, prime, tıp akademisi, 24 deneme, vaka) → 2. aşama
- [ ] Drive'a ≤2,85 MB parçalar
## Akış
qb indir: qb/dlall.sh · ders destesi: books_list.txt (k_*) · SS kontrol: bin/sheet.py DERS 'desen' chk/x · derle: mkbank.build(...)
