# Hızlı Tekrar

Telefonda açılan spot bilgi ve soru uygulaması. Kurul, ders ve konu seçilir; spotlar numaralı listeden ya da yana kaydırılan kartlardan okunur. Ayrıca çıkabilecek sorular, çıkmış sorular, görseller, tablolar, kodlamalar, deneme ve karışık tekrar bölümleri var. Favoriler, hatalı işaretlenenler, kaldığın yer, günlük hedef ve karışık deste telefonda hatırlanır.

| Dosya | İçinde ne var |
|---|---|
| `spotlar/<konu>.txt` | Spotların kendisi. Her satır: `slayt no \| başlık \| gövde`. Gövdede ` // ` alt satır, ` ~~ ` sonrası kodlama. Tablolu kart: `[tablo] Sütun :: Terim; açıklama // … ;; Sütun :: …` |
| `sorular/<konu>.txt` | Çıkabilecek sorular. Biçimi aşağıda. |
| `gorsel/*.webp` | Soruların görselleri. Slayt görüntülerinden kırpılır; telifli oldukları için depoda tutulmaz, yalnız uygulamaya yüklenir. |
| `cikmis.json` | Çıkmış sınav soruları. Ham sınav dosyalarından üretilir, depoda tutulmaz. |
| `konular.py` | Kurul, ders ve konu sırası, adları, renkleri |
| `derle.py` | Spotları ve soruları denetler; `spotlar.json`, `sorular.json` ile `index.html` içindeki listeleri üretir |
| `index.html`, `spotlar.json`, `sorular.json`, `cikmis.json`, `yazi.css`, `gorsel/` | Uygulama. Hepsi aynı klasörde yayımlanır. `yazi.css` tablolu kartların yazı tipidir (Comic Relief, SIL OFL 1.1). |

## Soru biçimi

Dosyanın ilk satırı `# <konu adı>`, sorular arasında bir boş satır:

```
? 62 | F22 K23 | Soru kökü
! gorsel-adi.webp
+ doğru şık
- yanlış şık (dört tane)
= Kısa açıklama
```

İlk alan spotun dayandığı slayt numaraları, ikincisi bu bilginin çıktığı sınavların kodu (çıkmadıysa `-`): `K21-K24` kurul, `F21-F23` final, `B21-B23` bütünleme, `X` yılı yazılı olmayan sınav. Kökte ` // ` alt satıra geçirir. `!` satırı yalnız görselli soruda bulunur; aynı görsel birden çok soruda kullanılabilir.

`derle.py` her soruda dört yanlış bir doğru şık olmasını, uzunlukları, görselin varlığını, sınav kodunu, aynı kökün iki kez geçmemesini ve doğru şıkkın belirgin biçimde en uzun olmamasını denetler. Mikrobiyoloji sorularında ilaç ve tedavi geçmez.

## Çalıştırma

Spot ya da soru eklemek, düzeltmek: ilgili `.txt` dosyasını değiştir, `python3 hizli-tekrar/derle.py` çalıştır, değişen dosyaları yeniden yayımla. Yayındaki bir spotun ya da sorunun metni değişirse o kartın favori işareti silinir.

Başlıkların sonundaki üç nokta, madde işaretleri ve noktalı virgül gösterilirken eklenir; dosyaya yazılmaz.

Spotlar ve sorular ders slaytlarından yazıldı. Slaytlar telifli olduğu için depoda yok; elinde slayt metni varsa `derle.py --slayt KLASOR` spotları ve soruları onunla karşılaştırır, `--konu <konu>` tek konuyla sınırlar.
