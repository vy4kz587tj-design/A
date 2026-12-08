# GİS soru kitabı
Devir notu: `DEVAM.md` (sadece gerekirse oku). Türkçe, izin isteme, they/them, her deste ayrı PDF ≤60 MB, sahte soru yok, tek ajan.

## Token minimum
- Çıktıyı daima kırp (`| tail -20`), büyük dosyayı Read ile açma, `grep`/`python3 -I` kullan.
- Bağımsız komutları TEK çağrıda birleştir; iş + commit + push aynı çağrıda.
- Arka plan işini yoklama; bildirim gelince bak. Ajan raporu en fazla 3 satır.
- Cevaplar kısa; tablo/özet sadece istenirse.

## Komutlar
`python3 -I bin/bank2proto.py src/bank_meditus.md <deste> "<Bölüm>"` · `bin/chk_proto.py qb/proto/X.json` (sorunlu 0) · `bin/proto.py <deste>` · `bin/durum.py`

## Şema
`deck, sec(full|practice), stem, o[5], a, src, tag, why, x{yanlış}, trap?, p, hl(birebir), akilda`
