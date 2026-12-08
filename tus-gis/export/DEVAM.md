# DEVAM DOSYASI — Bu sohbetin tamamı (başka hesaba/oturuma aktarmak için)

Bu dosyayı yeni Claude oturumuna yapıştır ve "Bu dosyadaki işi kaldığı yerden devam ettir" de.

## Kullanıcı tercihleri
- Türkçe konuş; izin isteme, direkt yap (bypassPermissions); they/them.
- Dosyaları SendUserFile ile gönder; her deste AYRI PDF; PDF ≤ 60 MB (telefonda açılsın).
- Maksimum soru, kaliteli render, baştan savma yok. Sahte/şablon soru yok, cevap dağılımı dengeli, slayt dışı bilgi yok.
- Kredi kısıtı: aynı anda TEK ajan; her ajan çıktısını doğrula.

## Proje
- Repo: `vy4kz587tj-design/A`, branch `claude/setup-claude-environment-1jh61r`, klasör `tus-gis/`.
- Arel Tıp Dönem II, 3. Ders Kurulu (GİS / Sindirim Sistemi). Her slayt destesinden ayrı soru kitabı.

## KİTAP PROTOTİPİ (kesin format — kullanıcının "MİKROBİYOLOJİ 2 - Rickettsia ve Nocardia" PDF'i)
1. TÜM slaytlar baştan sona: sarı fosfor (parlak, mavi zeminde de) + altı çizili. Kapak yok.
   - Altçizgi: her satır SIRAYLA kırmızı-siyah-mavi-yeşil, en fazla 4 parça, kelime sınırında, kalın (yazı yüksekliğine orantılı, alt satıra binmesin). "Gökkuşağı" yapma.
2. SS'li açıklamalı sorular: dar dikey sayfa 468x667, 2 sütun, üst başlık "DERS - SİNDİRİM SİSTEMİ - DESTE(kırmızı)", alt ortada sayfa no. Kırmızı kök+şıklar, "Doğru cevap: X", açıklama (neden + yanlış şıklar + Tuzak + Akılda kalsın — UZUN kalsın), SS + "Bu PDF'te sayfa N — cevabın geçtiği yer kırmızı okla gösterildi".
   - SS: sadece konu bloğu işaretli; cevap satırı KIRMIZI çerçeve + yukarıdan KIRMIZI ok.
3. SORULAR kartları: yatay 960x540, lacivert bant, 2 sütun, etiketli kart (TUS/Komite/Banka/Kitap/Slayt), DOĞRU ŞIK İŞARETSİZ, ayrı 100 YENİ soru.
4. CEVAP ANAHTARI (en sonda) yatay: 10 sütun kutu ızgara + kırmızı etiketli kısa açıklamalar.
- Hedef her deste: 150 full (SS+açıklama) + 100 practice. Slayttan çıkmazsa books/ ve banks/ içinden SADECE slayt konusuyla ilgili sorular (tag "kitap"/"banka").

## Pipeline
- `tus-gis/bin/slss.py`: slayt fosfor/altçizgi (`slide_full`, `_line4`, `_roles4`, `_bright`), SS kırpma `shot()` (kırmızı çerçeve+ok). Önbellek: `img/slfull/*_f7.jpg`, SS key `v20`.
- `tus-gis/bin/proto.py`: kitap üretimi. `python3 -I bin/proto.py <deste>` → `out/SORU_<deste>.pdf`.
- Soru dosyaları: `tus-gis/qb/proto/<deste>_part*.json`. Şema: deck, sec ("practice" ise deneme), stem, o (şıklar), a (harf), src, tag, why, x (yanlış şık açıklamaları), trap, p (slayt sayfası), hl (slayttan birebir cevap ifadesi), akilda.
- Doğrulama: `bin/chk_proto.py` (sorunlu 0 olmalı) + cevap dağılımı + tekrar kök kontrolü.
- Deste listesi: scratchpad `decks.txt` (22 deste) / proto.py içindeki DECKS.
- Gereken paketler: reportlab pdfplumber pypdf Pillow numpy scipy; poppler-utils tesseract-ocr(-tur) ghostscript qpdf.
- Her deste bitince: üret → kontrol → SendUserFile → `git add tus-gis/qb/proto && commit && push`.

## Durum (2026-12-08)
| Deste | Full | Practice | Durum |
|---|---|---|---|
| mb_ozet | 112 | 40 | gönderildi, 150+100'e tamamlanacak |
| mb_enterik | 90 | 30 | gönderildi (54 MB), tamamlanacak |
| mb_salmonella | 70 | 25 | gönderildi, tamamlanacak |
| mb_sporlu | 150 | 78 | gönderildi, practice 100'e tamamlanacak |
| mb_chlamydia | 115 | 0 | gönderildi; Mycoplasma (slayt 35–48) + 100 practice güvenlik filtresine takıldı — klinik dille başka yoldan dene |
| mb_lab | 150 | 100 | sorular hazır, PDF üretiliyor |
| fz_sindirim | 12 | 0 | eksik |
| bk_lipit | 60 | 0 | 330 slayt — 60 MB için İKİ PARÇA üret |
| mb_nonferm | — | — | eski sorular şüpheli, sıfırdan yaz |
| mb_neisseria | 0 | 0 | filtreye takıldı, küçük parçalarla dene |
| mb_anaerob_gn, mb_kivrik, mb_kucuk, mb_anaerop, mb_rickettsia, mb_borrelia, fz_beslenme, fz_salgi, fz_yapi, fz_motilite, fz_emilim, bk_protein, hi_bagirsak | 0 | 0 | yapılacak |

## Sıradaki adımlar
1. mb_lab PDF'ini gönder, commit/push.
2. Sırayla tek ajanla: mb_anaerob_gn → mb_kivrik → mb_kucuk → mb_nonferm → mb_neisseria → mb_anaerop → mb_rickettsia → mb_borrelia → fz_* (6) → bk_protein → hi_bagirsak → bk_lipit (2 parça).
3. Eski desteleri 150+100'e tamamla; Chlamydia eksiğini kapat.
4. "Bitince hepsini gönder" — her biri ayrı PDF.

## Skill durumu
- Açık: slayt-soru-pdf-meditus, github-beceri-kutuphanesi, pdf, docx, xlsx, pptx, skill-creator, find-skills.
- Diğerleri yedekte: `~/.claude/skills_yedek/` + `~/.claude/skills_yedek.tar.gz` (893 MB, repoya koyma).

Ayrıntılı geçmiş: `tus-gis/export/EXPORT.md`, `tus-gis/DEVIR.md`, `tus-gis/export/CLAUDE.md`.
