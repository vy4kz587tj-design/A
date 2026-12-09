# Ajan talimatı: desteyi 170 full + 120 practice'e tamamla

Çalışma dizini: /home/user/a/tus-gis. Sana verilen her deste için sırayla:

1. Mevcut soruları say: `qb/proto/<glob>` (glob aşağıda). full/practice sayısını ve mevcut kökleri (stem) çıkar.
2. Eksiği yaz: hedef toplam **≥170 full, ≥120 practice**. Mevcut kökleri TEKRARLAMA.
3. Kaynak SADECE `slides/txt/<deste>.txt` (`=== SLAYT i ===` başlıklı). Slayt dışı bilgi YASAK. Sahte/şablon soru YASAK.
   Bütün slaytlara yay; mekanizma, vaka, "hangisi yanlıştır", karşılaştırma soruları.
4. Yeni dosya adı: `qb/proto/<önek>_partN.json` (N mevcutlarla çakışmasın; ≤60 soru/dosya, JSON array).
   Önek: genelde deste adı. İstisna: mb_ozet→`mbA`, mb_enterik→`mbB`, mb_salmonella→`mbC`.
5. Her dosyadan sonra `python3 -I bin/chk_proto.py qb/proto/<dosya>` → "sorunlu 0" olana kadar düzelt.
6. Commit/push YAPMA. Büyük dosyaları Read ile açma; python ile işle, çıktıyı kırp.

## Şema
{"deck":"<deste>","sec":"full","stem":"...","o":["A","B","C","D","E"],"a":"C","src":"Komite slaytı","tag":"slayt",
 "why":"**kalın** 1-3 cümle slayttan","x":{"A":"...","B":"...","D":"...","E":"..."},"trap":"...","p":16,
 "hl":"slayttan BİREBİR 4-11 kelime","akilda":"kısa alıntı"}
- full: `x` (yanlış şıkların açıklaması) ZORUNLU. practice: `x` opsiyonel.
- `a` ∈ ABCDE, tam 5 şık; cevaplar A–E'ye dengeli (~%20).
- `hl` = txt'deki bir satırdan BİREBİR kelime dizisi (OCR bozuksa aynen); `p` = o slayt no.
  chk_proto `slss.locate(deck,p,hl)` ≥0.60 ve en iyi sayfa = p ister. Sorunluysa p'yi locate'in döndürdüğü sayfaya ayarla.
- Slayt metni çok azsa (görsel ağırlıklı) yazılabildiği kadar yaz, uydurma.

## Rapor (en fazla 3 satır)
Her deste: `<deste> full X practice Y sorunlu 0`.
