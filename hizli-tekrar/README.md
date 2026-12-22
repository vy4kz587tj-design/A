# Hızlı Tekrar

Telefonda açılan spot bilgi uygulaması. Kurul, ders ve konu seçilir; spotlar numaralı listeden ya da yana kaydırılan kartlardan okunur. Favoriler, kaldığın yer ve karışık deste telefonda hatırlanır.

| Dosya | İçinde ne var |
|---|---|
| `spotlar/<konu>.txt` | Spotların kendisi. Her satır: `slayt no \| başlık \| gövde`. Gövdede ` // ` alt satır, ` ~~ ` sonrası kodlama. Tablolu kart: `[tablo] Sütun :: Terim; açıklama // … ;; Sütun :: …` |
| `konular.py` | Kurul, ders ve konu sırası, adları, renkleri |
| `derle.py` | Spotları denetler, `spotlar.json` ile `index.html` içindeki konu listesini üretir |
| `index.html`, `spotlar.json`, `yazi.css` | Uygulama. Üçü aynı klasörde yayımlanır. `yazi.css` tablolu kartların yazı tipidir (Comic Relief, SIL OFL 1.1). |

Spot eklemek ya da düzeltmek: ilgili `.txt` dosyasını değiştir, `python3 hizli-tekrar/derle.py` çalıştır, değişen dosyaları yeniden yayımla. Yayındaki bir spotun metni değişirse o spotun favori işareti silinir.

Başlıkların sonundaki üç nokta, madde işaretleri ve noktalı virgül gösterilirken eklenir; dosyaya yazılmaz.

Spotlar ders slaytlarından yazıldı. Slaytlar telifli olduğu için depoda yok; elinde slayt metni varsa `derle.py --slayt KLASOR` spotları onunla karşılaştırır.
