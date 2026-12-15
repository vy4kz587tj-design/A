# GİS SORU KİTABI — TAM DEVİR BELGESİ (yeni Claude hesabı için)

Hazırlanma: 15 Aralık 2026, 16:50 (TR). Bu belge, 28 Kasım – 15 Aralık 2026 arasındaki bütün sohbetlerin,
kuralların, dosyaların, kaynakların ve yarım kalan işlerin birleşik özetidir. **Kullanıcıya hiçbir şeyi
yeniden açıklatma**: gereken her şey burada. Belgenin sonunda kullanıcının GİS ile ilgili mesajlarının
tamamı (kelimesi kelimesine) var.

---

## 0. YENİ CLAUDE İÇİN İLK TALİMAT (önce bunu oku)

1. İş: **Arel Üniversitesi Tıp Fakültesi Dönem II, 3. Ders Kurulu (Sindirim Sistemi / GİS ve Metabolizma)**
   için, her ders slaytından **ayrı bir PDF soru kitabı** üretmek. Sınav: **18 Aralık 2026**.
2. **Yalnız GİS kurulu.** Bu sohbetlerde GİS dışı konular da geçti (GitHub repoları, Netflix, beceri paketleri,
   YouTube kanalı vb.). Bunlar bu işe **dahil değil**; liste §13'te.
3. **15.12 itibarıyla kullanıcının son kararı: Gemini ve dış repo/araç zincirlerini kullanma. Soruları ve
   açıklamaları Claude kendisi hazırlasın** ("Ya bu repoları durdursana ya sen kendin hazırla soruları").
4. En acil iş: mevcut sorulardaki **zayıf açıklamaları** düzeltmek (§10, 1. madde). Kullanıcının şikâyetleri:
   SS alakasız yeri gösteriyor, açıklama tek cümle, "akılda kalsın" soruyla ilgisiz.
5. Türkçe konuş, izin isteme, soru sorma, kısa yaz, **hatasız** çalış. Her deste bitince PDF'ini gönder.

---

## 1. KULLANICI VE ÇALIŞMA KURALLARI (değişmez)

- **Dil:** Türkçe. Hitap: they/them (zamir bilinmiyor; isimden zamir çıkarma).
- **İzin isteme, soru sorma, direkt yap.** Kullanıcı tüm yetkiyi verdi ("Ben bütün yetkiyi sana veriyorum",
  "her şeye izin veriyorum", "sürekli izin isteme"). İzin penceresinden şikâyetçi → `bypassPermissions` ayarı.
- **Tekrar ettirme:** "Prompt vermekten yoruldum", "Lütfen dediklerimi iyi analiz et bak sürekli yazmayım",
  "Geçmişte yaptığın hataları tekrar yapma". Bir kez söylenen kural kalıcıdır.
- **Bitirmeden "bitti" deme:** "bana bir şey yapamadan sonuç verme, yap öyle konuş". Doğrulamadan teslim yok.
- **Hız + verim + sıfır hata:** "Maksimum iş, minimum süre, minimum hata", "Çok hızlı ol".
- **Token tasarrufu çok önemli** (kredisi hızlı bitiyor; iPad'den kullanıyor, bilgisayarı yok).
  Gereksiz dosya okuma, uzun cevap, gereksiz ajan yok. **Tek ajan** ("Tek yap da öyle yolla").
- **Teslim:** her deste AYRI PDF, telefonda/iPad'de açılmalı → **≤ 60.000.000 bayt**. Dosya, sohbete dosya
  olarak gönderilir (Claude Code'da SendUserFile, MUTLAK yolla). Bitince hepsini gönder; bitenleri beklemeden gönder.
- **Kalite:** "baştan savma yapma", "kaliteli olsun düzgün olsun düzenli olsun boşlukları olsun",
  "Bu benim için gerçekten çok önemli". Bozuk render görürse çok sinirleniyor (1.12: "böyle olacaksa hiç yapma").
- **Soru sayısı:** "maksimum soru"; son istek her slayttan **350 soru** (13-14.12). Ama sahte/tekrar soru YASAK;
  kaliteden ödün verilmez.
- Kullanıcı küfürlü ve sert yazabiliyor; bu bir aciliyet işaretidir. Özür uzatma, düzelt ve göster.

---

## 2. KAPSAM

- **Kurul:** Arel Tıp Dönem II, 3. Ders Kurulu — Sindirim Sistemi (GİS) ve Metabolizma.
- **Dersler:** Anatomi, Histoloji, Embriyoloji, Fizyoloji, Biyokimya, Mikrobiyoloji (+ Panel).
  **Farmakoloji ve patoloji bu kurulda YOK** ("bu dersler harici derslere bakma").
- **Mikrobiyoloji hocaları:** **Hayati Hoca** ve Nilgün Hoca. Hayati Hoca, siyah zeminli "MİKROBİYOLOJİ" PDF'inde
  **önemli yerleri işaretledi** ("Hayati Hoca önemli yerler demiş, oradan çıkacak", "hoca sadece buraya bakın
  demiş") → `mb_ozet` destesi. Bu işaretli yerler öncelikli.
- **Mikrobiyolojide antibiyotik/tedavi/profilaksi sorusu YOK** ("hoca antibiyotik sormuyor... farmakoloji bu
  kurulda yok"). İstisna: fakülte çıkmışlarında geçen soru olduğu gibi kalır.
- Mikrobiyoloji destelerinde GİS dışı bakteriler de var (Chlamydia, Rickettsia, Borrelia, Neisseria...).
  Bunlar **kurul sınav slaytlarıdır**, kullanıcı sınav slaytı olarak yükledi → dahil.

---

## 3. ÜRÜN: HER DESTE İÇİN PDF SORU KİTABI (format kesin)

Referans prototipler (kullanıcının yüklediği, "yapacağım format bu"):
- `MİKROBİYOLOJİ 2 - Rickettsia ve Nocardia - fosforlu altı çizili - 94 soru ss'li okla - 94 soru cevap anahtarı sonda.pdf`
  (96 sayfa; 8.12: "Bak bunu iyi özümse, prototip bu").
- `BİYOKİMYA 03 - Lipit Metabolizması ve Obezite - fosforlu altı çizili - 220 soru ss'li okla - 35 soru cevap anahtarı sonda.pdf` (7.12).
- Drive: `GİS ve Metabolizma Komitesi - Tüm Sorular (Birleşik).pdf` (ID `1c7wmCPG4dwXGwQA_IqAFIOvCtE0UJ65a`, 294 MB;
  "Buna benzesin, sorular bu prototipte olsun").
- Genel his: **Meditus soru bankası** (yazı tipi, boşluklar, kutular). Daha önce **Tusdata** tarzı da istenmişti.
- Prototip PDF'leri repoda yok (eski konteynerin yükleme klasöründeydi) → gerekirse kullanıcıdan yeniden iste.

**Bölüm sırası (kapak YOK):**

1. **Slaytlar (baştan sona, hepsi):**
   - Her metin satırı **parlak sarı fosfor**.
   - Altı çizili: her satır **sırayla kırmızı – siyah – lacivert – bordo**. **YEŞİL YOK** (14.12 düzeltmesi).
   - Satır başına en fazla 4 parça, kelime sınırında bölünür; parçalar **uç uca birleşik, kesintisiz**, **kalın**
     ("az daha kalın çiz", "birleştir").
   - Çizgiler anlama göre: özne / nesne / yüklem / vurgu. Kullanıcı: "okurken renklere göre okuyacağım";
     "gökkuşağı" gibi rastgele olmasın.
   - "Konu kısmı" çizilir: slaytın konu bloğu, kenardaki logo/numara değil.
   - Slayt düzeni bozulmaz, soru numarası yazılmaz. Slayt no = PDF sayfa no.
   - DPI yüksek olsun; 60 MB sınırı için kodda: ≤60 sayfa 220, ≤85 sayfa 180, üstü 150 DPI.
2. **SS'li açıklamalı sorular ("full"):**
   - Sayfa: dar dikey 468×667 pt, 2 sütun.
   - Üst başlık: `DERS - SİNDİRİM SİSTEMİ - DESTE ADI` (deste adı kırmızı). Alt ortada sayfa no.
   - Soru: kırmızı kalın kök, kırmızı A–E şıklar (asılı girinti).
   - Fakülte sorusunda kökün ÜSTÜNDE kırmızı etiket: `AREL ÇIKMIŞ – 21-22 · S20`.
   - **Doğru cevap: X** (kalın italik).
   - **Gerekçe:** 2–3 cümle. Doğru cevap NEDEN doğru; olumsuz kökte doğru şıktaki ifadenin neden yanlış olduğu
     ve doğrusu. Anahtar terimler kalın.
   - **Her yanlış şık için ayrı açıklama** ("× şık – neden yanlış / doğrusu").
   - **⚠ Tuzak:** öğrenciyi yanlışa çeken karışıklık.
   - **SS:** cevabın GERÇEKTEN geçtiği slayt cümlesi **kırmızı çerçeve + büyük LACİVERT ok** (15.12: "böyle
     büyükçe lacivert okla göster"). Altında: `Bu PDF'te sayfa N — cevabın geçtiği cümle ...`.
     **Alakasız yer göstermek en büyük şikâyet.** Emin olunan yer yoksa SS koyma.
   - **Akılda kalsın kutusu: UZUN.** Konuyu toparlayan karşılaştırmalı özet/tablo tarzı; tek slayt satırını
     kopyalama.
3. **SORULAR (practice) kartları:**
   - Yatay 960×540, lacivert bant, 2 sütun, etiketli kart (TUS / Komite / Banka / Kitap / Slayt).
   - **Doğru şık İŞARETSİZ** ("ben bunu kendim çözeyim"). Full sorulardan farklı, YENİ sorular.
4. **CEVAP ANAHTARI (en sonda):** yatay, 10 sütun kutu ızgara + kırmızı etiketli kısa açıklamalar.

- Dosya adı: `out/SORU_<deste>.pdf`. Arel çıkmışlarının hepsi ayrıca tek kitapta: `out/SORU_arel_cikmislar.pdf`.
- Yazı tipi: Liberation Sans (Arial benzeri); eksik glifte DejaVu.
- Slayt madde imleri (Wingdings özel alan karakterleri) □ olarak çıkıyordu → metinden temizlenir.

---

## 4. SORU İÇERİK KURALLARI

- **Sahte/şablon soru yok.** Her soru gerçek bilgi ölçer; aynı bilgiden en fazla 2 soru; tekrar soru yok
  (14.12: "bazı sorular birbirini tekrar ediyor").
- **Yalnız slayttaki bilgi:** "Slide'ın dışındaki yerlerden soru sorma", "Slaytta olmayan yerlerin sorusunu
  toplama". Slaytta doğruluğu teyit edilmeyen soru yazılmaz ("Şüpheli yazmasın").
- **Çıkmış TUS ve banka soruları:** yalnız slayttaki konuyla örtüşen ve cevabı slaytta doğrulanan sorular alınır.
  Kök ve şıklar değiştirilmez, `src`'ye kaynak/yıl yazılır.
- **Fakülte (Arel) çıkmışları:** HEPSİ eklenir, slayt şartı yok ("Çıkmış soruların hepsini de ekle").
  Etiket sorunun üstünde. Benzer tarzda yeni sorular da yazılır ("Ona benzer sorular da hazırla").
- Cevap dağılımı A–E dengeli (~%20).
- Doğru şık en uzun şık olmasın (ipucu). Çeldiriciler aynı türden ve benzer uzunlukta; uydurma terim yok.
- Olumsuz kökler BÜYÜK harf: YANLIŞTIR / DEĞİLDİR / YER ALMAZ.
- Zor/çeşitli tipler: vaka, mekanizma, "hangisi yanlıştır", I-II-III öncüllü, eşleştirme, sıralama.
- Slaytta yazım/bilgi hatası varsa o noktadan soru sorma, kullanıcıya tek cümleyle bildir.
- Mikrobiyolojide antibiyotik/tedavi YOK (§2).

---

## 5. KAYNAKLAR

### 5.1 Google Drive

| Ne | ID | Not |
|---|---|---|
| "TÜRKÇE TIP" klasörü | `1PN45uEA1ur9HhexlfHx8AsSIrDNbVUCc` | Bütün TUS kitapları, SPTUS, tüm TUS soruları, çıkmışlar, soru bankaları ("Türkçe Tıp diye bir drive linki var, orada bütün kitaplar var") |
| "Kurul 3" klasörü (Arel Dönem 2) | `1uoi-2mAL2keljzY45xvFBFYFmJxGb2Qh` | Kurul 3'ün bütün ders slaytları (liste dışı paylaşım; `drive.usercontent.google.com` ile iner) |
| "Çıkmışlar Arel" klasörü | `1cHDdwlOvK2ZufIO4_B11HUjZPyKr_RSl` | Arel fakülte çıkmışları |
| "Çıkmış Sorular" arşivi | `1-3QM--mfy42xXK6NJrS9bNcjWXhZA7yO` | Alt klasörler 21/22, 22/23, 23/24, 24/25 |
| "Akdeniz Tıp 24-25 Dönem 2" | `1qMh3-_HAuw_9ErRsOMuIWJsb4fr0m6K4` | Başka fakültenin materyali; yalnız slaytla örtüşeni kullanılabilir |
| (erişilemedi) | `1dKIW1gBT4WDlhsPdjEwZFXO5gPWmVhqU` | 29.11'de verildi; bu hesapta "bulunamadı" |
| TÜMTUS RAR | `1Wv3lke-wsSL9EAVdT0oh5FSDKH_8Brgw` | 2006–2026 TUS soruları |
| Prototip birleşik PDF | `1c7wmCPG4dwXGwQA_IqAFIOvCtE0UJ65a` | §3 |

**Arel Kurul 3 (GİS) sınavları:**
- 24/25 `Kurul 3 - 20.12.24.pdf` → `1tbmENH_OJux5zfcD-0gyZYRd4s2qsxXp`
- 23/24 `3-Sindirim Sistemi.pdf` (fotoğraf) → `1nMExkUySxMipIcWcG-asWo9QzX0EQmBO`
- 22/23 `Kurul-3 GİS.docx` → `1THtnxtrBG1EM_aEA8ikX_uRcPEja98ID`
- 21/22 `GİS.pdf` → `1qFen0PB1D_cERCYUqQZ-d9KxIj9Xpnfv`

**İkincil (GİS içeren final/bütünleme):**
- 23/24: Final `1fT_pw-g1d8lUA8gNFhCvzkAXAXMm_ATw`, Bütünleme `1hGcBJPJGBsaLmEEX_SoIoHrbGAcAD5l4`.
- 22/23: Final `1XFZfT7uEuarwxsA7BuvOmcEDWuHclMGx`, Bütünleme `18x2j6Q50_cOOV2fbCa4bUhZxxvkxVa8B`, cevap anahtarı `1BCar9JLgK4rSIXQJqeRTEl4d5dMK5OLi`.
- 21/22: Final `1l6jhlnyYS7kGIQ9oKoN7ZBauenQ-TPJg`, Bütünleme `1ISm_bYe-XZHGXlIQ_BsTWp0Sd2HRg04M`.

**Soru bankaları (Drive ID):**
```
tts_an 1470T-9XA0gW1JllJGoHnktxodv4DJ6sy     tts_fz 1Pv0AcZRP0AZzpg9pE-E0CKy-KCRKWAfD
tts_bk 1aLOSlw_xkipqMCim-RToSJErLv26kVgF     an_tusem_soru 1xy_-rPhi4DPo6M0wTVozqtFFPxzoB104
an_meditus19 1lX40tTzgVgYRqXEgw_vSW3UPID0TvypZ  an_klinisyen 1txxrd8AtLEc7JDNegI958IwP4mjfhNE9
an_meditus2 1C7UoEkSasXHV-UlRFEkzAu30pQRsDs9C   an_tusworld 1J7_MD_vlEIzDrnwEb-shFReu3-Kff4Un
an_24deneme 1V91sT-hSNzXX6Jtg6aQ1GVZniVFtUFDj   an_tipak 1wF7IWAK6O8jd-vVbIJ0K4b5FohP1Lnpa
fz_24deneme 1gEGf103mN0wuVmL-ktwPNT0fZ9KedJfc   fz_tipak 1rLUjloacmSfEkeLLkoPzectb35RzEUM7
fz_tusanaliz 1aPgvwsVDMw7VgNAxDKdVIdn5VNMva8Hc  bk_tbk 1MoKuxWOfPId4F76gtitOhaAr8vLmVWAf
bk_24deneme 1eaRTGJKZkIbDea4T65XHJvSrgbeMLm09   bk_tipak 1nvz0iFelQMOMnSA8Gq-T7f2VF7vQh8sh
an_kamp 1Q23fd-evaccZR1buU2u6Mg_kZR-HQgzS       an_vaka 1HluZ0xIiVwm5AXS3GDg8KcwrtNtIXWX5
fz_vaka 1xYAAW4RkYOJxJrYg-9Ye3MX41ncfoSKi       bk_vaka 1D8M2VK9Ri43ZMc0lrhU8OW-ZGSFMc1vo
bk_prime 15-U8MBI3mYuA8AD1M787yWiMKIsXoPjC      tb_tipak 1AGtY7yYox4LUAVBp09QnklZm6FDsTakE
```

**TUS kitapları ve komite slaytları (Drive ID):**
```
hi_fasttrack 1B094MZIc_quTeCFTJrAiGrgGhF6lbJlj  hi_meditus 1YmREJvWff_G5JDRVtpaDhLZELCHIS5Rg
fz_speetus 1zHWjgcVQOn2dM80Xbpfhh6IfDfZD9w64     fz_sampiyon2 1rFVbNygp4RtHEpsItWBONw1d07Yk44kp
bk_sampiyon1 15qjL4yd8aMVLhdtYmKMfBN0xzMOSJCS2   bk_sampiyon2 1bvNq3BQcsBCM842DmFgY5cmpSxmZpm4a
bk_tusanaliz 1IHkVBFEbcTRmEIzts1V_4sIw55ydvUj4   mb_speetus 1DCXVAG7Ptyj9wDEPdT-Ghny2HHWVLAjI
mb_fasttrack 1iP9dKWMmhJsRZfSwgjk7bPgFEc8vMruS   mb_sampiyon2 1FrE6BN2uu7FgRAGPZs0PnNIXNfHqBV2c
mb_immun 1mHokvlNC2rpw6ZKX8PG9bQ8V6H5vDnhk
k_an_dil 1ezpzEFNVtIu5QIAP1iFE1ezo-ZpKjcJb       k_an_pharynx 1mkBDMdGbIXLZYPC1MGtWt-hAYU8ktOcg
k_an_karaciger 1iQ6ixla9GK55DJucbFzVldZp8Ks-bL5u k_an_karin_arter 136Bm4K78lZ6m6HvwUDS_v0VKM-GgB2R9
k_an_bagirsak 1sfDr1vNPtYoa-4oMUNEZVH7HhUIrmzJV  k_an_mide 1X6aTxTkwGIWFsIXVMqlH35qemxZvcdC5
k_hi_bagirsak 1Qliz5-jrqMFysTGggeNcrVAGg9Y6IWJG  k_hi_kc 1xaC4hXYKtk2j3XFfVWZHkEtIIwcCrPTP
k_hi_tukuruk 12f4B-ciLCM8cvSywbNJc1M_eMQZpfycj   k_fz_org 1bgoYpst_lKWxtNFeTd9T8VpcOo972mf7
k_fz_salgi 16DcsvskO8H2kEM7XiQFC5k6qIPuC0XwO     k_fz_motilite 17sT0EbBxAf2RYfmtpvMP7emlqO2PZWpu
k_fz_pankreas 1pOIrNW_0FLYqL6yuNoAvM2wCxoIWoS4v  k_bk_glikojen 1kdVJSrxndBVRmm6LDKCbT8Xcf2OpXTZg
k_bk_kh 1zyTX_bjPZbXbk2XSMhC2EAoLeMOqFMv8        k_bk_sas 12YnoQT_nHCuIRKII24iXVJ8A4Oe77G33
k_bk_uronik 18MTKcW_u827Yw6sHniBBG5fhcYIDcP4c    k_bk_solunum 1YGuNuAsr9y_BEXsJW0MM69-mWPXFsMC5
k_bk_oksijen 1IL8wmuHnVst3oX9OCPMt8SSJQwdau4H4   k_bk_lipit 1efoHG2WvEEG6qBAB2IS9jisu6DFimTYu
k_bk_lipojenez 1w8OadCfSSaruCLhZZo8OD5LNOqOVKLa_ k_bk_amino 1AjBj-6gsqiheky32emJt_mj710QeNVFM
k_bk_nukleotid 1Mc6njAUyBzyopWvafczDd0yB8PWmDRP4 k_mb_enterik 1JqcK_FvAjT8ruZ6-fRrdqrR60A9tqgOZ
k_mb_salmonella 12qwxaHhRsOpsIjeuJCM7vMfL_BIW4SPS k_mb_anaerop_spor 1iIYk6HV0a4HAoZRO0j7c0Dd0TT8jgmt4
k_mb_anaerop 1mkjb8iOIgBwJwcX3OOQg6zcMfxTVLQMZ    k_an_agiz 1r_Xrd7XAYyvtRZPRyY9w_0QMYGfdrCYW
k_an_tukuruk 149EJDjWeSphmPKyI4Y_ftr_joAmz0YGY   k_an_ozofagus 1wfvw3oFQnWm37Yb-AZ7A_l0tjLyJCk_q
k_an_inguinal 1TeeP0H2vOpsxTgfC3MQZSSFiCSVlUifq  k_an_periton 1QkPNbXsMD9beveAckl5Fgmr_3VA7OLsU
k_an_pankreas 1uJvGaJ2mEEwI_devWIyPKBycHCU_2TPW  k_fz_sindirim 1dOSugeFSNbEm1BzQujQD63M7NdwXGuT_
k_fz_emilim 1HuaGxymoQucXPK-w-_t3dotITJrxf3b8    k_hi_ozofagus_mide 1gcsctwP-gLpj_waJEgZjQPK88ZcWcLEW
k_hi_agiz 1MltBAk6Ct9XZU_OawoopCsKPY3jZvm11      k_em_sindirim 1er6P0b5XFV3lbwFZ6keSDVxVQ04yWXSz
```
Not: Drive'dan büyük PDF'i `download_file_content` base64 döndürür, bağlamı şişirir. Metin için
`read_file_content` kullan (yalnız ilk 80 sayfa gelir!). Ya da paylaşımlı dosyayı
`curl https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t` ile indir.

### 5.2 Kullanıcının sohbete yüklediği slaytlar → deste kodu
| Yüklenen dosya | Deste |
|---|---|
| Aerop Gram Negatif Küçük Basiller (Hayati, Arel) | `mb_kucuk` |
| Neisseria ve Moraxella (Arel, Hayati) | `mb_neisseria` |
| FAKÜLTATİF ANAEROB GRAM NEGATİF BASİLLER | `mb_anaerob_gn` |
| DERS 2 – RICKETSIA VE NOCARDIA CİNSLERİ | `mb_rickettsia` |
| DERS 10 – ANAEROP BAKTERİLER | `mb_anaerop` |
| 3.4 Nonfermentatif Gram negatifler (Arel, Hayati) | `mb_nonferm` |
| enterik gram negatif bakteriler son | `mb_enterik` |
| DERS 1 – CHLAMYDIA MYCOPLASMA | `mb_chlamydia` |
| DERS 11 – ANAEROP SPORLU BASİLLER | `mb_sporlu` |
| Salmonella Shigella son | `mb_salmonella` |
| Dönem 2 LAB3 Gram negatif Bakterilerin Tanısında Kullanılan Laboratuvar Yöntemleri | `mb_lab` |
| Kıvrık Gram (–) Çomaklar (Arel) | `mb_kivrik` |
| DERS 3 – BORRELIA LEPTOSPIRA | `mb_borrelia` |
| MİKROBİYOLOJİ (siyah; Hayati Hoca'nın önemli dediği yerler) | `mb_ozet` |
| 13 – PANCREAS VE DALAK ANATOMİSİ | `an_pankreas` |
| 10 – PERITONEUM | `an_periton` |
| 11 – karın organları arter ve portal dolaşım, karın kesitleri | `an_arter` |
| Beslenmenin Düzenlenmesi | `fz_beslenme` |
| Sindirim kanalının salgı işlevleri | `fz_salgi` |
| Sindirim sisteminin yapısı ve organizasyonu | `fz_yapi` |
| Gastrointestinal Motilitenin Fizyolojisi | `fz_motilite` |
| Gastrointestinal Kanalda Sindirim | `fz_sindirim` |
| Gastrointestinal Kanalda Emilim | `fz_emilim` |
| PROTEİN METABOLİZMASI (düzenlenmiş) | `bk_protein` |
| İnce ve Kalın bağırsak Histolojisi (Dönem II) | `hi_bagirsak` |

- `an_dil`, `an_mide`, `an_karaciger`, `bk_karb`, `bk_lipit`, `hi_sindirim`, `hi_gelisim` slaytları
  Drive "Kurul 3" klasöründen indirildi.
- Kullanıcı bazı slaytları 2 kez yükledi ("hafızayı iyi oku").

### 5.3 Repodaki veri kaynakları
| Dosya | İçerik |
|---|---|
| `qb/all_tt.json` | 1273 ÖSYM TUS sorusu (2006–2026) |
| `qb/banks/*.json` | 6498 banka sorusu (22 PDF'ten OCR + ayrıştırma) |
| `qb/bank_cand.json` | Bankalardan 2345 GİS adayı |
| `src/bank_meditus.md` | Kullanıcının yüklediği 2836 soruluk hazır Meditus tarzı banka; slayt metinleri `src/bank_slayt_metinleri.md` |
| `src/proto_*.txt` | Önceki kitaplardan ~2000 cevaplı, slayt sayfasına eşlenmiş soru |
| `sol/exam/k3_*.py` | Arel 24-25 Kurul 3 (20.12.2024) fakülte soruları |
| `sol/exam/arel_2122.py`, `arel_2223.py`, `arel_2324.py` | Arel 21-22, 22-23, 23-24 fakülte soruları (açıklama + şık açıklamalı) |
| `books/` | 22 TUS kitabı |
| `fc/` | Netter flash card |

- MD-TUS soru bankası ve "tüm TUS soruları" bankalar içinde. 15.12 şikâyeti: "MD-TUS soru bankasına
  iyice bakmamışsın, tüm TUS sorularına... çıkmış TUS sorularına iyice bak".

---

## 6. TEKNİK ALTYAPI

- **Repo:** `github.com/vy4kz587tj-design/A` (HERKESE AÇIK), dal `claude/setup-claude-environment-1jh61r`,
  klasör `tus-gis/`. Varsayılan dal farklıdır (`claude/vercel-labs-skills-ght9dl`); bu dalda çalış.
- **Repoda OLMAYANLAR:** slayt PDF'leri (`slides/*.pdf`, 161 MB, gitignore), Gemini anahtarı (`tus-gis/.env`),
  büyük görseller/PDF çıktıları. Yalnız `slides/txt/` (slayt metinleri) commit'li. Yeni ortamda slaytlar
  Drive "Kurul 3" klasöründen indirilir ya da kullanıcıdan istenir.
- **Repo herkese açık:** sohbet dökümü, anahtar, slayt, kullanıcının kişisel bilgisi commit'lenmez.
- **Paketler:**
  - Python: `reportlab pdfplumber pypdf Pillow numpy scipy fonttools`.
  - Sistem: `poppler-utils tesseract-ocr tesseract-ocr-tur ghostscript qpdf fonts-liberation fonts-dejavu`.
- **Python:** daima `python3 -I` (`bin/` sys.path'e eklenmez → betiklerde `sys.path.insert`).
- **Disk:** 2 GB altına inme.
- **Uzun iş:** arka planda çalıştır (araç en çok 10 dk bekler).

### 6.1 Soru şeması (`qb/proto/*.json`)
`deck, sec(full|practice), stem, o[5], a, src, tag(slayt|tus|banka|kitap|fakulte), why, x{yanlış harf: açıklama}, trap, p, hl, akilda`
- `p`: cevabın geçtiği slayt sayfası (PDF sayfa no).
- `hl`: o sayfadaki cümle, **slayt metninden birebir** (OCR bozukluğu dahil).
- `av`: 1 = açıklama 15.12'de Gemini ile yenilendi. Önerilen: 2 = Claude yazdı.
- Fakülte sorusu: `src` = `Arel çıkmış – 21-22 · S20`.
- Dosyalar:
  - `<deste>_part*.json` (üretim), `<deste>_bank*.json` (banka), `*_bankArel.json` (fakülte), `*_bankK1.json` (TUS/banka aktarımı).
  - mb_ozet / enterik / salmonella / neisseria / sporlu soruları `mbA/mbB/mbC/mbN/mbS_part*.json` dosyalarında.
- **Soru seçimi daima `deck` alanına göre** (dosya adına göre değil).

### 6.2 Ana betikler (`tus-gis/bin/`)
| Betik | İş |
|---|---|
| `proto.py <deste>` | Kitabı kurar (DECKS/BOOKS tanımları, sayfa düzeni, açıklama, SS, kart, anahtar). `proto.py arel` = tüm Arel çıkmışları. Aynı kökü (ilk 90 harf) bir kez alır; fakülte sorusu sınav etiketiyle ayrı tutulur |
| `slss.py` | Slayt kelime önbelleği (`idx/slwords/`), sarı fosfor + 4 renk altçizgi (`slide_full`), SS kırpma (`shot`: cevap cümlesi kırmızı çerçeve + lacivert ok) |
| `tus.py` | Yazı tipi kaydı, draw/wrap |
| `kur.sh <deste>...` | PDF kur → 60 MB üstüyse ghostscript sıkıştır → `GÜNCEL PDF: tus-gis/out/SORU_<d>.pdf (N MB)` |
| `metin.py <pdf> <deste>` | Slayt metni + OCR → `slides/txt/<deste>.txt` |
| `chk_proto.py <json>` | Şema + `hl` birebir kontrolü ("sorunlu 0" olmalı) |
| `durum.py` | Bütün destelerin sayıları |
| `bank2proto.py src/bank_meditus.md <deste> "<Bölüm>"` | Hazır bankadan slaytla doğrulanan soruları aktarır |
| `banka_deste.py` | Çıkmış TUS + banka adaylarından slaytta karşılığı olanları ekler (Gemini kapısıyla) |
| `fakulte_ekle.py` | `sol/exam` modüllerinden Arel sorularını ekler (sınav no + doğru şık ile tekrar kontrolü; `SS_YOK` listesi) |
| `dogrula.py` | Gemini kapısı: iki kör hakem + kanıt alıntısı; geçmeyen `qb/_red/` |
| `gensoru.py` | Gemini soru yazarı |
| `sik_aciklama.py` | Gemini ile yanlış şık açıklamaları |
| `aciklama.py` | 15.12: Gemini ile açıklama yenileme + SS yerini tüm destede arama |
| `calisma.py <deste> [--bas N --adet M]` | **YENİ (15.12):** Claude'un kendi yazması için çalışma kâğıdı: sıra no, kök, şıklar (doğru *), aday kanıt cümleleri K1..K5; dizin `qb/_calisma/<deste>.json` |
| `onar.py` | Doğru şık en uzunsa çeldiricileri düzeltir |
| `terfi.py` | Practice → full terfi |
| `geri_al.py` | Haksız elenenleri geri alır |
| `degisen.py` | Değişen desteleri bulur |
| `gen_eksik.sh` | Zamanlanmış toplu iş (Gemini). 15.12'de DURDURULDU |

- Kilitler:
  - `.kilit` uzun iş; `.kilit_json` kısa JSON yazma (yeniden oku + birleştir + `os.replace`).
  - `.kilit_durum` PDF durum kaydı. Aynı dosyaya iki süreç yazmasın.
- **Gemini (artık kullanılmayacak, bilgi için):**
  - Ücretsiz kota model başına günlük, 08:00 UTC'de sıfırlanır.
  - Lite modeller hızlı ama açıklama kalitesi orta; 15.12'de kota bitti.
  - Kullanıcı 15.12'de durdurttu.

### 6.3 Deste kodları ve durum (15.12, 16:45)
| Deste | Ders | Başlık | Slayt | Full | Practice | Arel | PDF |
|---|---|---|---|---|---|---|---|
| an_dil | ANATOMİ | Dil ve Diş Anatomisi | var | 197 | 150 | 7 | 48 MB |
| an_mide | ANATOMİ | Mide Anatomisi | var | 171 | 120 | 5 | 41 MB |
| an_karaciger | ANATOMİ | Karaciğer ve Safra Kesesi Anatomisi | var | 173 | 120 | 10 | 46 MB |
| an_pankreas | ANATOMİ | Pancreas ve Dalak Anatomisi | var | 171 | 120 | 7 | 48 MB |
| an_periton | ANATOMİ | Peritoneum | var | 173 | 120 | 11 | 42 MB |
| an_arter | ANATOMİ | Karın Organları Arterleri ve Portal Dolaşım | var | 153 | 91 | 4 | 46 MB |
| an_agiz | ANATOMİ | Ağız ve Tükürük Bezleri | **YOK** | 51 | 352 | 11 | – |
| an_pharynx | ANATOMİ | Pharynx ve Oesophagus | **YOK** | 171 | 194 | 6 | – |
| an_karin | ANATOMİ | Karın Kasları ve İnguinal Kanal | **YOK** | 170 | 120 | 8 | – |
| an_bagirsak | ANATOMİ | Bağırsaklar | **YOK** | 171 | 120 | 8 | – |
| hi_sindirim | HİSTOLOJİ | Sindirim Sistemi Histolojisi | var | **125** | **60** | 7 | 42 MB |
| hi_bagirsak | HİSTOLOJİ | İnce ve Kalın Bağırsak Histolojisi | var | 178 | 120 | 8 | 40 MB |
| hi_gelisim | HİSTOLOJİ (Embriyoloji) | Sindirim Sisteminin Gelişimi | var | 179 | 120 | 6 | 54 MB |
| hi_tukpank | HİSTOLOJİ | Tükürük Bezleri ve Pankreas | **YOK** | 171 | 120 | 5 | – |
| hi_ozmide | HİSTOLOJİ | Özefagus ve Mide | **YOK** | 176 | 120 | 6 | – |
| hi_kcsafra | HİSTOLOJİ | Karaciğer ve Safra Kesesi | **YOK** | 176 | 120 | 6 | – |
| fz_yapi | FİZYOLOJİ | Sindirim Sisteminin Yapısı ve Organizasyonu | var | 170 | 120 | 4 | 32 MB |
| fz_motilite | FİZYOLOJİ | Gastrointestinal Motilite | var | 177 | 120 | 21 | 36 MB |
| fz_salgi | FİZYOLOJİ | Sindirim Kanalının Salgı İşlevleri | var | 173 | 120 | 13 | 32 MB |
| fz_sindirim | FİZYOLOJİ | Gİ Kanalda Sindirim | var | 172 | 120 | 3 | 26 MB |
| fz_emilim | FİZYOLOJİ | Gİ Kanalda Emilim | var | 171 | 120 | 4 | 36 MB |
| fz_beslenme | FİZYOLOJİ | Beslenmenin Düzenlenmesi | var | 207 | 159 | 17 | 28 MB |
| bk_karb | BİYOKİMYA | Karbonhidrat Metabolizması | var | 217 | 263 | 32 | 35 MB |
| bk_lipit | BİYOKİMYA | Lipit Metabolizması ve Obezite | var | 191 | 126 | 20 | 36 MB |
| bk_protein | BİYOKİMYA | Protein Metabolizması | var | 191 | 121 | 20 | 59 MB |
| mb_ozet | MİKROBİYOLOJİ | Hayati Hoca – GİS Mikrobiyoloji Özeti | var | 171 | 121 | 0 | 36 MB |
| mb_enterik | MİKROBİYOLOJİ | Enterik Gram Negatif Bakteriler | var | 178 | 121 | 8 | 60 MB |
| mb_salmonella | MİKROBİYOLOJİ | Salmonella ve Shigella | var | 172 | 122 | 2 | 42 MB |
| mb_lab | MİKROBİYOLOJİ | Gram (–) Bakterilerin Tanısında Lab. Yöntemleri | var | 170 | 124 | 0 | 25 MB |
| mb_kivrik | MİKROBİYOLOJİ | Kıvrık Gram Negatif Çomaklar | var | 156 | 114 | 0 | 48 MB |
| mb_kucuk | MİKROBİYOLOJİ | Aerop Gram Negatif Küçük Basiller | var | 166 | 110 | 0 | 41 MB |
| mb_nonferm | MİKROBİYOLOJİ | Nonfermentatif Gram Negatifler | var | 150 | 90 | 0 | 36 MB |
| mb_neisseria | MİKROBİYOLOJİ | Neisseria ve Moraxella | var | 177 | 123 | 0 | 45 MB |
| mb_anaerob_gn | MİKROBİYOLOJİ | Fakültatif Anaerob Gram Negatif Basiller | var | 162 | 111 | 0 | 40 MB |
| mb_anaerop | MİKROBİYOLOJİ | Anaerop Bakteriler | var | 161 | 106 | 3 | 42 MB |
| mb_sporlu | MİKROBİYOLOJİ | Anaerop Sporlu Basiller | var | 309 | 78 | 3 | 52 MB |
| mb_chlamydia | MİKROBİYOLOJİ | Chlamydia ve Mycoplasma | var | 151 | 148 | 0 | 48 MB |
| mb_rickettsia | MİKROBİYOLOJİ | Rickettsia ve Nocardia | var | 161 | 88 | 0 | 37 MB |
| mb_borrelia | MİKROBİYOLOJİ | Borrelia ve Leptospira | var | 163 | 97 | 0 | 38 MB |
| mb_imm / mb_para / mb_viro | MİKROBİYOLOJİ | İmmünoloji / Parazitoloji / Viroloji (yalnız Arel çıkmışı) | yok | 23 / 8 / 7 | – | hepsi | Arel kitabında |

- Arel çıkmışları kitabı: `out/SORU_arel_cikmislar.pdf`, 303 soru, 99 sayfa, ~17 MB.
- Toplam (bütün dosyalar): 6760 full + 4989 practice. Slaytı olan 32 destede 5633 full.
- Slaytı olan 32 destenin PDF'i 15.12'de yeniden kuruldu (hepsi ≤60 MB).
- "YOK" olan 7 destenin soruları var ama slayt PDF'i olmadığı için kitabı kurulamıyor. Slayt Drive
  "Kurul 3" klasöründe olabilir; yoksa kullanıcıdan iste.

---

## 7. ŞU ANA KADAR YAPILANLAR (kronolojik özet)

- **28-29.11:**
  - İlk istek: TÜRKÇE TIP Drive'ındaki soruları özümse, soru bankasına ekle, SS'li çözüm hazırla.
  - "Sadece GİS komitesi". Dersler: anatomi, biyokimya, histoloji, embriyoloji, panel, fizyoloji (+ mikrobiyoloji).
  - Kaynak envanteri çıkarıldı: 22 soru bankası OCR'landı, 1273 TUS sorusu, 38 komite slaytı, 22 TUS kitabı.
- **29.11 – 2.12:**
  - Tek birleşik "GİS kitabı" (Tusdata tarzı, A4, 2 sütun, kremsi zemin) yapıldı. Son sürüm `GIS_v22c.pdf`:
    34 MB, 3129 soru.
  - Kullanıcı: "Tusdata soru bankası gibi olsun", "Ayrı ayrı yapma, hepsini bir arada yap",
    "Sayfalar çok düz, rengini kitaba benzet", bozuk sayfalara sert tepki.
  - Bu birleşik kitap yaklaşımı 7.12'de **deste başına ayrı Meditus tarzı PDF**'e döndü.
- **2.12:** Dışa aktarma istendi (`export/EXPORT.md`, skill dosyaları).
- **7-8.12:**
  - Sınav slaytları yüklendi (Hayati Hoca'nın önemli yerleri).
  - Format: Meditus prototipi; Lipit ve Rickettsia prototipleri.
  - Her slayttan 150–200 SS'li soru + 100 cevap anahtarı sonda practice.
  - Fosforlu ve altı çizili slaytlar. Kullanıcı altçizgiden memnun kalmadı: "gökkuşağı mı yaptım", "konu kısmını
    dedim", "özne/nesne".
  - Renk kuralı sonunda: kırmızı-siyah-lacivert-bordo, kalın, birleşik.
- **8-9.12:**
  - Hazır Meditus bankasından 1009 slayt-doğrulamalı soru aktarıldı.
  - Mikrobiyoloji desteleri ajanlarla yazıldı.
  - 13 yeni deste eklendi.
- **13-14.12:**
  - Kullanıcı token tasarrufu için ağır işin ücretsiz bir modele (Gemini) yaptırılmasını istedi; Claude "kumanda" olacaktı.
  - Gemini yazar + iki kör hakem kapısı (`dogrula.py`) kuruldu; zamanlanmış iş (03:04 ve 12:04) eklendi.
  - Mikrobiyolojide antibiyotik soruları çıkarıldı.
  - "Slaytta olmayan yerlerin sorusunu toplama" kuralıyla doğrulanamayanlar `_red`'e alındı.
- **15.12:**
  - Şikâyet 1: açıklamalarda alakasız slayt yeri, şık açıklaması yok, MD-TUS/çıkmış TUS'a iyi bakılmamış.
    Fakülte çıkmışlarının hepsi eklensin; benzerleri yazılsın.
  - Yapılan:
    - SS motoru "cevabın geçtiği cümle + lacivert ok" olarak yenilendi.
    - Arel 21-22 / 22-23 / 23-24 çıkmışlarından 108 yeni soru eklendi (toplam Arel 303).
    - Şık açıklamaları (`x`) ~%99 doldu (Gemini lite).
    - 1111 sorudaki "A) ..." şık öneki temizlendi.
    - TUS/banka aktarımından birkaç soru eklendi; PDF'ler yeniden kuruldu.
  - Şikâyet 2 (ekran görüntüsü, Rickettsia S30 "Benekli ateş grubu için hangisi YANLIŞTIR?"): SS 7. slayttaki
    "1. Benekli ateş grubu: ...17 türü insan" satırını gösteriyordu, cevap ise 13. slaytta ("Benekli ateş grubu
    konak hücre aktinlerini polimerize ederek hücreden dışarı çıkar. Tifüs grubunun bu iş için ilgili geni yok.").
    Açıklama tek cümleydi; "akılda kalsın" ilgisiz satır kopyasıydı ve □ glifi vardı.
  - Ölçüm (5633 full soru):
    - 3828'inde gerekçe kısa (<110 harf).
    - 4187'sinde "akılda kalsın" = slayt satırının kopyası.
    - 4160'ında tuzak yok.
    - ~917'sinde SS doğru şıkla ilgisiz satırı gösteriyor.
    - 312'sinde □ glifi (render'da temizlendi).
  - Gemini ile toplu yenileme başlatıldı (`aciklama.py`: aday cümleler + model seçimi + ikinci model hakem):
    mb_rickettsia 153, mb_chlamydia 128, mb_sporlu 257, mb_neisseria 67 soru yenilendi, sonra kota bitti.
  - Kullanıcı: "**Ya bu repoları durdursana ya sen kendin hazırla soruları**" → Gemini işleri ve zamanlanmış görev
    durduruldu. Claude'un kendi yazacağı akış için `bin/calisma.py` yazıldı.

---

## 8. AÇIK SORUNLAR (15.12, 16:45)

1. **Açıklama kalitesi (EN ÖNEMLİ):** yukarıdaki ölçüm. Claude kendisi yazacak (§10-1).
2. **SS kırpma:**
   - Yakın kırpma bazen satırın başını kesiyor (ör. Rickettsia aktin cümlesi "...ıbu konak hücre" diye başlıyor).
     Çözüm: `slss.shot` kırpmasında çerçevenin bulunduğu satırların tam genişliği (aynı yükseklikteki tüm
     kelimeler) + 1 satır bağlam alınmalı. Sürüm anahtarı `v24` → `v25` yapılırsa önbellek yenilenir.
   - SS altındaki "Bu PDF'te sayfa N — cevabın geçtiği cümle kırmızı çerçevede, lacivert okla gösterildi" yazısı
     sütuna sığmayıp yandaki sütuna taşıyor → kısalt (ör. "s. N — cevap kırmızı çerçevede, lacivert okla").
3. 7 destenin slayt PDF'i yok (§6.3).
4. Hedefin altında kalanlar: hi_sindirim (125/60), an_arter (153/91), mb_nonferm (150/90), mb_sporlu practice 78,
   mb_rickettsia practice 88, mb_borrelia practice 97. Kullanıcının son hedefi: her slayttan 350 soru.
5. Banka/TUS aktarımı yarım: ~836 adaydan ~260'ı işlendi, ~570 kaldı. Slaytta doğrulanmayan alınmaz.
6. Fakülte tarzı yeni sorular ("ona benzer sorular") henüz yazılmadı.
7. PDF boyutu sınırda: bk_protein 59 MB, mb_enterik 60 MB. Soru eklenince sıkıştırma gerekir.

---

## 9. HATA DEFTERİ (geçmiş hatalar — TEKRARLAMA)

- **SS alakasız yeri gösterdi.** Kökteki kelimeye göre satır seçmek yanlış. Cevabın (doğru şıktaki bilginin)
  geçtiği cümleyi TÜM destede ara. Emin değilsen SS koyma.
- **Açıklama tek cümle, şık açıklaması yok, akılda kalsın slayt satırı kopyası** → §3 formatı eksiksiz uygulanmalı.
- **Fakülte SS eşleşmeleri** çoğu zaman alakasız çıktı → elle bak; uymayanı `fakulte_ekle.SS_YOK`'a yaz (SS'siz girer).
- **Fakülte sorusu tekrar kontrolü:** yalnız köke bakma; sınav no (yıl+S) ve kök+DOĞRU ŞIK birlikte.
  Aynı kök farklı cevap = ayrı soru. Docx'teki işaretli cevabı tek tek doğrula (22-23 S9 yanlış işaretliydi).
- **Kitap globları** desteye ait TÜM dosyaları kapsamalı (mb_sporlu_part'taki 156 soru dışarıda kalmıştı).
  Soru sayımı `_part*` ve `_bank*` dosyalarının ikisini de kapsar. Seçim `deck` alanına göre.
- **pdftotext resim sayfalarını boş verir** → slayt metni daima `slides/txt` (OCR'lı). 14 deste karışıktı.
- **`slides/fz_sindirim.pdf` bir ara salgı destesinin kopyasıydı** → slayt eşleşmesini içerikten kontrol et.
- **Altçizgi:** "gökkuşağı" gibi rastgele renk yok. Yeşil yok. Parçalar birleşik, kalın, satır sırasıyla
  kırmızı-siyah-lacivert-bordo. Sabit 4 pt kovası bir satırı ikiye bölüp çizgiyi kırıyordu → alt kenara göre grupla.
- **Doğru şık en uzun olmasın**; çeldiricinin kelimelerinin yarısı destede geçmeli (uydurma terim olmasın).
- **PDF > 60 MB** → gs sıkıştır. Başarısız kurulumda eski PDF "güncel" sayılmaz (mtime kontrolü).
  Dosyayı MUTLAK yolla gönder.
- **"Bitti" demeden** doğrulama komutunu çalıştır, çıktıyı oku; ajan raporunu dosya/diff ile kontrol et.
- **Uzun işi ön planda çalıştırma** (araç 10 dk bekler) → arka plan + süre bütçesi. Python çıktısı tamponlanır;
  `-u` kullan (zaman aşımında log kaybolmuştu).
- **Aynı dosyaya iki süreç yazmasın** → kilit (`.kilit_json`): yeniden oku, birleştir, `os.replace`.
- **Kural değişince haksız elenenleri** `geri_al.py` ile geri koy; elle silme.
- **Zamanlanmış görev** oturuma bağlı olmalı (taze oturumda `.env` ve slayt PDF'leri yok).
- **Klon/indirme öncesi `df`**; 2 GB altına inme (426 repo klonu diski 723 MB'a düşürmüştü).
- **Kullanıcıya teknik değer söylemeden önce kodda doğrula** (slayt DPI: ≤60 s. 220, ≤85 s. 180, üstü 150; SS 300).
- **Gemini (kullanılırsa):**
  - Kota MODEL başına günlük.
  - Düşünme token'ı çıktıyı keser → `maxOutputTokens` 32768 + `thinkingLevel`.
  - Lite modellerle ağır iş verimsiz (banka 55 dk'da 263 adaydan 9 soru).
  - Kota hatasında soruyu "denendi" diye işaretleme.
- **Mikrobiyolojide antibiyotik/tedavi** kökte ya da doğru şıkta varsa soru çıkar (fakülte hariç).
- **Kullanıcı "hepsini tara" derse** anahtar kelimeyle süzme; her öğeyi tek tek değerlendir.
- **Yanlış sürüm kaydı düzeltme:** aynı sorunun iki kopyası (bank / fakülte) farklı metinli olabilir; düzeltmeyi
  doğru kopyaya yap (k3#59 örneği).

---

## 10. YAPILACAKLAR (öncelik sırasıyla)

### 10-1. Açıklamaları Claude yazsın (bütün full sorular, deste deste)

- **Sıra:** kullanıcının o an çalıştığı deste önce (15.12'de Rickettsia'daydı), sonra diğer mikrobiyoloji
  desteleri, sonra anatomi, fizyoloji, biyokimya, histoloji.
- Gemini'nin yazdığı (`av=1`) 4 deste de gözden geçirilip yeniden yazılmalı (kullanıcı Gemini'ye güvenmiyor).
- **Akış:**
  1. `python3 -I bin/calisma.py <deste> --bas 1 --adet 40` → çalışma kâğıdı: kök, şıklar (doğru *), aday kanıt
     cümleleri K1..K5 (cevabın geçebileceği slayt cümleleri, sayfa no ile). Gerekirse `slides/txt/<deste>.txt`'e bak.
  2. Her soru için yaz:
     ```
     @<sıra no> K<n>   (kanıt cümlesi; yoksa K0 = SS yok)
     W: gerekçe (2-3 cümle, **kalın** terimler; olumsuz kökte doğru şıktaki ifadenin neden yanlış olduğu + doğrusu)
     A: / B: / C: / D: / E: (yalnız 4 YANLIŞ şık; her biri o şıkka özgü 1 cümle)
     T: tuzak (1 cümle)
     H: akılda kalsın (2-4 cümle, karşılaştırmalı özet; slayt satırını kopyalama)
     ```
  3. Uygulama betiği (yazılacak, `bin/uygula.py`):
     - Blokları okur, `qb/_calisma/<deste>.json` dizininden soruyu bulur (kök + şıklar anahtarı).
     - `why`, `x`, `trap`, `akilda` alanlarını yazar; K seçilmişse `p`/`hl`'yi o cümleye çevirir; `av=2` koyar.
     - `.kilit_json` altında çalışır; 4 yanlış şık eksiksiz mi, K geçerli mi kontrol eder.
  4. `bash bin/kur.sh <deste>` → PDF ≤60 MB → gönder → commit + push.
- Örnek (Rickettsia, doğru cevap C "Aktin polimerizasyonu geni yoktur"):
  - W: "**Aktin polimerizasyonu geni benekli ateş grubunda VARDIR**; bu grup konak aktinlerini polimerize ederek
    hücreden çıkar ve hücreden hücreye yayılır. Bu gen **tifüs grubunda yoktur**; tifüs grubu konak hücre ölünce salınır."
  - T: "Aktin özelliğini tifüs grubuyla karıştırma."
  - H: "Benekli ateş (R. rickettsii, R. akari): aktin VAR → hücreden hücreye yayılır. Tifüs (R. prowazekii,
    R. typhi): aktin YOK → hücre ölümüyle salınır, dışarıda kararsızdır, çabuk ölür."
  - SS: 13. slayttaki aktin cümlesi.

### 10-2. SS kırpma ve alt yazı düzeltmesi
§8-2. Düzeltip bütün PDF'leri yeniden kur.

### 10-3. Eksik soruları Claude yazsın
- Hedef: her deste en az 200 full + 150 practice; kullanıcının son isteği 350.
- Önce fakülte (Arel) tarzı sorular (`sol/exam/*.py` örneklerine bak; Arel soruları kısa, net, I-II-III ve
  eşleştirme tipleri var).
- Her soru slayt cümlesine dayanmalı (`p` + birebir `hl`).
- Practice soruları full'den farklı ve yeni olmalı.

### 10-4. Çıkmış TUS + MD-TUS + diğer bankalar
- Kaynaklar: `qb/all_tt.json`, `qb/bank_cand.json`, `qb/banks/`.
- Slayt konusuyla örtüşen ve cevabı slaytta doğrulanan soruları ekle (kök/şık değişmeden, `src`=kaynak+yıl,
  `tag`=tus/banka).

### 10-5. Slaytı olmayan 7 deste
- an_agiz, an_pharynx, an_karin, an_bagirsak, hi_tukpank, hi_ozmide, hi_kcsafra.
- Drive "Kurul 3" klasöründe ara; yoksa kullanıcıdan iste.
- Slayt gelince: `metin.py` → DECKS → `chk_proto` → `proto.py` → gönder.

### 10-6. Her adımdan sonra
- `DEVAM.md`'yi güncelle, commit + push. Commit mesajına sohbet dökümü/anahtar koyma.

---

## 11. YENİ HESAPTA KURULUM

1. Claude Code (web veya uygulama) → bu repo: `vy4kz587tj-design/A`, dal `claude/setup-claude-environment-1jh61r`.
2. Ortam ağ izni: `drive.google.com`, `drive.usercontent.google.com` (slayt/çıkmış indirme). Google Drive
   bağlayıcısı bağlı olmalı (kullanıcının Drive'ı).
3. Paketler (§6). Slaytları Drive "Kurul 3" klasöründen indir → `tus-gis/slides/<deste>.pdf`.
   Dosya adı eşlemesi §5.2'de; kelime önbelleği `idx/slwords` ilk kurulumda oluşur.
4. İzin modu: bypassPermissions (kullanıcı izin pencerelerinden bıktı).
5. `tus-gis/CLAUDE.md` (kısa kurallar + hata defteri) ve `tus-gis/DEVAM.md` (durum) repoda.
   Bu belge onların birleşik ve genişletilmiş hâli.

---

## 12. KULLANICININ ÖZEL CÜMLELERİ (aynen akılda tut)

- "Slide'ın dışındaki yerlerden soru sorma." / "Slaytta olmayan yerlerin sorusunu toplama."
- "şu sorunun açıklamasını slayttan bul, böyle büyükçe lacivert okla göster... Sen böyle saçma sapan bir yeri gösteriyorsun."
- "Böyle açıklama mı olur... adam gibi açıklama yap." (15.12, Rickettsia ekran görüntüsü)
- "Ya bu repoları durdursana ya sen kendin hazırla soruları." (15.12)
- "Çıkmış soruların hepsini de ekle... Arel Üniversitesi'nin... Ona benzer sorular da hazırla."
- "MD-TUS soru bankasına iyice bakmamışsın, tüm TUS sorularına... Çıkmış TUS sorularına iyice bakmanı istiyorum."
- "Altını da böyle lacivert, siyah, bordo renklerle çizmeni istiyordum." / "yeşil demişim, pardon" / "birleştir" / "az daha kalın çiz".
- "Öznesine nesnesine vurgusuna dikkat ederek çiz, okurken renklere göre okuyacağım."
- "Akılda kalsın kutuları... uzun kalsın" / "Akılda tutma diye tablo vardı, Meditus'ta yapmıştın."
- "200 tanesi SS'li altında açıklaması, okla gösterilmiş... sonra 100 soru cevap anahtarı en sonda, ben kendim çözeyim."
- "Her slayttan 350 soru yap." (14.12)
- "Bir de mikrobiyolojide hoca antibiyotik sormuyor."
- "Hayati Hoca önemli yerler demiş zaten. Oradan çıkacak." / "hoca sadece buraya bakın demiş."
- "Slaytları başına koymayı unutma." / "Slaytları ayrı ayrı yap."
- "DPI yüksek olsun." / "Sayfalar çok düz, rengini kitaba benzet."
- "Hata olmasın." / "Tekrar tekrar kendi yanlışlarını görerek baksan."

---

## 13. GİS DIŞI KONULAR — BU İŞE DAHİL DEĞİL

Sohbetlerde geçti ama GİS soru kitabıyla ilgisi yok. Yeni hesapta GİS işi için kullanma:

- **GitHub repoları:**
  - 28-29.11'de verilen tek tek repolar.
  - 8.12'deki 155 repoluk liste.
  - 13-14.12'deki 307 repoluk kurulum listesi (`cundaai/kurulum`, `selahattinunlu/harika-github-repolari` ...).
  - Yıldızlama (starred), repo sayma, "bütün repoları tara" istekleri.
  - Kurulum raporları repoda: `export/REPO_TARAMA.md`, `export/kurulum_raporu.md`, `export/repo_gorevleri.md`,
    `export/tum_repolar.txt`.
- **Beceri paketleri:**
  - ECC, Superpowers, gstack, REA, OmniRoute, 9Router, MoneyPrinterTurbo (`github-beceri-kutuphanesi`).
  - agency-agents, karpathy-guidelines.
  - "Kullanmadığın skilleri yedekle/kapat" isteği (`.claude/skills_pasif/`).
  - Not: `slayt-soru-pdf-meditus` becerisi GİS formatının eski tarifidir; bu belgedeki §3 daha günceldir.
- **Netflix replikası** isteği (28.11).
- **YouTube kanalı** (@haftaninpopulerrepolari) videolarındaki repoların kurulması.
- **Ortam/araç işleri:**
  - Bulut ortamı açılış betiği, Groq/Gemini'yi başka hesaplara entegre etme.
  - "İkinci parti ücretsiz site/uygulama" araştırması, "token tasarrufu için başka yapay zekâ" fikri.
  - Bunların GİS'e etkisi yalnız şu: kullanıcı 15.12'de Gemini'yi bıraktı, Claude kendisi yazacak.
- **Kişisel mesaj:** 14.12'de yanlışlıkla gönderilen Arapça sesli mesaj dökümü ve çevirisi (kullanıcı sildirdi).
- **Gizli:** 13.12'de sohbete yapıştırılan bir API anahtarı/belirteç. Bu belgeye konmadı; hiçbir yere yazma.

---

_(Kullanıcı mesajlarının tam dökümü yalnız kullanıcıya gönderilen kopyada; repo herkese açık olduğu için buraya konmadı.)_
