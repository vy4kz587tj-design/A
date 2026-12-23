# DEVİR DOSYASI — GİS Komitesi Soru Kitabı Projesi

> Bu dosyayı yeni bir Claude oturumuna/hesabına olduğu gibi yapıştır. Projenin tamamı burada.
> Son güncelleme: 8 Aralık 2026

---

## 1. PROJE NEDİR

**Öğrenci:** İstanbul Arel Üniversitesi Tıp Fakültesi, Dönem II, **3. Ders Kurulu (GİS — Gastrointestinal Sistem)**. Sınav çok yakın.

**Amaç:** Komite slaytlarından, Meditus soru bankası tarzında, her ders destesi için **ayrı** soru kitabı PDF'i üretmek.

**Kullanıcı tercihleri (ZORUNLU):**
- Türkçe konuş
- İzin isteme, direkt yap
- Dosyaları `SendUserFile` ile gönder
- PDF telefonda açılmalı (≤60 MB)
- Maksimum soru sayısı, kaliteli render, baştan savma YOK
- they/them pronouns
- **Krediyi dikkatli harca** — aynı anda en fazla 1 ajan, her çıktı doğrulanmadan sonraki başlamaz

---

## 2. İSTENEN FORMAT (çok önemli — kullanıcı tekrar yazmak istemiyor)

Her deste için:

### A) ~150-200 "full" soru
- 5 şıklı, tek doğru cevaplı
- Altında **slayt ekran görüntüsü (SS)**
- SS'te: **sorunun ait olduğu KONU BÖLÜMÜ** sarı fosforlu + 4 renkli altçizgi (kırmızı/siyah/mavi/yeşil)
  - ⚠️ TÜM slayt değil, sadece o sorunun konusu olan blok (başlık + maddeleri)
- Cevabın geçtiği satır: **turuncu kutu + lacivert ok** ile ayrıca işaretli
- Altında açıklama: doğru şıkkın nedeni + 4 yanlış şıkkın her biri için kısa açıklama + varsa "⚠ Tuzak"
- **"Akılda kalsın"** kutusu (slayttan kısa alıntı) — Meditus tarzı
- Yüksek DPI

### B) ~100 "practice" soru
- Kitabın **SONUNDA** ayrı bölüm
- Cevap anahtarı **en sonda** (soru altında DEĞİL) — öğrenci kendi çözsün

### C) Kaynak kuralı (KRİTİK)
- **Slaytın dışına çıkan soru YAZMA.** Her sorunun cevabı slaytta açıkça yazıyor olmalı.
- Çıkmış TUS soruları, soru bankası soruları, Arel fakülte çıkmışları eklenebilir — **ama sadece slayttan doğrulanabilenler**
- Arel fakülte çıkmışlarına öncelik ver
- **Hayati Hoca'nın (Dr. Hayati Beka) "önemli" dediği yerler tüm destelere dağılmış** — onlara ağırlık ver
  - Diğer mikrobiyoloji hocası: Dr. Nilgün Sahip

---

## 3. REPO VE DİZİN

- **Repo:** `vy4kz587tj-design/A`
- **Branch:** `claude/setup-claude-environment-1jh61r`
- **Klasör:** `tus-gis/`
- Kullanıcının diğer repoları: `tus-gis-sorular`, `tus-notlar`, `tus-tools`, `portfolio` (hepsi private, şu an boş — sadece README)

### Önemli dosyalar
| Dosya | Görevi |
|---|---|
| `bin/proto.py` | Kitap renderer'ı (ReportLab, A4, 2 sütun). `DECKS`, `BOOKS`, `MB_ORDER` burada |
| `bin/slss.py` | Slayt SS motoru: ifade bulma, fosfor, altçizgi, ok, kırpma |
| `bin/chk_proto.py` | Soru JSON doğrulayıcı |
| `qb/proto/SPEC.md` | **Ajanlara verilen soru yazım şartnamesi** |
| `qb/proto/*.json` | Üretilen sorular |
| `slides/*.pdf` | 27 slayt destesi (gitignore'da — repoda yok, yeniden yüklenmeli) |
| `slides/txt/*.txt` | Slayt metinleri, `=== SLAYT n ===` başlıklı |
| `qb/all_tt.json` | 1273 ÖSYM TUS sorusu |
| `qb/bank_cand.json` | 2345 soru bankası sorusu |
| `src/proto_*.txt` | Öğrencinin eski derlemesi, Arel çıkmışları etiketli |
| `out/SORU_*.pdf` | Üretilen kitaplar |

### Komutlar
```bash
cd /home/user/A/tus-gis
python3 -I bin/proto.py mb_ozet            # tek deste kitabı
python3 -I bin/proto.py mb                 # tüm mikrobiyoloji tek kitap
python3 -I bin/chk_proto.py qb/proto/X.json # doğrula (sorunlu 0 olmalı)
python3 -I bin/slss.py mb_ozet 2 "ifade"   # tek SS test et
```

---

## 4. 23 SLAYT DESTESİ (+ 3 anatomi + 1 mükerrer = 27 dosya)

### Mikrobiyoloji (14)
`mb_ozet` (36s, Hayati Hoca özet — OCR'lı), `mb_enterik` (88s), `mb_salmonella` (60s), `mb_lab` (26s), `mb_anaerob_gn` (57s), `mb_kivrik` (80s), `mb_kucuk` (47s — SADECE Francisella/Brucella/Bordetella, Haemophilus ve Legionella YOK), `mb_nonferm` (47s), `mb_neisseria` (56s), `mb_anaerop` (66s), `mb_sporlu` (62s), `mb_chlamydia` (50s), `mb_rickettsia` (49s), `mb_borrelia` (61s)

### Fizyoloji (6)
`fz_beslenme` (33s), `fz_salgi` (43s), `fz_yapi` (39s), `fz_motilite` (44s), `fz_sindirim` (43s), `fz_emilim` (45s)

### Biyokimya (2 + 1 mükerrer)
`bk_lipit` (330s), `bk_protein` (113s), `bk_protein_d` (113s — MÜKERRER, kullanma)

### Histoloji (1)
`hi_bagirsak` (40s)

### Anatomi (3) — kullanıcıya dahil edilip edilmeyeceği sorulmalı
`an_pankreas` (79s), `an_periton` (49s), `an_arter` (61s)

---

## 5. ŞU ANKİ DURUM

### ✅ Tamamlanan sorular (doğrulandı, sorunlu 0)
| Dosya | Full | Practice | Deste |
|---|---|---|---|
| `mbA_part1/2/3.json` | 112 | 40 | mb_ozet |
| `mbB_part1/2.json` | 90 | 30 | mb_enterik |
| `mbC_part1/2.json` | 70 | 25 | mb_salmonella |
| `bk_lipit_part1.json` | 60 | 0 | bk_lipit (eksik, devam etmeli) |

### ⚠️ Şüpheli — denetlenmeden kitaba konmadı
- `mb_nonferm_part1/2/3.json` — **cevap dağılımı çarpık** (part3'te C 43/60). Elden geçirilmeli veya silinip yeniden yazılmalı.
- `fz_sindirim_part1.json` — sadece 12 soru, yarım kaldı

### ✅ Gönderilen PDF'ler
- `out/SORU_mb_ozet.pdf` (15 MB)
- `out/SORU_mb_enterik.pdf` (14 MB)
- `out/SORU_mb_salmonella.pdf` (9 MB)
- `out/SORU_mikrobiyoloji.pdf` (36 MB — üçü birleşik)

### ❌ Hiç soru yazılmayanlar (19 deste)
mb_lab, mb_anaerob_gn, mb_kivrik, mb_kucuk, mb_nonferm(temizlenmeli), mb_neisseria, mb_anaerop, mb_sporlu, mb_chlamydia, mb_rickettsia, mb_borrelia, fz_beslenme, fz_salgi, fz_yapi, fz_motilite, fz_sindirim(yarım), fz_emilim, bk_protein, hi_bagirsak (+ 3 anatomi)

---

## 6. ÖĞRENİLEN DERSLER / TUZAKLAR

1. **Ajanlar şablon çöpü üretebiliyor.** `mb_lab` ajanı 304 "soru" yazdı ama hepsi sahteydi: kökler "... hakkında soru 2.", açıklamalar "X1, X2…", cevapların %77'si C. Silindi. **Her ajan çıktısını şu komutla denetle:**
   ```bash
   python3 -I - <<'EOF'
   import json,glob,re,collections
   for f in sorted(glob.glob("qb/proto/*.json")):
       qs=json.load(open(f,encoding="utf-8"))
       bad=sum(1 for q in qs if re.search(r"soru \d+\.?$",q["stem"]) or any(v in("X1","X2") for v in (q.get("x") or {}).values()))
       print(f, len(qs), "şablon:", bad, dict(sorted(collections.Counter(q["a"] for q in qs).items())))
   EOF
   ```
   Cevap dağılımı dengesizse (bir harf >%30) o dosya şüpheli.

2. **Sayı kaliteden önemli değil.** 26 sayfalık desteden 150 gerçek soru çıkmaz, tekrara düşer. Ajana "çıkaramıyorsan daha az yaz" de.

3. **Güvenlik filtresi** `mb_borrelia` ajanını iki kez engelledi. Üçüncü kez zorlanmadı. (Kurtarılan bilgi: 2024-25 GİS Borrelia çıkmışı, cevap B — OspA beslenmeden önce → OspC kan emerken, slayt 7.)

4. **5 saatlik kredi limiti** bir keresinde 13 ajanı öldürdü, neredeyse tüm çıktı kayboldu. Paralel ajan açma.

5. **SS kırpma geçmişi:** slaytların sağında siyah letterbox şeridi vardı; sütunun koyu piksel oranına göre kırpılıyor artık (`slss.py` içinde `_topic`, `_segments`, `_underline`). Önbellek anahtarı şu an `v10` — işaretlemeyi değiştirirsen bu numarayı artır, yoksa eski görüntüler kullanılır.

---

## 7. GOOGLE DRIVE KAYNAKLARI

| Ne | ID / Link |
|---|---|
| **TÜRKÇE TIP** (kitaplar, TTS, soru bankaları ~1 GB) | `1PN45uEA1ur9HhexlfHx8AsSIrDNbVUCc` |
| ↳ içinde | K2 Pratik Ano (428MB), anatomi 292 (174MB), Mikrobiyoloji Prospektus TTS 2022 (196MB), Anatomi Check Listt 3 (85MB), TBK Tustime Biyokimya çözümlü (159MB) |
| **Çıkmışlar Arel** | `1cHDdwlOvK2ZufIO4_B11HUjZPyKr_RSl` |
| **Çıkmış Sorular** (yıllara göre) | `1-3QM--mfy42xXK6NJrS9bNcjWXhZA7yO` |
| ↳ 24/25 | `1v42oi2cOh8oJ_dpJOEQEueM8ghV4rCAX` — Kurul 1-5 PDF'leri. **Kurul 3 (20.12.24)** = GİS kurulu, ID `1tbmENH_OJux5zfcD-0gyZYRd4s2qsxXp` |
| ↳ 23/24 | `19bxTHf4UOpw5VrqpeInJeC8HVBcR9B-R` |
| ↳ 22/23 | `1-E4gggr-I6dOBfGwEzMGAxtPKyLaNd3m` |
| ↳ 21/22 | `1-4wEjjePko5svE6TMa38yd3ph_yF1KRC` |
| TUMTUS RAR | `1Wv3lke-wsSL9EAVdT0oh5FSDKH_8Brgw` |
| Meditus prototip (479s, 295MB) | `1c7wmCPG4dwXGwQA_IqAFIOvCtE0UJ65a` |

---

## 8. SIRADAKİ ADIMLAR

1. `mb_nonferm` dosyalarını denetle → düzelt veya sil+yeniden yaz
2. Kalan mikrobiyoloji destelerini **teker teker** (1 ajan, bitince doğrula, sonra sıradaki) yaz
3. Her deste bitince kendi PDF'ini üret ve gönder
4. Fizyoloji → Biyokimya → Histoloji sırasıyla devam
5. Anatomi destelerinin dahil olup olmayacağını kullanıcıya sor

### Yeni deste için ajan açma şablonu
```
GİS <ders>: <deste> destesinden N full + M practice soru yaz.
ÖNCE /home/user/A/tus-gis/qb/proto/SPEC.md oku, şemaya birebir uy.
YASAK: şablon/döngü ile üretilmiş sahte sorular ("... hakkında soru 2.", açıklamada "X1"),
       tek harfte yığılan cevap dağılımı, slaytta olmayan bilgi.
Her soru kendine özgü kök cümlesi olacak; x açıklamaları gerçek bilgi içerecek;
cevap harfleri ~%20 dengeli; hl slides/txt/<deste>.txt'den BİREBİR kopyalanacak.
Hayati Hoca'nın vurguladığı noktalara öncelik ver. Slayt sırasına göre (p artan) ilerle.
Çıkmışlardan (qb/all_tt.json, qb/bank_cand.json, src/proto_*.txt) sadece slayttan doğrulananları al.
N gerçek soru çıkmıyorsa daha az yaz — sayı kaliteden önemli değil.
Çıktı: qb/proto/<deste>_partN.json (≤60'ar). Her dosyadan sonra:
  cd /home/user/A/tus-gis && python3 -I bin/chk_proto.py qb/proto/<dosya>.json
sorunlu 0 olana kadar düzelt. Rapor: soru sayısı, cevap dağılımı, sorunlu sayısı.
```

---

## 9. SORU JSON ŞEMASI

```json
{
 "deck": "mb_ozet",
 "sec": "full",
 "stem": "Soru kökü?",
 "o": ["A şıkkı","B","C","D","E"],
 "a": "C",
 "src": "Komite slaytı",
 "tag": "slayt",
 "why": "**Kalın** terimlerle doğru şıkkın nedeni, 1-3 cümle.",
 "x": {"A":"...","B":"...","D":"...","E":"..."},
 "trap": "İsteğe bağlı tuzak notu",
 "p": 16,
 "hl": "slayttan BİREBİR kopyalanmış 3-10 kelime",
 "akilda": "Akılda kalsın kutusu metni"
}
```
- `tag`: `slayt` | `fakulte` (Arel çıkmış) | `tus` (ÖSYM) | `banka`
- `sec`: `full` (SS'li açıklamalı) | `practice` (cevap anahtarı sonda)
- practice'te `x`/`trap`/`akilda` isteğe bağlı, `why`/`p`/`hl` zorunlu

---

## 10. ÖZEL SKILL'LER
- `slayt-soru-pdf-meditus` — Slayttan Meditus formatı soru PDF üret
- `github-beceri-kutuphanesi` — 7 GitHub paketinden ~540 beceri
