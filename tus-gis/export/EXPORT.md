# Tam Dışa Aktarma — Claude Code Hesap Bilgileri

## 1. GitHub Repo (tüm kod burada)

```
git clone https://github.com/vy4kz587tj-design/A.git
cd A/tus-gis
git checkout claude/setup-claude-environment-1jh61r
```

Repo içindeki her şey: 123 tracked dosya (bin/, sol/, sel/, qb/, q/, out/).
Son commit: `93f5fe8` — style: warm Tusdata-style page design

---

## 2. Settings Dosyaları

### .claude/settings.json
```json
{
  "permissions": {
    "allow": [
      "Bash", "Read", "Edit", "Write", "Glob", "Grep", "WebFetch", "WebSearch", "Skill", "Agent", "Artifact", "SendUserFile",
      "mcp__Google_Drive", "mcp__Claude_Docs", "mcp__claude-code-remote", "mcp__github"
    ]
  }
}
```

### .claude/settings.local.json
```json
{
  "permissions": {
    "defaultMode": "bypassPermissions",
    "allow": ["Bash", "Read", "Edit", "Write", "Glob", "Grep", "WebFetch", "WebSearch", "mcp__Google_Drive", "mcp__Claude_Docs", "mcp__claude-code-remote", "Skill", "Agent"]
  }
}
```

---

## 3. Yüklü Skill'ler (27 adet)

Bunların çoğu Anthropic marketplace'den yüklenmiş. Senin özel yazdığın iki tanesi:

### 3a. slayt-soru-pdf-meditus (SENİN ÖZEL SKILL'İN)
Aşağıda SKILL.md dosyasının tamamı — bunu `.claude/skills/slayt-soru-pdf-meditus/SKILL.md` olarak kaydet:

---
name: "slayt-soru-pdf-meditus"
description: "Ders slaytı PDF'i gönderildiğinde: sarı fosforlu, özne/yüklem/nesne/vurguya göre renkli altı çizili slaytlar + Meditus formatında ~200 zor soru + çıkmış sorular içeren PDF üret."
---

# Slayttan Meditus formatında soru PDF'i

Kullanıcı bir ders slaytı PDF'i gönderdiğinde (ek açıklama yazmasa da) bu iş akışını uygula. Soru sorma, açıklama yapma; dosyayı ver, en fazla 1-2 satır not düş.

## Kurallar (kullanıcının kesin istekleri)
- Her slayt setinden ~200 soru. Zor sorular: vaka, mekanizma, "hangisi yanlıştır", I-II-III kombinasyon, sıralama, eşleştirme.
- Sorular SADECE slayttaki bilgilerden. Slayt dışına çıkma.
- Çıkmış sorulara mutlaka bak, ilgili olanların HEPSİNİ aynen (şık sırası ve metni değiştirmeden) ekle, `("yıl","S#")` etiketiyle. Diğer sorular çıkmış soru tarzında olsun.
- Slaytta yazım/bilgi hatası görürsen o noktadan soru sorma ve kullanıcıya tek cümleyle bildir.
- Doğru cevaplar A–E'ye dengeli dağılsın (shuffle; çıkmış sorular karıştırılmaz).
- Slayt görünümü: her metin satırı sarı fosfor (beyaz zeminde multiply; koyu zeminde zemin sarı + yazı koyu). Slaytın kendi formatını değiştirme, beyaz kenar bırakma (tam sayfa), slaytlara soru numarası yazma.
- Altı çizgi rastgele değil, anlama göre, kalın-orta kalınlıkta: kırmızı=özne/başlık, lacivert=yüklem, yeşil=nesne/tümleç, siyah=vurgu (kalın/renkli kelime, sayı+birim).
- Meditus soru formatı: kırmızı kalın soru (asılı girinti), kırmızı A–E şıklar, "Doğru cevap: X" kalın italik + gri [Komite]/[Çıkmış soru – yıl, S#], slayttan tam cümle gerekçe (kalın italik), her çeldirici için "<şık kalın>; doğru cevap değildir.", altında cevabın olduğu cümleyi kırmızı kutu + kırmızı okla gösteren slayt kesiti, en altta kırmızı bantta "Bu PDF'te sayfa N – cevap kırmızı okla gösterildi".
- 200 DPI. Yazı tipi Liberation Sans (Arial benzeri). Cevap anahtarı sonda, çıkmışlar * ile.
- Dosya adı: "N - Konu - Meditus - X soru.pdf". Hızlı ol.

## Adımlar
1. Slaytı çalışma klasörüne kopyala; `pdfinfo` ve sayfa sayfa `pdftotext -f i -l i` ile içeriği çıkar. Görsel-only sayfaları küçük önizlemeyle kontrol et.
2. Çıkmış sorular: Google Drive "Çıkmış Sorular" klasörü (folder id `1-3QM--mfy42xXK6NJrS9bNcjWXhZA7yO`, alt klasörler 21/22, 22/23, 23/24, 24/25). `search_files` ile `'1-3QM--mfy42xXK6NJrS9bNcjWXhZA7yO' in ancestors and (fullText contains '<konu terimi>' or ...)` ara; kurul, final ve bütünleme sınavlarının hepsini oku; slayt konusuyla örtüşen soruları al. Büyük çıktılar dosyaya düşerse python ile anahtar kelime filtrele.
3. Soruları python dosyalarına yaz: her öğe `(soru, (A,B,C,D,E), "doğru harf", slayt_sayfa_no, flag)`; flag=1 komite tarzı, çıkmışlarda `("2023-24","S52")`. slayt_sayfa_no cevabın geçtiği sayfa olmalı (ok ve kesit buna göre bulunur).
4. `shuffle_q` ile karıştır, `build()` ile üret (kod aşağıda; yoksa diske yaz).
5. Kontrol: bir slayt sayfası ve bir soru sayfasını `pdftoppm -r 80` ile render edip bak; `pdftotext -raw` ile gerekçe satırlarını örnekle, alakasız gerekçe varsa sorunun sayfa numarasını düzelt.
6. Dosyayı SendUserFile ile gönder; açıklama yapma.

## shuffle.py (şık karıştırma)
```python
import random, re
KEEP_LAST = ("hiçbiri","hepsi","hiçbir","tümü","yukarıdakilerin")
def _fixed(o):
    t=o.lower()
    return any(t.startswith(k) or k in t[:14] for k in KEEP_LAST)
def shuffle_q(Q, seed=20261123):
    rnd=random.Random(seed); out=[]
    for i,(qt,opts,cor,pg,flag) in enumerate(Q):
        opts=list(opts); ci="ABCDE".index(cor)
        if isinstance(flag,tuple):
            out.append((qt,tuple(opts),cor,pg,flag)); continue
        if any(re.match(r"^\s*(I{1,3}V?|IV|V)\b[,\s]", o) or ("doğru" in o.lower() and "," in o) for o in opts):
            out.append((qt,tuple(opts),cor,pg,flag)); continue
        tail=[j for j in range(len(opts)) if _fixed(opts[j])]
        free=[j for j in range(len(opts)) if j not in tail]
        perm=free[:]; rnd.shuffle(perm)
        order=perm+tail
        newopts=[opts[j] for j in order]
        out.append((qt,tuple(newopts),"ABCDE"[order.index(ci)],pg,flag))
    return out
```

## build.py (tam kodu — 445 satır, skill içinde gömülü)
Build kodu çok uzun. Skill dosyasının içinde tam haliyle gömülü. SKILL.md'yi olduğu gibi kopyala.

---

### 3b. github-beceri-kutuphanesi (SENİN ÖZEL SKILL'İN)
608 satırlık skill — 7 GitHub paketinden ~540 beceriyi çağırır. Dosya: `.claude/skills/github-beceri-kutuphanesi/SKILL.md`
(ECC, Superpowers, gstack, REA, OmniRoute, 9Router, MoneyPrinterTurbo)

### 3c. Marketplace'den yüklenen diğer skill'ler (otomatik yüklenir):
academy-guide, agency-agents, algorithmic-art, brand-guidelines, canvas-design, claude-api, discernment-nudge, doc-coauthoring, docx, find-skills, frontend-design, internal-comms, karpathy-guidelines, mcp-builder, pdf, pptx, skill-creator, slack-gif-creator, template-skill, theme-factory, web-artifacts-builder, web-design-guidelines, webapp-testing, writing-guidelines, xlsx

---

## 4. Google Drive Dosya ID'leri

### Soru Bankaları (qb/ — list.txt)
```
tts_an 1470T-9XA0gW1JllJGoHnktxodv4DJ6sy
tts_fz 1Pv0AcZRP0AZzpg9pE-E0CKy-KCRKWAfD
tts_bk 1aLOSlw_xkipqMCim-RToSJErLv26kVgF
an_tusem_soru 1xy_-rPhi4DPo6M0wTVozqtFFPxzoB104
an_meditus19 1lX40tTzgVgYRqXEgw_vSW3UPID0TvypZ
an_klinisyen 1txxrd8AtLEc7JDNegI958IwP4mjfhNE9
an_meditus2 1C7UoEkSasXHV-UlRFEkzAu30pQRsDs9C
an_tusworld 1J7_MD_vlEIzDrnwEb-shFReu3-Kff4Un
an_24deneme 1V91sT-hSNzXX6Jtg6aQ1GVZniVFtUFDj
an_tipak 1wF7IWAK6O8jd-vVbIJ0K4b5FohP1Lnpa
fz_24deneme 1gEGf103mN0wuVmL-ktwPNT0fZ9KedJfc
fz_tipak 1rLUjloacmSfEkeLLkoPzectb35RzEUM7
fz_tusanaliz 1aPgvwsVDMw7VgNAxDKdVIdn5VNMva8Hc
bk_tbk 1MoKuxWOfPId4F76gtitOhaAr8vLmVWAf
bk_24deneme 1eaRTGJKZkIbDea4T65XHJvSrgbeMLm09
bk_tipak 1nvz0iFelQMOMnSA8Gq-T7f2VF7vQh8sh
an_kamp 1Q23fd-evaccZR1buU2u6Mg_kZR-HQgzS
an_vaka 1HluZ0xIiVwm5AXS3GDg8KcwrtNtIXWX5
fz_vaka 1xYAAW4RkYOJxJrYg-9Ye3MX41ncfoSKi
bk_vaka 1D8M2VK9Ri43ZMc0lrhU8OW-ZGSFMc1vo
bk_prime 15-U8MBI3mYuA8AD1M787yWiMKIsXoPjC
tb_tipak 1AGtY7yYox4LUAVBp09QnklZm6FDsTakE
```

### Kitaplar ve Komite Slaytları (books/ — books_list.txt)
```
hi_fasttrack 1B094MZIc_quTeCFTJrAiGrgGhF6lbJlj
hi_meditus 1YmREJvWff_G5JDRVtpaDhLZELCHIS5Rg
fz_speetus 1zHWjgcVQOn2dM80Xbpfhh6IfDfZD9w64
fz_sampiyon2 1rFVbNygp4RtHEpsItWBONw1d07Yk44kp
bk_sampiyon1 15qjL4yd8aMVLhdtYmKMfBN0xzMOSJCS2
bk_sampiyon2 1bvNq3BQcsBCM842DmFgY5cmpSxmZpm4a
bk_tusanaliz 1IHkVBFEbcTRmEIzts1V_4sIw55ydvUj4
mb_speetus 1DCXVAG7Ptyj9wDEPdT-Ghny2HHWVLAjI
mb_fasttrack 1iP9dKWMmhJsRZfSwgjk7bPgFEc8vMruS
mb_sampiyon2 1FrE6BN2uu7FgRAGPZs0PnNIXNfHqBV2c
mb_immun 1mHokvlNC2rpw6ZKX8PG9bQ8V6H5vDnhk
pa_speetus 1mLkIIpGx-xMa18Sr0qUQ_k2FzoyspVa-
pa_fasttrack 1-GSZdW2WqxBjGcmUGns-2kGPP_IBPpkU
pa_sampiyon1 1wpyMujbzOX3JFF2HUILIvdVILJz7r2x1
pa_sampiyon2 1iRKVNIcZ1x_abnIVz25rbBXqx9GijbTP
fa_speetus 1vdfCu8HuXy-oZUOTMI2UJEReq-C5l97k
fa_speetus4 17b33FkYIz07HlX-8t2FgeHr-or0k9zTK
fa_sampiyon2 1eQqEjqiwHIGS-gVzJv9wyRsR4seBsZdI
fa_tusanaliz 1bJ8OPksNILKQKi8B3FOamNQFPe7Tnc_a
k_an_dil 1ezpzEFNVtIu5QIAP1iFE1ezo-ZpKjcJb
k_an_pharynx 1mkBDMdGbIXLZYPC1MGtWt-hAYU8ktOcg
k_an_karaciger 1iQ6ixla9GK55DJucbFzVldZp8Ks-bL5u
k_an_karin_arter 136Bm4K78lZ6m6HvwUDS_v0VKM-GgB2R9
k_an_bagirsak 1sfDr1vNPtYoa-4oMUNEZVH7HhUIrmzJV
k_an_mide 1X6aTxTkwGIWFsIXVMqlH35qemxZvcdC5
k_hi_bagirsak 1Qliz5-jrqMFysTGggeNcrVAGg9Y6IWJG
k_hi_kc 1xaC4hXYKtk2j3XFfVWZHkEtIIwcCrPTP
k_hi_tukuruk 12f4B-ciLCM8cvSywbNJc1M_eMQZpfycj
k_fz_org 1bgoYpst_lKWxtNFeTd9T8VpcOo972mf7
k_fz_salgi 16DcsvskO8H2kEM7XiQFC5k6qIPuC0XwO
k_fz_motilite 17sT0EbBxAf2RYfmtpvMP7emlqO2PZWpu
k_fz_pankreas 1pOIrNW_0FLYqL6yuNoAvM2wCxoIWoS4v
k_bk_glikojen 1kdVJSrxndBVRmm6LDKCbT8Xcf2OpXTZg
k_bk_kh 1zyTX_bjPZbXbk2XSMhC2EAoLeMOqFMv8
k_bk_sas 12YnoQT_nHCuIRKII24iXVJ8A4Oe77G33
k_bk_uronik 18MTKcW_u827Yw6sHniBBG5fhcYIDcP4c
k_bk_solunum 1YGuNuAsr9y_BEXsJW0MM69-mWPXFsMC5
k_bk_oksijen 1IL8wmuHnVst3oX9OCPMt8SSJQwdau4H4
k_bk_lipit 1efoHG2WvEEG6qBAB2IS9jisu6DFimTYu
k_bk_lipojenez 1w8OadCfSSaruCLhZZo8OD5LNOqOVKLa_
k_bk_amino 1AjBj-6gsqiheky32emJt_mj710QeNVFM
k_bk_nukleotid 1Mc6njAUyBzyopWvafczDd0yB8PWmDRP4
k_mb_enterik 1JqcK_FvAjT8ruZ6-fRrdqrR60A9tqgOZ
k_mb_salmonella 12qwxaHhRsOpsIjeuJCM7vMfL_BIW4SPS
k_mb_anaerop_spor 1iIYk6HV0a4HAoZRO0j7c0Dd0TT8jgmt4
k_mb_anaerop 1mkjb8iOIgBwJwcX3OOQg6zcMfxTVLQMZ
k_an_agiz 1r_Xrd7XAYyvtRZPRyY9w_0QMYGfdrCYW
k_an_tukuruk 149EJDjWeSphmPKyI4Y_ftr_joAmz0YGY
k_an_ozofagus 1wfvw3oFQnWm37Yb-AZ7A_l0tjLyJCk_q
k_an_inguinal 1TeeP0H2vOpsxTgfC3MQZSSFiCSVlUifq
k_an_periton 1QkPNbXsMD9beveAckl5Fgmr_3VA7OLsU
k_an_pankreas 1uJvGaJ2mEEwI_devWIyPKBycHCU_2TPW
k_fz_sindirim 1dOSugeFSNbEm1BzQujQD63M7NdwXGuT_
k_fz_emilim 1HuaGxymoQucXPK-w-_t3dotITJrxf3b8
k_hi_ozofagus_mide 1gcsctwP-gLpj_waJEgZjQPK88ZcWcLEW
k_hi_agiz 1MltBAk6Ct9XZU_OawoopCsKPY3jZvm11
k_em_sindirim 1er6P0b5XFV3lbwFZ6keSDVxVQ04yWXSz
```

### Diğer önemli Drive ID'leri
```
TÜMTUS RAR arşivi: 1Wv3lke-wsSL9EAVdT0oh5FSDKH_8Brgw
Çıkmış Sorular klasörü: 1-3QM--mfy42xXK6NJrS9bNcjWXhZA7yO
Netter Flash Card: (fc/anat_flash_a.pdf — repoda)
```

---

## 5. Pipeline Nasıl Çalışır

### Tek komutla kitap üretmek:
```bash
cd tus-gis
python3 -I bin/mkall.py "GIS_v22.pdf"
# → out/GIS_v22.pdf (~330 MB)
# Sonra sıkıştır:
gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -dCompatibilityLevel=1.5 \
   -dPDFSETTINGS=/ebook -dColorImageResolution=150 \
   -dColorImageDownsampleThreshold=1.0 -dDownsampleColorImages=true \
   -dAutoFilterColorImages=false -dColorImageFilter=/DCTEncode \
   -dJPEGQ=50 -dDetectDuplicateImages=true \
   -sOutputFile=out/GIS_v22c.pdf out/GIS_v22.pdf
# → ~34 MB
```

### Soru kaynakları ve pipeline akışı:
1. `bin/dlall.sh` — Drive'dan tüm PDF'leri indir
2. `bin/ocr_tts.sh` — TTS kitaplarını OCR et (pdftoppm + tesseract)
3. `bin/tts_parse.py` + `bin/tts_parse2.py` — OCR çıktısından soru çıkar → `qb/all_tt.json`
4. `bin/bank_parse.py` / `bank_parse2.py` / `bank_parse_tipak.py` — Soru bankalarını parse et → `qb/banks/*.json`
5. `bin/bank_gis.py` — GİS filtresi (regex + Jaccard dedupe) → `qb/bank_cand.json`
6. `bin/mkall.py` — Her şeyi birleştir, renderla → tek PDF
7. `bin/td.py` — Tusdata TTS tarzı render engine (ReportLab)
8. `bin/tus.py` — Font registry, draw/wrap yardımcıları

### Gerekli paketler:
```
reportlab pdfplumber pypdf Pillow numpy scipy
# Sistem: poppler-utils tesseract-ocr tesseract-ocr-tur ghostscript qpdf liberation-fonts-common
```

---

## 6. Son Durum (v22)
- 3129 soru: AN ~1276, HE ~53, FZ ~650, BK ~1092, MB 34, Panel 1
- TUS çıkmış kapsamı: %62 (360/580)
- Kremsi/sıcak arka plan, kırmızı aksan, Tusdata stili
- 239 bozuk soru temizlendi (v21'den v22'ye)

---

## 7. Çıkmış Sorularda Eksik Kalanlar
- 2025_ilkbahar (12 soru), 2025_sonbahar (10), 2026_ilkbahar (14) = 36 soru kaynak PDF yok
- 184 BK-ağırlıklı TUS sorusu OCR kalitesi nedeniyle eksik
- Toplam eksik: ~220 TUS sorusu

---

## 8. Kullanıcı Tercihleri (bunları yeni hesaba da söyle)
- İzin isteme, direkt yap
- Dosyaları SendUserFile ile gönder
- PDF telefonda açılabilir olsun (≤60 MB)
- Tusdata TTS formatı: A4, iki sütun, Arial-like font
- Türkçe konuş
- Maksimum soru sayısı, kaliteli render, baştan savma yapma
- they/them pronouns
