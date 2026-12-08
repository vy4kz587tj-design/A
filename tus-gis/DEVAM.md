# DEVAM — GİS soru kitabı (Arel Tıp Dönem II, 3. Ders Kurulu)

Son güncelleme: 2026-12-08

## Kullanıcı tercihleri (değişmez)
- Türkçe konuş; izin isteme, direkt yap (bypassPermissions); they/them.
- Dosyaları SendUserFile ile gönder; **her deste AYRI PDF**; PDF ≤ 60 MB (telefonda açılsın).
- **Soru çok olsun** — hedef deste başına en az 150 full + 100 practice, mümkünse daha fazla.
- Maksimum soru, kaliteli render, baştan savma yok. Sahte/şablon soru yok, cevap dağılımı A–E dengeli, slayt dışı bilgi yok.
- Kredi kısıtı: aynı anda TEK ajan; her ajan çıktısını doğrula.
- Bitince hepsini gönder (her biri ayrı PDF).
- **Limit biterse / oturum kesilirse: bu dosyadan kaldığın yerden devam et.**

## Repo / dal
- Repo: `vy4kz587tj-design/A`, dal: `claude/setup-claude-environment-1jh61r`, klasör: `tus-gis/`
- Slayt PDF'leri git'te DEĞİL (sadece `slides/txt/` commit'li). Yeni oturumda kullanıcıdan slaytları istemek gerekebilir.

## Komutlar
```bash
cd /home/user/a/tus-gis
python3 -I bin/chk_proto.py qb/proto/<dosya>.json     # "sorunlu 0" olana kadar
python3 -I bin/proto.py <deste>                        # out/SORU_<deste>.pdf
```
Gerekli paketler: reportlab, pdfplumber, pypdf, Pillow, numpy, scipy, fonttools + poppler-utils.

## Soru şeması (qb/proto/SPEC.md)
`deck, sec(full|practice), stem, o[5], a, src, tag, why, x{}, trap, p, hl, akilda`
- `hl` **slides/txt/<deste>.txt içinden BİREBİR** alınmalı (OCR bozuklukları dahil); `chk_proto.py` `slss.locate()` ile doğruluyor, eşik 0.60 ve en iyi sayfa `p` olmalı.
- Metni olmayan (sadece görsel) slayt sayfaları `hl` için kullanılamaz.
- `mb_neisseria` için dosya adı **`mbN_part*.json`** olmalı (bin/proto.py BOOKS takma adı).

## Durum tablosu
| deste | full | practice | not |
|---|---|---|---|
| mb_lab | 150 | 100 | BİTTİ (commit 9b0b41d), PDF gönderilmedi — slides/mb_lab.pdf yok |
| mb_neisseria | **177** | **0** | mbN_part1 (52) + part2 (60) + part3 (65) yazıldı, hepsi "sorunlu 0". **SIRADAKİ İŞ: practice kartları** |
| mb_ozet (mbA) | 112 | 40 | 150+100'e tamamlanacak |
| mb_enterik (mbB) | 90 | 30 | tamamlanacak |
| mb_salmonella (mbC) | 70 | 25 | tamamlanacak |
| mb_sporlu (mbS) | 150 | 78 | practice 100'e tamamlanacak |
| mb_chlamydia | 115 | 0 | Mycoplasma slayt 35–48 + 100 practice eksik |
| mb_nonferm | 42 | 100 | eski 42 full şüpheli, sıfırdan yaz; BOOKS girdisi `_yok_.json` → `mb_nonferm_part*.json` |
| bk_lipit | 60 | 0 | 330 slayt → 60 MB için İKİ PARÇA |
| fz_sindirim | 12 | 0 | |
| diğerleri | 0 | 0 | |

## Sıradaki adımlar
1. **mb_neisseria practice**: `mbN_part4.json` + `mbN_part5.json` (~60'ar, toplam ≥120 practice). `sec:"practice"`, `x`/`trap`/`akilda` opsiyonel; `why`/`p`/`hl` zorunlu. Sayfa dağılımı: part4 → s.4–29, part5 → s.31–54.
2. `python3 -I bin/proto.py mb_neisseria` → boyut kontrolü (≤60 MB; aşarsa iki parçaya böl) → SendUserFile → commit/push.
3. Sırayla tek ajanla: mb_anaerob_gn → mb_kivrik → mb_kucuk → mb_nonferm → mb_anaerop → an_pankreas → an_periton → an_arter → bk_protein → fz_salgi → fz_emilim → fz_sindirim → fz_beslenme.
4. Eski desteleri 150+100'e tamamla (yukarıdaki tablo).
5. Slaytı eksik desteler için kullanıcıdan PDF iste: fz_yapi, fz_motilite, bk_lipit, hi_bagirsak, mb_ozet, mb_enterik, mb_lab, mb_sporlu, mb_rickettsia, mb_borrelia.

## Mevcut slaytlar (slides/, 16 adet)
an_arter 61s, an_pankreas 79s, an_periton 49s, bk_protein 114s, fz_beslenme 33s, fz_emilim 45s,
fz_salgi 43s, fz_sindirim 42s, mb_anaerob_gn 57s, mb_anaerop 66s, mb_chlamydia 50s, mb_kivrik 80s,
mb_kucuk 47s, mb_neisseria 56s, mb_nonferm 47s, mb_salmonella 60s
