# GİS soru kitabı
Devir notu: `DEVAM.md` (sadece gerekirse oku). Türkçe, izin isteme, they/them, her deste ayrı PDF ≤60 MB, sahte soru yok, tek ajan.
**Birinci amaç: minimum token, sıfır hata.** Kullanıcı prompt yazmaktan yoruldu: "devam et" beklemeden kaldığın yerden sürdür, soru sorma, hata defterini uygula; ajan açma, repo araştırmasını tekrarlama (`export/REPO_TARAMA.md`).

## Slayt gelince (sormadan uygula)
Kullanıcı slayt PDF'i yüklediğinde hiçbir şey sormadan tüm akışı çalıştır:
1. `cp` → `slides/<deste>.pdf`, deste adını DECKS'e ekle (bin/proto.py).
2. `python3 -I bin/metin.py slides/<deste>.pdf <deste>` → `slides/txt/<deste>.txt` (taranmış sayfalar OCR'lı; .pptx/.docx de olur).
3. Bankada o konunun bölümü varsa: `python3 -I bin/bank2proto.py src/bank_meditus.md <deste> "<Bölüm>"`.
4. Eksik kalanı yaz (`bin/gensoru.py` Gemini yazar, ya da tek ajan); HER soru `bin/dogrula.py <deste> --red` kapısından geçmeli (iki kör hakem + kanıt alıntısı; şüpheli = elenir), sonra `chk_proto` sorunlu 0.
5. `python3 -I bin/proto.py <deste>` → PDF ≤60 MB → SendUserFile ile gönder.
6. DEVAM.md güncelle, commit + push.

## Token minimum
- Çıktıyı daima kırp (`| tail -20`), büyük dosyayı Read ile açma, `grep`/`python3 -I` kullan.
- Bağımsız komutları TEK çağrıda birleştir; iş + commit + push aynı çağrıda.
- Arka plan işini yoklama; bildirim gelince bak. Ajan raporu en fazla 3 satır.
- Cevaplar kısa; tablo/özet sadece istenirse.

## Hata defteri (bunları tekrarlama)
- Soru PDF'e girmeden `dogrula.py`'den geçer; geçmeyen `qb/_red/` (neden yazılı). Banka/çıkmış/fakülte soruları da slaytta doğrulanmazsa çıkar (kullanıcı: "slaytta olmayan yerlerin sorusunu toplama").
- `pdftotext` resim sayfalarını boş verir → slayt metni daima `slides/txt` (metin.py, OCR'lı); 14 deste karışık.
- `python3 -I` bin/ klasörünü sys.path'e koymaz → bin içi import'tan önce `sys.path.insert`.
- Gemini: 429'da bekle, günlük kota bitince dur; timeout 300 s; büyük destede sayfa grubunu döndür.
- Klon/indirme öncesi `df`; 2 GB altına inme (426 repo klonu diski 723 MB'a düşürmüştü).
- PDF > 60 MB → gs sıkıştır. Soru sayımı `_part*` + `_bank*` ikisini de kapsar.
- "Bitti" demeden doğrulama komutunu çalıştır, çıktıyı oku; ajan raporunu dosya/diff ile kontrol et.
- Doğru şık en uzun olmasın (ipucu); çeldiriciler aynı türden ve benzer uzunlukta. Uzun kalanları `onar.py` düzeltir; yeni çeldiricinin kelimelerinin yarısı destede geçmeli (uydurma terim/renk reddedilir).
- Kota hatasında (429/503) soruyu "denendi/olmadı" diye işaretleme; yalnız gerçek hakem kararı kalıcıdır.
- Kural değişince haksız elenenleri `geri_al.py` ile geri koy; asla elle silme.
- Zamanlanmış görev BU oturuma bağlı olmalı: taze oturumda `.env` (Gemini anahtarı) ve slayt PDF'leri yok (repo herkese açık, slaytlar repoda değil) → iş çalışmaz.
- Mikrobiyolojide (mb_) antibiyotik/tedavi/profilaksi sorusu YOK (hoca sormuyor, farmakoloji bu kurulda yok): `dogrula.KONU_DISI` kökte/doğru şıkta yakalar, banka dahil `_red`'e taşır; gensoru kural 14.
- Gemini günlük kotası 11:00'de (TR) sıfırlanır; ağır işi o saatten sonra başlat. PDF sınırı 60.000.000 bayt.
- Kotası biten model `qb/_kota.json`'a yazılır, 08:00 UTC'ye kadar denenmez (her destede 429 beklemesi saatler yiyordu).
- Uzun işi ön planda çalıştırma (araç en çok 10 dk bekler): arka plan (≤2 sa) + betik içi süre bütçesi (gen_eksik: Gemini adımları 85 dk, sonra PDF).
- PDF kurulumu başarısızsa eski dosya "güncel" sayılmaz (kur.sh mtime kontrolü). SendUserFile'a MUTLAK yol ver.
- Kullanıcıya teknik değer söylemeden önce kodda doğrula (slayt DPI: ≤60 sayfa 220, ≤85 sayfa 180, üstü 150; SS 300).
- Aynı dosyaya iki süreç yazmasın: denetim kilidi deste deste alır; hakem kaydı birleştirerek yazılır.
- Kullanıcı "hepsini tara" derse anahtar kelimeyle süzme; her öğeyi tek tek değerlendir, README'ye bak.

- Gemini ücretsiz kota MODEL BAŞINA günlük (3-flash-preview yalnız 20 istek); düşünme token'ı çıktıyı keser → maxOutputTokens 32768 + thinkingLevel. Yazar biterse lite modeller (3.5-flash-lite, 3.1-flash-lite-preview).
- Soru seçimi dosya adına göre değil `deck` alanına göre (mb_ozet/enterik/salmonella/neisseria/sporlu → mbA/B/C/N/S dosyaları).
- Kısa yazmalar `.kilit_json` altında (yeniden oku + birleştir + os.replace); gen_eksik çocuğunda `.kilit` alma (kilitlenir).
- Fakülte sorusu tekrar kontrolü: sınav no (yıl+S) ve kök+DOĞRU ŞIK birlikte; aynı kök farklı cevap = ayrı soru. Docx/fotoğraf işaretli cevabı tek tek doğrula (22-23 S9 yanlış işaretliydi).
- Fakülte SS eşleşmesi çoğu zaman alakasız çıkar → elle bak, uymayanı `fakulte_ekle.SS_YOK`'a yaz (SS'siz girer).
- Yalnız lite modellerle ağır iş verimsiz (15.12: banka 55 dk'da 263 adaydan 9 soru, gensoru 8 dk'da 0; hakem-2 zinciri yavaş): flash kotası (08:00 UTC) yenilenince çalıştır. Kitap globları desteye ait TÜM dosyaları kapsamalı (mb_sporlu_part 156 soru dışarıda kalmıştı).

- 15.12: Gemini açıklamaları yetersiz bulundu; kullanıcı "repoları durdur, sen kendin hazırla" dedi → soru/açıklama yazımı Claude'da (`calisma.py`). SS yeri kökteki kelimeye göre değil, doğru şıktaki bilginin geçtiği cümleye göre TÜM destede aranır (Rickettsia aktin örneği: 7. değil 13. slayt). Tam devir: `export/DEVIR.md`.

### Beyaz tahta (Kurul 1, 22-23.12)
- Kullanıcı yalnız BEYAZ TAHTA istiyor (`.goodnotes` + `.pdf`, sorular içinde). Kitap/checklist/spot PDF'i gönderme.
- Kullanıcının kendi fosforları ve altçizgileri silinir (`fosforsil.py`); el yazısı not, yıldız, ok, tik, çerçeve kalır ve onlara sarı/altçizgi YAPILMAZ.
- Karışım modu (multiply) kullanma: GoodNotes'ta yazı sarının altında kayboluyor. Sarı bant yazının ALTINA pişirilir, denetim teslim edilen dosyanın kendisinde yapılır (`okunur.py --urun`, `--kayip`); "okunmayan", "slayttan farklı", "kaybolan" sayılarını mutlaka oku.
- Beyaz tahtadaki gri alan GoodNotes'un kendi yapışkan notudur (tür 20, `#E4E2DC`), slaytlar ve sorular o notun üyesidir. Gri zemini PDF parçası yapma: GoodNotes onu slaytların ve kalem yazısının üstüne çiziyor. Gri tahtada slaytlar FOSFORLU durur, soldaki ızgarayla aynı eki paylaşır; slayt tahtada gerçek boyunda (yatay slayt 841,5 pt yüksek) ve resimler özgün çözünürlüktedir. Her üretimden sonra `bin/arac/gnciz.py` ile dosyanın kendi kayıtlarından çizilmiş tahtaya bak.
- Kesit cevabı göstermeli: çerçeve metni `=` cümlesiyle ölçülür (`kanit.py`); tablo/sütun/şekilde `-@x0,y0,x1,y1` bölgesi kullan. Kapağı/başlığı gösteren kesit hatadır.
- Şekil etiketleri ya hepsi sarı ya hiçbiri; okunaksız resim yazısı `idx/kapali` ile sarısız; "Yükleniyor…" yer tutucusu fosforlanmaz; iki renkli zemine düşen madde işareti boyanmaz.
- Boş çizgili/kareli sayfa tahtaya girmez; aynı slaydın kopyası bir kez girer (`kopya.py`, elle: `AYNI`).
- Taranmış sınavın OCR'ı şık kaçırır ve işareti yanlış okur → sayfayı gözle oku, işaretli cevabı slaytla doğrula. Çelişen çıkmış soru alınmaz.
- TUS sorusu: yıl kökteki parantezden, "Orijinal" = o yıl, "BENZERİ" alınmaz; cevap slaytla doğrulanır.
- Açık renkli kalem notu sarı bandın üstüne düşerse koyu tonla çizilir (`vektor._kalem_koyu`); ölçütün kaçırdığı kalem altçizgisi `fosforsil.ELLE`'ye, gölgeli koyu yazı `GOLGE`'ye, köşede minik kalan not sayfası `BUYUT`'a yazılır.
- Büyük başlık yanındaki küçük metinle aynı satır sayılmaz (`slss._parcalar`); fotoğraf üstündeki beyaz yazı `vektor.FOTO`.
- Şekil etiketleri: çizimi yazı sanan OCR → `yanlisetiket.py`; sarısız kalan etiket → `eksiketiket.py` (TUR=2 ikinci tur, TUR=3 kısa etiket) → `genislet.py` → `ekyaz.py` → `etiketbak.py`; kalanı `izgara.py` ile elle. Çizimin üstüne geniş sarı blok düşmüşse OCR çöpüdür, `sil`.
- Kesit çerçevesi: `cerceve.py` cevabı eksik ya da fazla gösteren kesitleri listeler; `yuzde.py` satır koordinatını verir, `hldeg.py` ile `-@x0,y0,x1,y1` yazılır.
- Sınavların "FİZYOLOJİ PRATİK" bölümü de taranır; iltihap/bağışıklık çıkmışları için TTS mikrobiyoloji immünoloji (s424-469) ve kurul 2 sınavları da taranır.
- Teslimden önce iki ek tarama şart (`okunur.py` ikisini de yakalamıyor): `solukbul.py <deste>` sarının üstünde soluk kalan kelimeler, `leke.py <deste>` yutulan işaretler ("(+)", madde işareti, ":") ve siyah lekeler; ikisi de 0 olmalı. Düzeltince `sayfasil.py <deste>:<sayfa>` + `!deste`.
- `vektor.py` değişince `farkbul.py <eski.py> <deste>...` hangi sayfaların değiştiğini söyler: yalnız onlar yeniden üretilir, dosyanın zaman damgası korunur (yoksa bütün önbellek düşer).
- `pgrep -f` ile bekleyen döngü kendi komut satırını eşler ve hiç bitmez: bekleme yerine komutları `;` ile sırala.
- Şekil etiketinde sarı kutu yazıya tam oturmalı, tablodaki sayılar da sarı olmalı: her destede `kesik.py` + `kars2.py` ile özgünle yan yana bak. Zemini parlayan tüp/oval üstündeki yazı 2.6 (koyu) / 3.6 (beyaz) bayrağı ister, yoksa harfler kaybolur; kesirli formüle sarı koyma (`NOT_KUTU`).
- Uzun süren üretimi kuyrukla (`isci.sh`) koş; bir desteyi elle üretirken aynı desteye ikinci süreç açma. Durdururken `okunur.py` ve `pdftoppm` süreçlerini de kapat.

## Komutlar
`python3 -I bin/bank2proto.py src/bank_meditus.md <deste> "<Bölüm>"` · `bin/chk_proto.py qb/proto/X.json` (sorunlu 0) · `bin/proto.py <deste>` · `bin/durum.py` · `bin/dogrula.py <deste> [--limit N] [--red]` · `bin/metin.py <dosya> <deste>` / `--sinifla <klasör>` · `bin/onar.py <deste>... [--limit N] [--kuru]` · `bin/geri_al.py <deste> --neden "<regex>" [--ref <commit>]` · `bin/degisen.py <deste>...` · `bin/banka_deste.py [deste...] [--say] [--limit N]` (çıkmış TUS + banka → slaytta karşılığı olan, kapıdan geçen) · `bin/kur.sh <deste>...` (PDF) · zamanlanmış: `bin/gen_eksik.sh` (03:04 + 12:04)

## Şema
`deck, sec(full|practice), stem, o[5], a, src, tag, why, x{yanlış}, trap?, p, hl(birebir), akilda`
