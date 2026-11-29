# TUS 2026 Temel — GİS ve Metabolizma kurulu çözüm paketi (devam notu)

Kullanıcı isteği: TUS 2026 Temel Bilimler (TUSDATA > TEMEL KLİNİK ÇIKMIŞ SORULAR SEBİL > Temel_Bilimler_Sinav_1-100.pdf)
sorularından **yalnız "Gastrointestinal Sistem ve Metabolizma Ders Kurulu" (Arel Dönem II, Kurul 3)** ile ilgili olanlar;
**Meditus 2 sütun** (468×667, kullanıcının build3 düzeni), **şık şık çözüm**, **SS** (önce komite slaytı, sonra TUS kitabı;
ikisi de yoksa özet şema), sonda cevap anahtarı. "Etinden sütünden faydalan, eksik kalmasın" — komite çıkmışlarıyla
bağlantı ("◆ KOMİTEDE") da eklenecek.

## Seçilen 38 soru (sol/gis.py → SECTIONS)
- Anatomi: 3, 8, 9, 10, 11, 12 (çözümler sol/anatomi.py, SS'ler hazır ve kontrol edildi)
- Histoloji: 19 · Fizyoloji: 22, 28
- Biyokimya: 29, 30, 32, 33, 35, 36, 37, 38, 42, 44, 46
- Mikrobiyoloji-İmmünoloji: 48, 50, 51, 53, 55, 56, 61, 62, 68
- Patoloji: 65, 69, 78, 81, 82 · Farmakoloji: 84, 87, 96, 99
Çözüm metinleri (exp, oe[5], kod) sol/gis.py'de YAZILDI. Eksik olan: her sorunun `ss` (sayfa + bulunacak satır) alanı.

## Araçlar
- bin/dl.sh <drive_id> <out.pdf> — doğrudan indirme (Default ortamında drive.usercontent.google.com izinli).
  Bağlantıyla paylaşılmamış dosyalar HTML döner → ≤10 MB ise Drive bağlayıcısı download_file_content ile al.
- books_list.txt — kod → Drive id (TUS kitapları + k_* komite desteleri). Hepsi scratchpad/tus/books/ altına iner.
- bin/tus.py — index_book / search(terms, books) / ss(book, p, "ifade || ifade2") / schema() / build().
  _match: ≥6 harfli kelimede 5 harf önek, kısa kelimede birebir eşleşme.
- bin/mk.py — tek ders JSON'u (anatomi için kullanıldı). GİS için tek PDF bölümlü olacak (build'e sections eklenecek).

## Sıradaki adımlar
1. scratchpad/tus yoksa: bu klasörü kopyala, `while read k id; do bin/dl.sh $id books/$k.pdf; done < books_list.txt`.
2. Her soru için `tus.search(kw, komite_desteleri)` → önce komite (k_*), sonra kitap; satırı gözle seç, ss=S(...) yaz.
3. Komite çıkmışı bağlantısı: arac.zip txt_keep/C_*GIS*.txt + C_*Kurul3*.txt içinde anahtar kelime ara → "◆ KOMİTEDE" notu.
4. build: bölüm başlıklarıyla tek PDF "TUS 2026 Temel - GIS ve Metabolizma kurulu - 38 soru (Meditus tarzi, ss li, sik sik cozum).pdf"
5. Kontrol: SS sayfalarını sheet olarak render edip gözle bak; birkaç sayfa render.
6. SendUserFile + Drive "Sorular Ve Çıkmış Sorular" (1RzWArgBgXfGJ8fQqFmbaPj3sA50SCRkI) — bağlayıcı yüklemede ~3 MB sınırı:
   arac.zip work/tools/split3.py ile ≤2,85 MB parçalar.
