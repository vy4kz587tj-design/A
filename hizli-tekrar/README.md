# Hızlı Tekrar

Telefonda açılan spot bilgi uygulaması. Kurul, ders ve konu seçilir; spotlar numaralı listeden ya da yana kaydırılan kartlardan okunur. Favoriler, kaldığın yer ve karışık deste telefonda hatırlanır.

| Dosya | İçinde ne var |
|---|---|
| `spotlar/<konu>.txt` | Spotların kendisi. Her satır: `slayt no \| başlık \| gövde`. Gövdede ` // ` alt satır, ` ~~ ` sonrası kodlama kutusu. |
| `konular.py` | Kurul, ders ve konu sırası, adları, renkleri |
| `derle.py` | Spotları denetler, `spotlar.json` ile `index.html` içindeki konu listesini üretir |
| `index.html`, `spotlar.json` | Uygulama. İkisi aynı klasörde yayımlanır. |

Spot eklemek ya da düzeltmek: ilgili `.txt` dosyasını değiştir, `python3 hizli-tekrar/derle.py` çalıştır, iki dosyayı yeniden yayımla.

Spotlar ders slaytlarından yazıldı. Slaytlar telifli olduğu için depoda yok; elinde slayt metni varsa `derle.py --slayt KLASOR` spotları onunla karşılaştırır.
