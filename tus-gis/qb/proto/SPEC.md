# Soru yazım şartnamesi (GİS komitesi — slayttan soru kitabı)

Öğrenci: Arel Üniversitesi Tıp, Dönem II, 3. Ders Kurulu (GİS). Sınav çok yakın. Amaç: her slayt destesinden
TUS/komite tarzı, 5 şıklı, TEK doğru cevaplı, kaliteli Türkçe sorular. **Slaytın dışına çıkan soru YAZMA.**
Her sorunun cevabı slaytta açıkça yazıyor olmalı.

## Kaynaklar (proje kökü: /home/user/A/tus-gis)
- Slayt metni, slayt slayt: `slides/txt/<deste>.txt` (`=== SLAYT n ===` başlıkları = PDF sayfa numarası = `p`)
- Slayt PDF'i: `slides/<deste>.pdf` (gerekirse Read aracıyla sayfa görseline bakabilirsin, `pages` parametresi ile, ≤20 sayfa)
- Çıkmış/banka soruları (yalnızca slayt kapsamındakileri al, kelimesi kelimesine slaytla doğrulanabilenleri):
  - `src/proto_*.txt` : öğrencinin eski derlemesi; Arel fakülte çıkmışları "(2023-24 Kurul 3, çıkmış)", "(Fakülte komite
    sınavında sorulmuş)" ve "(ÖSYM TUS'ta sorulmuş soru)" etiketli. **Arel fakülte çıkmışlarına öncelik ver.**
  - `qb/all_tt.json` (1273 ÖSYM TUS sorusu: stem, o, a, exam, ders) ve `qb/bank_cand.json` (soru bankaları: bank, stem, o, a, exp).
    OCR kaynaklıdır; metni düzelterek kullan. Python ile anahtar kelimeyle süz.
  - Alınan çıkmış/banka sorusunun cevabını slayttan kontrol et; slaytta yoksa ALMA.

## Çıktı
`qb/proto/<deste>_partN.json` dosyaları (N=1,2,3…), her biri ≤60 soruluk JSON listesi. Dosyaları Python betiğiyle
(json.dump, ensure_ascii=False) yaz; betikleri `/tmp/claude-0/-home-user-A/c4d80eee-51dd-5bc9-b682-62910ffb21a8/scratchpad/` altına koy.
Her parçadan sonra doğrula:  `cd /home/user/A/tus-gis && python3 -I bin/chk_proto.py qb/proto/<deste>_partN.json`
Hata veren her soruyu düzelt (çoğunlukla `hl`/`p` uyuşmazlığı) ve yeniden çalıştır; sorunlu 0 olana kadar.

Her soru nesnesi:
```json
{
 "deck": "fz_salgi",                 // slides/ altındaki dosya adı (uzantısız)
 "sec": "full",                      // "full" = SS'li açıklamalı bölüm; "practice" = sonda cevap anahtarlı deneme
 "stem": "Mide pariyetal hücrelerinden salgılanan ve B12 emilimi için gerekli olan madde hangisidir?",
 "o": ["Pepsinojen", "Gastrin", "İntrensek faktör", "Mukus", "Sekretin"],
 "a": "C",
 "src": "Komite slaytı",             // ya da "ÖSYM TUS İlkbahar 2019", "2023-24 Kurul 3, çıkmış", "TUSEM Fizyoloji" vb.
 "tag": "slayt",                     // "slayt" | "fakulte" (Arel çıkmış) | "tus" (ÖSYM) | "banka"
 "why": "**İntrensek faktör** pariyetal (oksintik) hücrelerden HCl ile birlikte salgılanır; ileumda B12 emilimini sağlar.",
 "x": {"A": "Pepsinojen esas (peptik) hücreden.", "B": "Gastrin antrum G hücresinden.",
       "D": "Mukus müköz boyun hücresinden.", "E": "Sekretin duodenum S hücresinden."},
 "trap": "Pernisiyöz anemide pariyetal hücreye karşı otoantikor → IF yok → B12 eksikliği.",   // isteğe bağlı, varsa yaz
 "p": 16,                            // ifadenin bulunduğu slayt (PDF sayfa) numarası
 "hl": "Hidroklorik asit ve intrensek faktör salgılar",   // o slayttan BİREBİR kopyalanmış 3-10 kelimelik ifade (SS'te sarı fosfor+okla işaretlenecek)
 "akilda": "Pariyetal (oksintik) hücreler: hidroklorik asit ve intrensek faktör salgılar."  // slayttan kısa alıntı, 'Akılda kalsın' kutusu
}
```
Kurallar:
- `why`: 1-3 cümle, doğru şıkkın NEDENİ; önemli terimleri `**kalın**` yap. `x`: doğru olmayan 4 şıkkın her biri için 1 kısa cümle.
- `practice` sorularında `x`, `trap`, `akilda` isteğe bağlı ama `why`, `p`, `hl` ZORUNLU (cevap anahtarında kullanılır).
- `hl` mutlaka `slides/txt/<deste>.txt` içindeki ilgili SLAYT bloğundan birebir alınmalı (OCR bozukluğu varsa aynen bozuk hâliyle kopyala).
- Doğru cevap harflerini A-E arasında dengeli dağıt (her harf ~%20). Şıklar homojen, makul çeldirici olsun.
- Soru tipleri karışık: "hangisidir", "hangisi YANLIŞTIR/değildir", eşleştirme, kısa vaka (klinik senaryo), sayısal değer, mekanizma.
  Olumsuz köklerde olumsuz kelimeyi BÜYÜK HARFLE yaz (YANLIŞTIR, DEĞİLDİR).
- Tekrar eden soru yazma; aynı bilgi en fazla 2 farklı açıdan sorulabilir. Slaytın TÜM sayfalarını kapsa (sırayla ilerle).
- Sıralama: full soruları slayt sırasına göre (p artan), practice soruları da slayt sırasına göre.
- Türkçe karakterleri doğru kullan.
