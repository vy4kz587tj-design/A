# GİS soru kitabı — çalışma kuralları (kısa)

Ayrıntılı devir notu: `DEVAM.md`. Bu dosya her oturumda otomatik yüklenir, kısa tutulmalı.

## Kullanıcı tercihleri
Türkçe konuş · izin isteme, direkt yap · they/them · dosyaları SendUserFile ile gönder ·
her deste AYRI PDF, ≤60 MB · sahte/şablon soru yasak · aynı anda tek ajan · **token tasarrufu öncelikli**.

## Token tasarrufu kuralları
- Büyük dosyaları Read ile açma: `grep`/`python3 -I` ile süz, çıktıyı `| tail -20` ile kırp.
- Hazır soru bankasını elle yazma: `python3 -I bin/bank2proto.py src/bank_meditus.md <deste> "<Bölüm adı>"`.
- Durum için: `python3 -I bin/durum.py` (tek satır/deste).
- PDF üretimini arka planda çalıştır (`run_in_background`), çıktının sadece son satırını oku.
- Pasif beceriler `/home/user/a/.claude/skills_pasif/` altında; gerekirse `skills/` içine taşı.

## Komutlar
```
python3 -I bin/chk_proto.py qb/proto/<dosya>.json   # sorunlu 0 olmalı
python3 -I bin/proto.py <deste>                     # out/SORU_<deste>.pdf
python3 -I bin/slss.py <deste> <sayfa> "ifade"      # tek SS testi
```

## Soru JSON şeması
`deck, sec(full|practice), stem, o[5], a(A-E), src, tag, why, x{yanlış şıklar}, trap?, p, hl(slayttan birebir), akilda`
