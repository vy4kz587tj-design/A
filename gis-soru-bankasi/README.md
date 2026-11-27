# GİS Kurulu Soru Bankası

Dönem II Gastrointestinal Sistem ve Metabolizma ders kurulu için, **ders slaytlarından,
lab atlasından ve pratik defterlerinden** üretilmiş 1289 soruluk bankanın kaynak dosyaları.

## İçerik

| Bölüm | Konu | Soru |
|---|---|---|
| Anatomi | Mide, dil-diş, farinks-özefagus, karın kasları-inguinal kanal, ağız-damak-tükürük bezleri | 319 |
| Histoloji | Özefagus-mide, ince-kalın bağırsak, ağız ve bağlantılı yapılar, tükürük bezleri-pankreas | 219 |
| Histoloji pratik | Pratik defterindeki preparatlar (37–50) | 75 |
| Tıbbi biyokimya | Karbonhidrat metabolizması | 95 |
| Tıbbi mikrobiyoloji | Enterik gram negatifler, Salmonella-Shigella, Neisseria-Moraxella, Rickettsia-Nocardia, Chlamydia-Mycoplasma, Borrelia-Leptospira | 411 |
| Anatomi laboratuvarı | Atlas (maket) soruları | 83 |
| Anatomi pratik | Pratik defterindeki maket ve kesit fotoğrafları | 87 |

64 soru gerçek çıkmış sınav sorusudur (21/22, 22/23, 23/24, 24/25); yalnızca slaytta
karşılığı olanlar alınmıştır.

## Dosyalar

- `sorular/sorular_<konu>.py` — soru listesi `Q` ve her sorunun slayttaki gerekçe
  cümlesi `R`. Soru biçimi: `(soru, (A,B,C,D,E), "doğru harf", slayt_sayfası, flag)`.
  `flag` 1 ise komite sorusu, `("24/25","S32")` gibi bir demet ise çıkmış sorudur.
- `sorular/sorular_lab.py` — lab soruları; ek olarak etiketin atlas sayfasındaki
  piksel kutusu ve mod (`mask` = etiketi kapat, `show` = kanıtı göster) içerir.
- `arac/build.py` — slayt PDF'inden fosforlu/altı çizili slayt sayfaları, soru
  blokları, kırmızı oklu kesit ve cevap anahtarı üretir.
- `arac/build_all.py` — bütün desteleri tek tek derler (`JQ` ve `PFX` ortam değişkenleri).
- `arac/build_lab.py` — atlas sayfalarından lab bölümünü üretir.
- `arac/build_prep.py` — pratik defterlerinden (preparat/maket fotoğrafı) pratik bölümlerini üretir.
- `arac/make_vols.py` — kitabı yükleme sınırına sığan ciltler hâlinde üretir.
- `arac/make_book.py` — kapak, içindekiler ve yüksek verimli konular sayfasını
  üretip bütün bölümleri tek kitapta birleştirir.
- `arac/check_rat.py` — her gerekçenin ilgili slayt sayfasında birebir geçtiğini doğrular.
- `arac/ocr_labels.py`, `arac/lab_pool.py` — atlas sayfalarındaki etiketleri OCR ile
  koordinatlarıyla çıkarır.
- `arac/meditus_tags.json` — anatomi sorularının Meditus Anatomi kitabındaki konu sayfaları
  (yalnızca sayfa referansı; kitaptan metin veya görsel kopyalanmamıştır).

## Yeniden üretme

Slayt PDF'leri ve atlas bu depoda değildir (telifli ders materyali). Aynı adlarla
çalışma klasörüne konduğunda:

```bash
python3 arac/build_all.py mide dil farinks karin agiz ozmh bagirsak agizhisto tukpank \
        karb enterik salmshig neisseria ricnoc chlamyc borlep
python3 arac/build_lab.py
python3 arac/make_book.py
```

`check_rat.py` ile her set, slayt metnine karşı doğrulanır:

```bash
python3 -I arac/check_rat.py sorular_karb txt/<slayt>.txt
```

## Kurallar

- Soru ve cevaplar yalnızca slaytta/atlasta açık karşılığı olan bilgiden üretildi.
- Çıkmış soruların cevapları slayta göre belirlendi; resmî cevap anahtarı değildir.
- Slaytla çelişen çıkmış sorular alınmadı; slayt hataları soru üretiminde kullanılmadı.
- Hiçbir kitaptan soru veya sayfa kopyalanmadı.
