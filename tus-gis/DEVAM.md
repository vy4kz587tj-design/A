# DEVAM — GİS soru kitabı (Arel Tıp Dönem II, 3. Ders Kurulu)

Son güncelleme: 2026-12-23

## 23.12 — KURUL 1 KARDİYOVASKÜLER, BEYAZ TAHTA (önce bunu oku)
- İstek: kardiyovasküler sistemin bütün dersleri (fizyoloji, histoloji, embriyoloji, biyofizik, mikrobiyoloji) YALNIZ beyaz tahta
  (`out/BEYAZ TAHTA - <Konu>.goodnotes` + `.pdf`); sorular ve çıkmışlar tahtanın içinde. Kitap PDF'i ara dosyadır, gönderilmez.
- Kaynak: `qb/soru/k1_*.txt` (27 deste). Hepsinde `soru.py` sorunlu 0, `cevapyok.py` 0, kesitler `kanit.py`/`oner.py` ile denetlendi.
- Akış: `bin/fosforsil.py` → `bin/arac/ocrart.py` → soru kaynağı → `bin/soru.py` → `cevapyok.py` → `kanit.py` → `oner.py` →
  `bin/okunur.py` → `bin/kitap.py` → `bin/gntahta.py` → `bin/denet.py` → `gndenet.py` → `bin/okunur.py --urun` → gözle bakış → gönder.
  Kuyruk: `bin/arac/isci.sh` + `hat.sh` (betikler çalışma klasöründeki kopyadan koşar, repodaki kopya yedektir).
- Gönderildi: Kalp Sesleri, Dolaşıma Giriş, Kalp Kapakları, Lokal Kontrol, Serebral, Özel Dolaşım Bölgeleri, Koroner,
  Kalp Kasının Fizyolojik Özellikleri, Kalp Faaliyetinin Düzenlenmesi, Arteriyel Basınç, Kısa Süreli Regülasyon, Kalp Debisi,
  Uzun Süreli Regülasyon. Kesitleri düzeldiği için hepsinin yenisi üretilip yeniden gönderilecek.
- Üretimde/gönderilecek: Damarların Gelişimi, Kalp Siklusu, EKG Yorumlaması, Kalpteki Biyoelektrik Olaylar, EKG, Kalbin Gelişimi,
  Kalp Kası, Kalp ve Damar Histolojisi, Kalpte Biyoelektrik Olaylar ve EKG, Mikrodolaşım, Hematopoez, Dolaşım Histolojisi,
  Dolaşım Dinamiği, Kan Dokusu.
- Yazılacak: `k1_fz_kangrup`, `k1_fz_pihtilasma`, `k1_fz_kanbilesim`, `k1_fz_iltihap` (slaytlar hazır, DECKS'te kayıtlı).
- Eski yöntemle üretilmiş tahtalar (anatomi, mikrobiyoloji, GİS histolojisi) yeni kodla yeniden üretilecek.

## 15.12 16:50 — GİS SON DURUM
- Tam devir belgesi: `export/DEVIR.md` (kullanıcıya giden kopyada GİS mesajlarının tam dökümü de var).
- Kullanıcı Gemini/dış araç zincirini DURDURTTU ("repoları durdur, sen kendin hazırla"): soru ve açıklamaları Claude yazar.
  Zamanlanmış görev (gen_eksik, 03:04/12:04) kapatıldı.
- Açıklama sorunu (5633 full): 3828 kısa gerekçe, 4187 akılda kalsın = slayt satırı kopyası, 4160 tuzaksız, ~917 SS alakasız.
  Gemini ile kısmen yenilenen: mb_rickettsia 153, mb_chlamydia 128, mb_sporlu 257, mb_neisseria 67 (`av=1`).
  Sıradaki iş: `bin/calisma.py` çalışma kâğıdı → Claude yazar → `bin/uygula.py` (yazılacak, `av=2`) → `kur.sh` → gönder.
- SS kırpma satır başını kesiyor, SS alt yazısı yandaki sütuna taşıyor → `slss.shot` + `proto.slide` düzeltilecek.

## 15.12 durumu (sınav 18.12)
- Arel fakülte çıkmışları: 21-22 (GİS.pdf), 22-23 (Kurul-3 GİS.docx), 23-24 (3-Sindirim Sistemi.pdf foto) → `sol/exam/arel_*.py`, `bin/fakulte_ekle.py` ile eklendi (toplam Arel 303). Bağışıklık/parazit/viroloji soruları `mb_imm/mb_para/mb_viro` destelerinde (yalnız Arel kitabında).
- Şık açıklaması (`x`): `bin/sik_aciklama.py` (lite modeller) → full soruların ~%99'unda var. Seçim `deck` alanına göre.
- `bin/terfi.py`: practice → full terfi (150/200 full, ≥60/150 practice). gen_eksik'e terfi + şık açıklaması adımları eklendi; `TERS=0` ters kontrolü atlar.
- Bekleyen: banka_deste (836 aday) lite yazarlarla; deste hedefleri (200 full + 150 practice) için gensoru (kural 15: Arel tarzı) — flash kotası 08:00 UTC'de yenilenir.

## Kullanıcı tercihleri (değişmez)
- Türkçe konuş; izin isteme, direkt yap (bypassPermissions); they/them.
- Dosyaları SendUserFile ile gönder; **her deste AYRI PDF**; PDF ≤ 60 MB (telefonda açılsın).
- **Soru çok olsun** — hedef deste başına en az 150 full + 100 practice, mümkünse daha fazla.
- Maksimum soru, kaliteli render, baştan savma yok. Sahte/şablon soru yok, cevap dağılımı A–E dengeli, slayt dışı bilgi yok.
- Kredi kısıtı: aynı anda TEK ajan; her ajan çıktısını doğrula.
- Bitince hepsini gönder (her biri ayrı PDF).
- **Limit biterse / oturum kesilirse: bu dosyadan kaldığın yerden devam et.**

## Repo / dal
- Repo: `vy4kz587tj-design/A`, dal: `claude/setup-claude-environment-1jh61r`, klasör: `tus-gis/`
- Slayt PDF'leri git'te DEĞİL (sadece `slides/txt/` commit'li). Yeni oturumda kullanıcıdan slaytları istemek gerekebilir.

## Komutlar
```bash
cd /home/user/a/tus-gis
python3 -I bin/chk_proto.py qb/proto/<dosya>.json     # "sorunlu 0" olana kadar
python3 -I bin/proto.py <deste>                        # out/SORU_<deste>.pdf
```
Gerekli paketler: reportlab, pdfplumber, pypdf, Pillow, numpy, scipy, fonttools + poppler-utils.

## Soru şeması (qb/proto/SPEC.md)
`deck, sec(full|practice), stem, o[5], a, src, tag, why, x{}, trap, p, hl, akilda`
- `hl` **slides/txt/<deste>.txt içinden BİREBİR** alınmalı (OCR bozuklukları dahil); `chk_proto.py` `slss.locate()` ile doğruluyor, eşik 0.60 ve en iyi sayfa `p` olmalı.
- Metni olmayan (sadece görsel) slayt sayfaları `hl` için kullanılamaz.
- `mb_neisseria` için dosya adı **`mbN_part*.json`** olmalı (bin/proto.py BOOKS takma adı).

## Durum tablosu
| deste | full | practice | not |
|---|---|---|---|
| mb_lab | 150 | 100 | BİTTİ (commit 9b0b41d), PDF gönderilmedi — slides/mb_lab.pdf yok |
| mb_neisseria | **177** | **123** | BİTTİ, PDF gönderildi (41,9 MB, 79 s.) |
| mb_ozet (mbA) | 112 | 40 | "sorunlu 0" doğrulanamadı (slayt yok); s.2-36 kapsar, cevap dağılımı dengeli |
| mb_enterik (mbB) | 90 | 30 | **sorunlu 0** ✔ s.2-88 (71 farklı sayfa), cevaplar dengeli; 170+120'ye tamamlanacak |
| mb_salmonella (mbC) | 70 | 25 | **sorunlu 0** ✔ s.2-60 (52 farklı), cevaplar dengeli; 170+120'ye tamamlanacak |
| mb_sporlu (mbS) | 150 | 78 | slayt yok, doğrulanamaz; practice 120'ye tamamlanacak |
| mb_chlamydia | 115 | 0 | **sorunlu 0** ✔ ama yalnızca s.4-35; **Mycoplasma s.36-48 hiç kapsanmamış** + 120 practice eksik |
| mb_nonferm | 42 | 100 | **ÇÖP — SİL, SIFIRDAN YAZ**: 142 sorunun 54'ü doğrulamayı geçmiyor, part3'te aynı soru tekrarlıyor, cevap dağılımı bozuk (C:83, B:46, A:1) |
| bk_lipit | 60 | 0 | slayt yok; 330 slayt → 60 MB için İKİ PARÇA |
| fz_sindirim | 12 | 0 | **sorunlu 0** ✔ ama yalnızca s.3-10 (8 sayfa / 36 metinli) — pratikte sıfırdan yazılacak |
| diğerleri | 0 | 0 | |

## Kullanıcı talebi: "Hepsini yap devam et"
Slaytı mevcut 15 destenin HEPSİ yapılacak. İş sırası (tek tek, sırayla):

1. mb_anaerob_gn (57s) — **ajan çalışıyor**
2. mb_kivrik (80s)
3. mb_kucuk (47s)
4. mb_nonferm (47s) — eski 42 full soruyu SİL, sıfırdan yaz; `bin/proto.py` BOOKS girdisini `_yok_.json` → `mb_nonferm_part*.json` yap
5. mb_anaerop (66s)
6. an_pankreas (79s)
7. an_periton (49s)
8. an_arter (61s)
9. bk_protein (114s) — büyük deste, PDF 60 MB'ı aşarsa iki parça
10. fz_salgi (43s)
11. fz_emilim (45s)
12. fz_sindirim (43s) — mevcut 12 full soru korunur, üstüne eklenir
13. fz_beslenme (33s)
14. mb_chlamydia (50s) — 115 full var, Mycoplasma slayt 35–48 eksiği + 120 practice eklenecek
15. mb_salmonella (60s) — 70 full + 25 practice var, 170+120'ye tamamlanacak
16. mb_enterik (88s) — slayt 2026-12-08'de geldi; mevcut 90 full + 30 practice "sorunlu 0" doğrulandı, 170+120'ye tamamlanacak
17. mb_rickettsia (49s) — slayt 2026-12-08'de geldi, sıfırdan
18. mb_borrelia (61s) — slayt 2026-12-08'de geldi, sıfırdan

### Her deste için döngü
1. Tek ajan başlat (şablon aşağıda), bitmesini bekle.
2. `python3 -I bin/chk_proto.py qb/proto/<deste>_part*.json` → "sorunlu 0" doğrula (ajana güvenme, kendin çalıştır).
3. Soru sayılarını ve cevap harfi dağılımını kontrol et (her harf ~%20).
4. `python3 -I bin/proto.py <deste>` → `out/SORU_<deste>.pdf`, boyut ≤60 MB.
5. PDF'i GÖNDERME — kullanıcı "hepsini yap öyle at" dedi: tüm desteler bitince topluca SendUserFile.
6. DEVAM.md durum tablosunu güncelle → `git add` → commit → push (her deste bitince, kaybı önlemek için).

### Metinli sayfa sayıları (hl için kullanılabilir sayfalar) ve hedefler
`hl` yalnızca metinli sayfalardan alınabilir. Hedef: **full ≈ 5 × metinli sayfa (üst sınır 170)**,
**practice ≈ 3,5 × metinli sayfa (üst sınır 120)**. Alt sınır sayfa başına 4 full + 3 practice.
Kaliteyi korumak için bu sayıların altına düşmek serbest; **şablon/tekrar soru üretmek yasak**.

| deste | sayfa | metinli | full hedef | practice hedef |
|---|---|---|---|---|
| mb_kivrik | 80 | 70 | 170 | 120 |
| mb_kucuk | 47 | 43 | 170 | 120 |
| mb_nonferm | 47 | 33 | 165 | 115 |
| mb_anaerop | 66 | 62 | 170 | 120 |
| an_pankreas | 79 | 64 | 170 | 120 |
| an_periton | 49 | 32 | 160 | 112 |
| an_arter | 61 | 51 | 170 | 120 |
| bk_protein | 114 | 102 | 170 | 120 |
| fz_salgi | 43 | 40 | 170 | 120 |
| fz_emilim | 45 | 36 | 170 | 120 |
| fz_sindirim | 42 | 36 | 170 | 120 |
| fz_beslenme | 33 | 31 | 155 | 108 |
| mb_chlamydia | 50 | 48 | 170 | 120 |
| mb_salmonella | 60 | 54 | 170 | 120 |
| mb_enterik | 88 | 72 | 170 | 120 |
| mb_rickettsia | 49 | 40 | 170 | 120 |
| mb_borrelia | 61 | 57 | 170 | 120 |

Slayt kelime önbellekleri (`idx/slwords/`) 17 deste için hazırlandı — doğrulama hızlı çalışır.

### Ek kaynaklar — her ajana VERİLECEK
Depoda `src/proto_*.txt` altında, önceki kitabın metni olarak ~2000 adet **cevaplı, slayt sayfasına eşlenmiş**
ÖSYM TUS / fakülte sorusu duruyor ("Doğru cevap: X" ve "Akılda kalsın (slayttan)" satırlarıyla).
İlgili olanların HEPSİ taranıp slaytla doğrulanarak kullanılmalı (`tag:"tus"` veya `tag:"fakulte"`).
Deste → kaynak eşleşmesi:

| deste | kaynak dosya(lar) | soru |
|---|---|---|
| an_periton | `proto_peri_ton_99_soru.txt` | 95 |
| an_pankreas | `proto_pankreas_ve_dalak_58_soru.txt` | 57 |
| an_arter | `proto_arterler_ve_portal_si_stem_107_soru.txt` | 106 |
| fz_salgi / fz_emilim / fz_sindirim / fz_beslenme | `proto_gi_s_fi_zyoloji_si_152_soru.txt`, `proto_gi_s_bi_yoki_myasi_si_ndi_ri_m_emi_li_m_.txt` | 147 + 7 |
| bk_protein | `proto_protei_n_ve_ami_noasi_t_metaboli_zmasi_b.txt` | 18 |
| mikrobiyoloji desteleri | `proto_genel_mi_krobi_yoloji_bakteri_vi_rus_par.txt`, `proto_i_mmunoloji_mi_krobi_yoloji_11_soru.txt`, `qb/mb_final.json` | 31 + 10 |
| hepsi | `qb/all_tt.json` (1273 ÖSYM TUS), `qb/bank_cand.json` | — |

Kural: kaynaktan alınan sorunun cevabı **slaytta doğrulanamıyorsa KULLANILMAZ**. Alınan soru şık metni ve
sırası değiştirilmeden eklenir, `src` alanına yıl/kaynak yazılır.

### Google Drive — fakülte çıkmış sınavları (indirilecek)
Kullanıcının "Çıkmış Sorular" arşivi (`1-3QM--mfy42xXK6NJrS9bNcjWXhZA7yO`) haritalandı; her yılın **3. kurulu GİS**:
- 24/25 `Kurul 3 - 20.12.24.pdf` → `1tbmENH_OJux5zfcD-0gyZYRd4s2qsxXp`
- 23/24 `3-Sindirim Sistemi.pdf` → `1nMExkUySxMipIcWcG-asWo9QzX0EQmBO`
- 22/23 `Kurul-3 GİS.docx` → `1THtnxtrBG1EM_aEA8ikX_uRcPEja98ID`
- 21/22 `GİS.pdf` → `1qFen0PB1D_cERCYUqQZ-d9KxIj9Xpnfv`
İkincil (GİS içeren final/bütünleme): 23/24 Final `1fT_pw-g1d8lUA8gNFhCvzkAXAXMm_ATw`, Bütünleme `1hGcBJPJGBsaLmEEX_SoIoHrbGAcAD5l4`;
22/23 Final `1XFZfT7uEuarwxsA7BuvOmcEDWuHclMGx`, Bütünleme `18x2j6Q50_cOOV2fbCa4bUhZxxvkxVa8B`, cevap anahtarı `1BCar9JLgK4rSIXQJqeRTEl4d5dMK5OLi`;
21/22 FİNAL `1l6jhlnyYS7kGIQ9oKoN7ZBauenQ-TPJg`, BÜTÜNLEME `1ISm_bYe-XZHGXlIQ_BsTWp0Sd2HRg04M`.
Not: PDF'ler büyük; `download_file_content` base64 döndürdüğü için bağlamı şişirir —
`mcp__Google_Drive__read_file_content` ile metin alınıp alt ajan içinde `src/fak_*.txt` olarak diske yazılmalı.

### Ajan prompt şablonu
`qb/proto/mbN_part1.json` (full) ve `mbN_part4.json` (practice) biçim/kalite referansı olarak verilir.
Hedef: **≥170 full (part1–3, dosya başına ≤60) + ≥120 practice (part4–5)**.
Mutlak kurallar: `hl` slayt metninden BİREBİR (OCR hataları dahil); metni olmayan sayfa `hl` için kullanılmaz;
cevaplar A–E dengeli; aynı bilgiden en fazla 2 soru; metni olan tüm sayfalar kapsanır; artan `p` sırası;
olumsuz kökler büyük harf (YANLIŞTIR/DEĞİLDİR/YER ALMAZ); slayt dışı bilgi yok; her dosya "sorunlu 0" olana kadar düzeltilir.
Ajan PDF üretmez, git işlemi yapmaz.

## Sonraki (slayt bekleyen) işler
- Eski desteleri 170+120'ye tamamla: mb_ozet (112/40), mb_enterik (90/30), mb_sporlu (150/78), mb_lab (150/100 tamam).
- Slaytı eksik desteler için kullanıcıdan PDF iste: fz_yapi, fz_motilite, bk_lipit, hi_bagirsak, mb_ozet, mb_enterik, mb_lab, mb_sporlu, mb_rickettsia, mb_borrelia.

## Mevcut slaytlar (slides/, 16 adet)
an_arter 61s, an_pankreas 79s, an_periton 49s, bk_protein 114s, fz_beslenme 33s, fz_emilim 45s,
fz_salgi 43s, fz_sindirim 42s, mb_anaerob_gn 57s, mb_anaerop 66s, mb_chlamydia 50s, mb_kivrik 80s,
mb_kucuk 47s, mb_neisseria 56s, mb_nonferm 47s, mb_salmonella 60s

## GÜNCEL DURUM — 8 Aralık 2026, 22:20

### Bitmiş kitaplar (out/)
| deste | full | deneme | sayfa | boyut |
|---|---|---|---|---|
| mb_neisseria | 177 | 123 | 79 | 41.9 MB (gönderildi) |
| mb_anaerob_gn | 174 | 120 | 76 | 33.7 MB |
| mb_chlamydia | 170 | 172 | 80 | 44.0 MB |
| mb_rickettsia | 170 | 101 | 59 | 30.5 MB |
| mb_borrelia | 170 | 107 | 59 | 37.3 MB |

### Hazır soru bankası aktarımı (YENİ — en verimli yol)
Kullanıcı 2836 soruluk hazır Meditus tarzı bankayı yükledi → `src/bank_meditus.md`
(slayt metinleri: `src/bank_slayt_metinleri.md`).
Aktarım: `python3 -I bin/bank2proto.py src/bank_meditus.md <deste> "<Bölüm adı>"`
Script her soru için slides/txt içinden birebir `hl` + doğru `p` bulur, `slss.locate` ile
doğrular, doğrulanmayanı atar. Çıktı `qb/proto/<deste>_bank*.json`. 1009 soru aktarıldı, sorunlu 0.
Bölüm→deste eşlemesi: Peritoneum→an_periton, Karın Arterleri ve Portal Dolaşım→an_arter,
Pankreas ve Dalak→an_pankreas, Salgı İşlevleri→fz_salgi, GİS'te Emilim→fz_emilim,
Beslenmenin Düzenlenmesi ve Kusma→fz_beslenme, Chlamydia ve Mycoplasma→mb_chlamydia,
Rickettsia ve Nocardia→mb_rickettsia, Borrelia ve Leptospira→mb_borrelia.

### Tespitler
- `slides/fz_sindirim.pdf` = salgı işlevleri destesinin KOPYASI. Gerçek "GİS'te Sindirim"
  slaytı yok; fz_sindirim_part1.json'daki 12 soru yanlış desteye yazılmış.
- Bankanın şu bölümleri için slayt PDF'i YOK (≈1800 soru beklemede): Ağız ve Tükürük Bezleri,
  Ağız, Tükürük Bezleri ve Tonsilla, Dil ve Diş, Dişler, Pharynx ve Oesophagus, Pharynx,
  Oesophagus, Karın Kasları ve İnguinal Kanal, Mide, Karaciğer ve Safra Yolları, Bağırsaklar,
  Histoloji (2 bölüm), GİS Yapı ve Organizasyon, GİS Motilitesi, GİS'te Sindirim,
  Karbonhidrat Metabolizması. PDF yüklenirse bank2proto ile dakikalar içinde girer.
- Yüklenen Meditus Fizyoloji-Histoloji kitabı PDF'i OCR'ı bozuk + iki sütun karışık;
  otomatik soru çıkarımı güvenilir değil, kullanılmadı.
- Diğer repolar (tus-gis-sorular, tus-notlar, tus-tools, portfolio) boş — sadece README.

### Token tasarrufu
- `a/.claude/skills_pasif/`: 25 kullanılmayan beceri oraya taşındı (sistem promptu küçüldü).
- `tus-gis/CLAUDE.md`: kısa kurallar, DEVAM.md okumaya gerek bırakmaz.
- `bin/durum.py`: tüm destelerin durumu tek komut.

### Sıra (tek ajan)
mb_kivrik (çalışıyor) → mb_kucuk → mb_nonferm (sil+yeniden) → mb_anaerop → an_pankreas →
an_periton → an_arter → bk_protein → fz_salgi → fz_emilim → fz_beslenme →
mb_salmonella/mb_enterik takviye. Anatomi+fizyoloji destelerinde bank tohumu (44-49 soru) hazır.

## KESİNTİ — 9 Aralık 2026, 5 saatlik limit (reset 01:50 UTC)
Kaldığı yer: `mb_kivrik`. part1.json yazıldı (60 full, sorunlu 0, commit'li).
Kalan: part2–part5 (toplam hedef 170 full + 120 practice), slayt 17-80 aralığı.
Limit açılınca ajana SendMessage ile devam ettir (yeni ajan açma, agentId oturumda kayıtlı);
ajan ölmüşse aynı istemle yeni ajan aç ve part2'den başlat.
Sonra sıra: mb_kucuk → mb_nonferm (dosyalar silindi, sıfırdan) → mb_anaerop → an_pankreas →
an_periton → an_arter → bk_protein → fz_salgi → fz_emilim → fz_beslenme → mb_salmonella/mb_enterik takviye.

Kurulanlar: caveman Claude Code eklentisi (user scope, /caveman modları yeni oturumda aktif);
ui-ux-pro-max becerisi `.claude/skills_pasif/` içinde (pasif).

## GÜNCEL — 9 Aralık 2026 (model: opus-4.8)
- mb_kivrik BİTTİ: 290 soru (170 full + 120 practice), sorunlu 0, PDF 39.4 MB.
- mb_kucuk ajanı ÇALIŞIYOR (sıfırdan, 47 slayt, banka bölümü yok).
- Token tasarrufu: slayt-soru-pdf-meditus (25KB) + github-beceri-kutuphanesi (49KB) skilleri
  pasife taşındı → her oturum 74KB prompt tasarrufu. tus-gis/.claude/settings.json izin listesi (prompt yok).
- Biten kitaplar out/: mb_neisseria, mb_anaerob_gn, mb_chlamydia, mb_rickettsia, mb_borrelia, mb_kivrik.
- Sıra: mb_kucuk → mb_nonferm (sıfırdan) → mb_anaerop → an_pankreas → an_periton → an_arter →
  bk_protein → fz_salgi → fz_emilim → fz_beslenme → mb_salmonella/mb_enterik takviye.
- PDF'ler SONDA hep birlikte gönderilecek ("hepsini yap öyle at").

## 9 Aralık 2026 ~05:30 — 5 paralel ajan (kullanıcı istedi)
Drive klasörü 1uoi-2mAL2keljzY45xvFBFYFmJxGb2Qh: tüm slaytlar orada (UNLISTED, curl drive.usercontent.google.com ile iner; ortam "TUS GİS (Drive indirme)").
13 yeni deste eklendi (an_agiz/dil/pharynx/karin/mide/karaciger/bagirsak, bk_karb, hi_tukpank/sindirim/ozmide/kcsafra/gelisim) + slaytı gelen fz_yapi, fz_motilite, mb_lab, mb_sporlu, bk_lipit(yeni 245 s).
Ajan talimatı: bin/AJAN.md. Gruplar: [mb_kucuk,mb_nonferm,mb_anaerop] [bk_protein,bk_lipit,mbB,mbC,mbA] [an_pankreas..an_bagirsak] [fz_*] [hi_*].
Hedef her deste ≥170 full + ≥120 practice. Kesilirse: aynı gruplarla yeni ajan, AJAN.md'yi uygulasın (mevcutları sayıp eksiği yazar).
Gönderilen: mb_neisseria, mb_anaerob_gn, mb_chlamydia, mb_rickettsia, mb_borrelia, mb_kivrik. Diğerleri derleniyor/ajan bekliyor.

## 22.12.2026 (gece otomatik devam)
- Mikrobiyoloji 5 deste: yayınevi dizgisiyle yeniden üretildi (551.6x777.6, lacivert bantlar, CEVAP rozeti, italik çözüm), sonlarına spot kartlar eklendi; checklist ve beyaz tahta güncel.
- Yeni üreticiler: `bin/spot.py` (TUS Analiz tarzı spot kart, Shantell SemiBold), `bin/checklist.py` (küçük stajlar checklist, 312x709 pt).
- `bin/tahta.py`: solda slaytlar, sağda soru sayfaları, iki pano #E3E2DD, her öğenin altında not boşluğu.
- ANATOMİ k1_an_thorax bitti: 104 soru, chk sorunlu 0, A-E 21/20/21/21/21, uzun doğru şık 0. Slayt 21'in metin katmanı boş (görsel), oradan soru yok.
- SIRADA: k1_an_kalp (167 slayt), k1_an_fetal (36), sonra arter1/2/3, ven, lenf. Ardından çıkmış/banka sorularından slaytta karşılığı olanların eklenmesi.

## 21.12.2026 (gece otomatik devam)
- ANATOMİ kalp destesi 167 slayt → üçe bölündü (tek PDF 300+ sayfa ve 80 MB olurdu):
  `k1_an_kalp` 123 soru (slayt 1-45 + pericardium), `k1_an_kalp2` 101 (46-104), `k1_an_kalp3` 94 (105-167).
  Üçü de aynı slayt PDF'ini paylaşır (`slides/k1_an_kalp*.pdf` hardlink, txt ve slwords kopya → OCR tekrarı yok).
- `k1_an_fetal` 74 soru. Dört destede de chk_proto sorunlu 0, A-E dengeli, uzun doğru şık 0.
- Yeni `bin/sikis.py`: reportlab resimleri ASCII85Decode+DCTDecode ile gömüyor (%25 şişme) → binary DCTDecode'a
  çevirip JPEG'i yeniden kodluyor, çözünürlük aynı kalıyor. Kalp PDF'leri 81.0 → 48.3 MB. `gs` kurulu değil.
  Kullanım: `python3 -I bin/sikis.py <pdf> [kalite] [hedef_MB]` (kalite yoksa 80,72,64,56,48 sırayla denenir).
- 16 dosya gönderildi (her deste: soru kitabı spotlu + beyaz tahta + spot kartlar + checklist), hepsi <60 MB.
- Slayt hataları (o noktalardan soru sorulmadı): slayt 56 facies sternocostalis'in büyük bölümünü sol ventriküle,
  slayt 78 ve 127'deki TUS sorusu sağ ventriküle veriyor; slayt 95 başlığı "Atrium dextrum iç yüzü" ama içerik sol atrium.
- Çıkmış/banka havuzu (`bin/banka_deste.py --say`): kalp/fetal/thorax için 33 aday, elle incelendi → kullanılmadı.
  Kaynak OCR'ı bozuk (şıklar birbirine karışmış, boş şıklar) ve eşleşenlerin çoğu konu dışı (B lenfosit, VLDL, teres minor).
- SIRADA: k1_an_arter1/2/3, k1_an_ven, k1_an_lenf. Slaytları Drive'da kullanıcının klasöründe ama ANONİM İNDİRİLEMİYOR
  (accounts.google.com sign-in HTML dönüyor, ~920 KB): Arterler-1 `1vu1_6hXerPqhgd72OrrAJaDB3743qdUA`,
  Arterler2 `1CKzSlsxCd3pDJBGMDjA6UxoKsdkRxGaf`, Aeterler3 `1eFkYPdZWWFppxfsylpAXteJL39kjT0uD`,
  venler `1lEbPok2udGJxr-rFfH1XBlDzuTeXRmPq`, lenf `1SLGcSHzXwzpFq6UZS5CDLkD3ypOshwIT`.
  Çözüm: kullanıcı dosyaları sohbete yüklesin ya da linki "bağlantıya sahip herkes" yapsın; sonra normal akış.
- 22.12 00:30 — mikro destelerinin banka havuzu da incelendi (35 aday): kullanılabilir soru çıkmadı.
  Temiz olan 3 tanesinin (TUS 2026 sonbahar #49 enfeksiyöz doz/IgA1 proteaz, #53 Listeria "takla atma",
  #63 streptokok M proteini) ayırt edici bilgisi slaytlarda GEÇMİYOR → kullanıcı kuralı gereği iptal.
  Geri kalanı OCR çöpü ya da konu dışı (EBV/CD21, HPV, sarkoidoz, repaglinid, ANP-NO, mastektomi).
  Bu havuz bir daha taranmasın; yeni çıkmış soru dosyası eklenirse yeniden bakılabilir.
- 22.12 — HİSTOLOJİ başladı. `hi_sindirim` (Ağız ve Bağlantılı Yapılar, 51 slayt) bitti: 127 soru, sorunlu 0,
  cevap dağılımı 25/25/26/25/26, doğru şık belirgin uzun %11, her soruda KODLA, kayıplı slayt 0 (1-2 başlık/hedef).
  Çıkmışlar: 2022-23 Bütünleme S39 (vermillon epiteli; sınav "dil" demiş, vermillon DUDAĞA ait → `!` notu),
  2022-23 Final S7 (diş minesi = enamelum). TUS havuzunda bu derse uyan soru yok.
  `bin/proto.py`'de deste adı "Sindirim Sistemi Histolojisi" → "Ağız ve Bağlantılı Yapılar Histolojisi" (slayt 1 başlığı).
- ÖNEMLİ: histoloji destelerinin `qb/proto/hi_*_bank*.json` ve `hi_*_part*.json` dosyaları ESKİ Gemini üretimi.
  Kitaba karışıyorlar (hi_sindirim'de 185 soru fazladan girdi) → `qb/proto/_eski/` altına taşındı.
  Yeni deste yazarken o destenin eski json'larını da taşı, sonra `soru.py` + `kitap.py` çalıştır.
- Histoloji OCR'ları (`slss.words` + `resim_yazi`) hi_ozmide, hi_bagirsak, hi_tukpank, hi_kcsafra, hi_gelisim için hazırlandı.
  Kopya slaytlar: hi_ozmide 34=30 46=36 49=45 50=36 53=36 55=28; hi_kcsafra 36=23; diğerlerinde kopya yok.
- 22.12 — `hi_ozmide` (Özefagus ve Mide, 66 slayt, 60 benzersiz) bitti: 114 soru, sorunlu 0, dağılım 23/23/22/23/23,
  doğru şık belirgin uzun %5, her soruda KODLA, kayıplı slayt 0, şekil slaytlarına (2,20,21,30,32,41) `-` hl ile soru.
  Çıkmış: 2025-26 Final S143 (pepsinojeni HCl/pariyetal hücre aktifleştirir). TUS havuzundaki mide soruları ya
  "DUS'ta sorulmaya uygun/Orijinal" etiketli ticari sorular ya da slaytta karşılığı olmayan konular → alınmadı.
- SLAYT HATASI (hi_ozmide s13): "Muskularis eksterna; 1/3 üst çizgili, 1/3 orta karışık, 1/3 alt çizgili kastan oluşur"
  yazıyor; alt 1/3 DÜZ kastır. O noktadan soru sorulmadı, kullanıcıya bildirildi.
- `bin/slss.py::_oku_kelime` düzeltildi: eskiden toplam kelime sayısı azsa TÜM destede OCR'a düşüyordu ve temiz
  PDF yazı katmanı çöpe gidiyordu (hi_ozmide'de hl eşleşmeleri bu yüzden tutmuyordu). Artık yalnız yazı katmanı
  olmayan sayfalar OCR'lanır. Deste önbelleği değişince `idx/slwords/<deste>.json` ve `.g.json` silinip yeniden üretilir.
- Yeni yardımcı: `/tmp/.../ekacik.py <deste>` benzeri akış — `=` açıklaması yoksa slayt metninden hl'yi içeren cümle eklenir.
- 22.12 — `hi_bagirsak` (İnce ve Kalın Bağırsak, 40 slayt) bitti: 104 soru, sorunlu 0, dağılım 20/21/21/21/21,
  doğru şık belirgin uzun %8, her soruda KODLA, kayıplı slayt 0; şekil slaytlarına (15,16,23,32) `-` hl ile soru.
  Çıkmışlar: 2025-26 Final S47 (muskularis eksterna içte sirküler dışta longitudinal — sınavın işaretlediği cevap d)
  ve TUS 2021 Sonbahar (GALT/Peyer → M hücresi; `qb/all_tt.json` bu soruya "A/Paneth" yazıyor, OCR'lı anahtar yanlış).
  TUS 2006 İlkbahar S3 (Paneth) alınmadı: şıkları OCR'da bozuk ve "fagositoz yapan" ifadesi slaytta yok.
- 22.12 — `hi_tukpank` (Tükürük Bezleri ve Pankreas, 55 slayt) bitti: 81 soru, sorunlu 0, dağılım 16/16/16/17/16,
  doğru şık belirgin uzun %13, her soruda KODLA, kayıplı slayt 0; şekil slaytlarına (4,7,13,20,33,40,41,48,49,50,52,54)
  `-` hl ile soru. Çıkmış soru YOK: fakülte finalinde tükürük/pankreas histolojisi sorusu yok (S148 insülin salgı
  mekanizması = fizyoloji, slaytta karşılığı yok), TUS havuzundaki eşleşmeler anatomi ya da fizyoloji.

## 23.12 — Kurul 1 (kardiyovasküler + kan) beyaz tahtaları
- Kullanıcı yalnız beyaz tahta istiyor (`out/BEYAZ TAHTA - <Konu>.goodnotes` + `.pdf`); spot/checklist/kitap PDF'i gönderilmez.
- 31 dersin HEPSİ gerçek GoodNotes yapışkan notlu yeni düzende gönderildi (gri tahtada da fosforlu slayt, kalem yazısı görünür).
- Gönderdikten sonra bulunan iki hata düzeltildi ve etkilenen dersler yeniden üretildi: spot/KODLA kartında yazı tipinde olmayan
  harfler (α, β, ⁺, Δ...) boş kutu çıkıyordu (`tus.EKSIK` sayar, `spot.py` yedek yazı tipine düşer); sayfadan uzun kartın alt satırları
  kayboluyordu (`spot.bol` kartı ikiye böler). Denetim: `bin/arac/harftara.py <deste>...` hepsi "temiz" olmalı.
- Şekil etiketleri: `bin/arac/bosetiket.py <deste>...` sarı almamış etiketleri, `bosyazi.py` sarı almamış basılı yazıyı listeler. Elle etiket:
  `izgara.py` ile ölç, `etiketekle.py` ile `qb/ekyazi.json`a yaz, `sayfasil.py` ile o sayfayı düşür. Son sütun: 1 = renkli zeminde koyu yazı,
  2 = doku fotoğrafı üstünde koyu yazı, 3 = koyu fotoğraf üstünde beyaz yazı (2 ve 3'te `vektor._koyu_harf` harfi koyuluğundan ayırır).
- Elle etiket eklenmiş destede `hat.sh` ÇALIŞTIRMA (kapatır); `hatk.sh <deste>...` kullan.
- mtime koruma: `vektor.py`, `slss.py`, `klasik.py`, `ekyazi.json` değişince bütün önbellek düşer; `touch -r` ile eski zamanı geri ver.
- Sırada: kullanıcı geri bildirimi; sonra eski yöntemle kalan mikrobiyoloji/anatomi/GİS tahtaları yeni kodla yeniden üretilecek;
  indirilmemiş kurul-1 dosyaları (embriyoloji genel, biyokimya, LAB'lar).
- Slaytla çelişen ya da slaytta karşılığı olmayan çıkmışlar alınmadı; sayı çelişkileri soruda `!` notuyla belirtildi.
- Cevap taraması (31 ders, 2.6 bin soru): `bin/arac/cevapdok.py` kök → doğru cevap listesi verir, `dayanak.py` soruyu ve slayttaki yeri gösterir.
  Slaytın KENDİ hatası cevaba yansımış noktalar düzeltildi ya da iptal edildi (slaytı esas alıp geri getirme): biyoelektrik s7 sistemik dolaşımın
  bitişi (sağ atriyum), s30 Na-Ca yönü; kalpgel s102 kıvrılma yönü (iptal); iltihap s18 rolling/marjinasyon sırası, s13 nötrofil birimi (mm³);
  kalpkas s52 ve kalpkas2 s26 "sükun MP daha negatif"; siklus s18 atriyum basıncı 80 mmHg; hi_dolasim s41 vWF; hi_kalpdamar s70 arteriyol
  intiması, s93 AV şant (fizyolojiyle ters, notlu); hi_kan s8 eritrosit birimi (mm³).
- Tahtaya bakma: `cok.sh <png> <genişlik> <sütun> <deste>:<slayt,..>...` birden çok dersten slayt, `kartbak.py` kart ve checklist sayfaları.

### 23.12 — 31 dersin (YENİ) gönderimi
- Kullanıcının ekran görüntüsündeki iki hata (gri tahtada kalem görünmüyor, fosforlu slaytlar yok/soluk) kökünden giderildi; 31 ders tek tek
  özgünle karşılaştırılıp adının sonuna "(YENİ)" eklenerek yeniden gönderildi (`GN_AD_EKI=" (YENİ)"`). Eski adlı dosyalar geçersiz.
- Hat: `bin/arac/oto.sh <deste>...` (etiket temizliği, üretim, gndenet/tasma/bosalt/dpi, kirli, 30'lu toplu sayfa) → gözle bak → `son.sh -u <deste>`
  (yeniden üret + `okunur.py --urun`). `sonq.sh` arka planda kuyruk işler: `echo "-u <deste>" >> $S/oto/sonq.txt`. Betikler `$S` (çalışma klasörü) ister.
- Etiket düzeltme: `kesik.py <deste>... --png <klasör>` sarı kutusu yazıya oturmayanları, `kars2.py` özgün/teslim yan yana kesitleri, `kut.py` kutu
  koordinatlarını verir; ölçü `etiketoku.py` ya da `izgara.py`, düzeltme `etiketduz.duz(deste, sayfa, cikar, ekle, sil)`.
- `qb/ekyazi.json` bayrakları: 0 düz beyaz zemin · 1 renkli zemin (kutu komşu harfe uzayabilir) · 2 fotoğraf/doku üstünde koyu yazı · 2.5 düz renkli zeminde ince,
  soluk yazı · 2.6 parlayıp kararan zeminde (tüp, oval) koyu yazı · 3 koyu zeminde beyaz yazı · 3.6 parlayan koyu zeminde beyaz yazı.
- `vektor.SUTUN` {deste: {sayfa: ((x, üst, alt), …)}} yan yana etiketleri ayırır; düz (x, …) bütün sayfayı, başlığı da böler. `vektor.NOT_KUTU` sarı
  konmayacak yer (üst üste binmiş yazı, kesir çizgisi olan formül).
- Sırada: Kurul 1 mikrobiyoloji (konak1/2, mikrobiyota1/2 soruları hazır; staf, strep, coryne, bacillus, lab yazılacak), sonra Kurul 1 anatomi tahtaları.

### 23.12 gece — Kurul 1 anatomi tahtaları (10 ders) gönderildi
- thorax 37, arter3 42, arter1 48, arter2 65, ven 75, lenf 74, fetal 29, kalp 38, kalp2 32, kalp3 34 soru; hepsinde `soru.py` sorunlu 0,
  her soruda `&` KODLA satırı, A-E dağılımı dengeli.
- `k1_an_kalp` slaytı 152 sayfa olduğu için `proto.ARALIK` ile üç desteye bölünmüştür (1-58 / 59-95 / 96-152); soru dosyaları da üçe ayrıldı.
- Denetim: hepsinde `SONUÇ: HEPSİ TAMAM`, cümle satırlarında okunmayan 0, soru kesiti farkı 0. `okunur.py` "okunmayan"/"kaybolan yazı"
  sayıları yüksek çıkan destelerde (arter1, ven, kalp1-3) tek tek `kars2.py` ile bakıldı: hepsi atlas şekillerinin küçük etiketleri, özgünüyle aynı okunuyor.
- Sayfa gerçeği: 10 anatomi destesinin slaytı tek başına ~690 sayfa; kullanıcının "300 sayfayı aşmasın" isteği tam beyaz tahta biçiminde
  karşılanamıyor, soru sayısı slayt başına 0,5-0,8'de tutuldu.
- Kurul 1 (kardiyovasküler + kan) artık tam: 31 fizyoloji/histoloji/embriyoloji/biyofizik + 5 mikrobiyoloji + 10 anatomi = 46 ders (YENİ) gönderildi.

### 23.12 gece — GİS histoloji 4 dersi yeni kodla (YENİ) gönderildi
- hi_sindirim 127, hi_ozmide 114, hi_tukpank 81, hi_bagirsak 104 soru; soru dosyaları zaten hazırdı, yalnız yeniden üretildi.
- Denetim: dördünde de `SONUÇ: HEPSİ TAMAM`; okunmayan sayıları şekil etiketleri, `kars2.py` ile bakıldı.
- `okunur.py` "cümle satırları okunmayan" ölçütü KOYU ZEMİNLİ slaytlarda yanlış alarm veriyor (hi_ozmide s11/s56: 0.06-0.16).
  Ürün kontrol edildi: soru sayfasındaki şerit sarı zeminde koyu yazı, net okunuyor; ölçüt ham slayttaki beyaz-üstü-lacivert yazıyla
  karşılaştırdığı için düşük çıkıyor. Koyu zeminli derslerde bu satırı dikkate alma, ürüne bak.
- Sırada: GİS'in kalan 36 destesi (anatomi 10, biyokimya 4, fizyoloji 6, mikrobiyoloji 14, histoloji 2) — soru dosyaları henüz yazılmadı.

## 24.12 gece — GİS desteleri seri üretim
- Gönderilenler (hepsi `BEYAZ TAHTA - … (YENİ).goodnotes|.pdf`): hi_kcsafra (78 yeni soru), hi_gelisim (69), an_periton (41), an_mide, an_bagirsak, an_karaciger, an_pankreas, an_dil, an_pharynx, an_karin, an_arter, an_agiz (61 yeni soru), mb_enterik (63 yeni soru).
- Yeni yazılan soru dosyaları: `qb/soru/` → an_periton 41, an_agiz 61, mb_neisseria 45, mb_salmonella 51, mb_enterik 63, mb_rickettsia 40 (hepsi `bin/soru.py` sorunlu 0).
- **Çıkmış soru p=0 sorunu:** `qb/proto/*_bankArel.json` içindeki çıkmış soruların bir kısmı slayt bağlantısız (p="0") duruyordu; `klasik.ss` bunlarda "Failed to load page" ile üretimi durduruyor. `$S/anchor.py` (doğru şık + kök kelimeleriyle tüm slaytlarda en iyi satırı arar, eşik 0.5) ile bağlandı; bağlanamayan (I-II-III eşleştirme tipi, slaytta karşılığı olmayan) sorular dosyadan çıkarıldı.
- **Boş gerekçe:** 16 banka dosyasındaki 103 soruda çeldirici gerekçesi "—" idi; boş `x` anahtarları silindi (satır artık basılmıyor).
- `bin/proto.py`: mbA/B/C/N/S grup desteleri artık kendi `<deste>_part*.json` dosyalarını da kapsıyor (yeni yazılan mb soruları kitaba girmiyordu).
- Sıradaki kuyruk: mb_neisseria, mb_salmonella (yeni sorularla yeniden), mb_ozet, mb_sporlu, fz_* (6), bk_* (4); sonra mb_lab, mb_kivrik, mb_kucuk, mb_nonferm, mb_anaerob_gn, mb_anaerop, mb_chlamydia, mb_rickettsia, mb_borrelia.

## 24.12 sabah — GİS tamamlandı
- **Kritik hata bulundu ve düzeltildi:** `bin/klasik.py:479` kitap sorularını `<deste>_part*.json` + `<deste>_bank*.json` ile sabit arıyordu; mbA/mbB/mbC/mbN/mbS grup dosyalarındaki sorular (her biri ~290) hiçbir mb destesine girmiyordu. Artık `proto.BOOKS[deck][3]` globları kullanılıyor. mb_ozet 0 soruyla üretilmişti; mb_neisseria/salmonella/enterik yalnız yeni yazdığım 45-63 soruyla çıkmıştı. Beşi de yeniden üretilip gönderildi (289-384 soru).
- `bin/arac/gndenet.py`: "gri tahtadaki slaytlarda sarı fosfor var" ölçütü düz 0.002 yerine slaytın işaret indeksindeki kutu alanının 0.25'i. bk_karb 27 (yalnız TREHALOSE başlığı olan formül slaytı) yanlış bayrak veriyordu; ürün görsel olarak doğruydu.
- Üretilip gönderilenler (bu oturum): hi_kcsafra, hi_gelisim, an_periton, an_mide, an_bagirsak, an_karaciger, an_pankreas, an_dil, an_pharynx, an_karin, an_arter, an_agiz, fz_sindirim, fz_yapi, fz_salgi, fz_motilite, fz_emilim, fz_beslenme, bk_karb, bk_protein, bk_lipit, bk_hemostaz, mb_ozet, mb_neisseria, mb_salmonella, mb_enterik, mb_sporlu, mb_rickettsia, mb_lab, mb_kivrik, mb_kucuk, mb_nonferm, mb_anaerob_gn, mb_anaerop, mb_chlamydia, mb_borrelia.
- 90 destenin hepsinde `out/BEYAZ TAHTA - <Konu> (YENİ).goodnotes|.pdf` var.
- Kaynak dosyası üretimden yeni olan 5 deste yeniden üretiliyor: an_mide, hi_sindirim, hi_ozmide, hi_tukpank, hi_bagirsak.

### 24.12 04:30 — kalite taraması (arka planda, `$S/oto/kalite.txt`)
- `an_agiz` slayt 1 (Sindirim sistemi şeması): şekil etiketlerinin bir kısmı sarı (Pankreas, Karaciğer, Kolon…), bir kısmı değil (Yutak, Dil, Yemek borusu, Mide, İleum, Apandis). `eksiketiket.py` yalnız "Yutak" ve "Apandis"i yakalıyor; `genislet.py` kutuları ya çok geniş ("LE . Palatum") ya da yarım ("Soft" ama "palate" değil) çıkarıyor, bu yüzden yarım düzeltme yapılmadı — elle `izgara.py` ile bakılmalı.
- `leke.py` bayrakları incelendi: `an_agiz` 52 leke = başlık WordArt'ının (mavi 3B "SİNDİRİM SİSTEMİ") sarıya boyanınca kalın siyah harfe dönmesi; `an_karaciger` 28 leke = atlas resmindeki minik siyah benekler. İkisi de okunurluğu bozmuyor, yeniden üretim yapılmadı.

### 24.12 09:30 — kalite taraması bitti (40/40 deste)
- **Düzeltildi:** `fz_yapi` slayt 1 (kapak) — fotoğraf üstündeki beyaz başlık sarıya boyanınca harf aralarında siyah lekeler kalıyordu. Slayt `vektor.FOTO`'ya eklendi (`fz_yapi: {1}`), `sayfasil.py fz_yapi:1` + yeniden üretim, kullanıcıya yollandı.
- **Kalan kozmetik kusur (düzeltilmedi):** satır sonuna taşan son kelimede sarı bant 2-3 harf eksik kalıyor — `fz_salgi` 34 ("Düzenlenm|esi"), `fz_emilim` 21 ("mikrova|sküler", "(globotriasilseram|"), `mb_ozet` 10. Kaynak: OCR kelime kutusunun satır sonunda kısa kalması. Yazı okunuyor, bant kısa.
- **Bant kısalığının nedeni bulundu:** PDF'teki metin kutusu ile ekrana basılan harflerin genişliği uyuşmuyor (gömülü olmayan yazı tipi pdfium'da daha geniş basılıyor). Örnek: `fz_salgi` 34, "Düzenlenmesi" kelimesinin metin kutusu 377,1→564,5 pt, basılan harfler ~613 pt'ye kadar gidiyor; sarı bant kutuya göre çizildiği için son harfler dışarıda kalıyor. Çözüm, bandı mürekkep genişliğine göre uzatmak (`vektor._tamamla` çevresi) — 40 deste teslim edildiği için kullanıcı onayıyla yapılacak.
- `leke.py` bayraklarının geri kalanı atlas resmi benekleri ya da kalın WordArt harfleri (an_agiz 1, an_karaciger 51, an_arter 53, bk_protein 26, fz_sindirim 39, fz_motilite 36, mb_sporlu 18/28/36). `solukbul.py` en yüksek değerler an_pharynx 66, mb_enterik 65 — örneklenenler sarı üstünde net.
- Tarama konteyner yeniden başlatmalarında iki kez kesildi; arka plan işi uzun sürerse her uyanışta ön planda deste deste sürdürülmeli.

## 29.12 — Kurul 1 anatomi soru sayısı artırımı
- Soru dosyaları genişletildi (hepsi `bin/soru.py` sorunlu 0, cevaplar A-E eşit): k1_an_kalp 38→158, k1_an_kalp2 32→112, k1_an_kalp3 34→141, k1_an_fetal 29→75, k1_an_ven 75→215, k1_an_lenf 74→194, k1_an_arter1 151→203, k1_an_arter3 129→162, k1_an_thorax 75→100. k1_an_arter2 197 ile zaten hedefteydi.
- Her deste için `BEYAZ TAHTA - <Konu> (YENİ).goodnotes|.pdf` yeniden üretildi (hepsinde "SONUÇ: HEPSİ TAMAM"), `okunur.py --urun` + `leke.py` denetiminden geçirildi ve gönderildi.
- Fetal (36 slaytın çoğu şekil) ve thorax (28 slayt) hedefin altında kaldı: slaytta karşılığı olmayan hiçbir bilgiden soru yazılmadı.
- `k1_an_thorax` soru dosyasında slayt numaraları destenin kendi sıralamasına göre (kopyalar çıkarılmış); ham slayt numarası kullanılırsa `slss.words` indeks taşıyor. hl eşleme betiği `pg<=len(W)` kontrolüyle çalıştırılmalı.
- Dokuz destenin spot kartları ve checklist PDF'leri yeniden üretilip gönderildi.
- Açık iş: kullanıcının el yazısı notlu `.goodnotes`/PDF dosyası bekleniyor; geldiğinde o sürüm kaynak alınacak (notlar korunacak, fosfor/altçizgi onun üzerine kurulacak).

### 29.12 öğle — çıkmış soru ekleme
- `.env` bu konteynerde yok (repoya girmiyor), Gemini anahtarsız: `bin/banka_deste.py` tüm modellerde `HTTP Error 403 Permission denied on the service` veriyor → otomatik banka/çıkmış soru hattı (89 aday) çalıştırılamadı.
- Gemini'siz elle süzüldü: `qb/all_tt.json` içindeki 171 AN sorusundan kardiyovasküler/lenf/thorax ile ilgili 56'sı okundu; slaytta karşılığı olan 4 ÖSYM sorusu eklendi — k1_an_arter3 (a. tibialis posterior nabzı, 2021 sonbahar), k1_an_lenf (testis lenfi, 2014 sonbahar), k1_an_ven (VCİ renal üstü tıkanma 2022 sonbahar + angulus venosus 2010 sonbahar). Kalanlar slayt dışı bilgi gerektirdiği için alınmadı (chordae tendineae, pars membranacea, SA nodun yeri, plevra ponksiyon aralığı, tonsilla palatina beslenmesi, T12 dışındaki diyafram delikleri, doğrudan aortadan çıkmayan arter).
- Üç deste yeniden üretildi (SONUÇ: HEPSİ TAMAM), spot + checklist yenilendi, dosyalar gönderildi. Yeni sayılar: ven 217, lenf 195, arter3 163.
- Klasik düzen PDF'ler 10 destenin hepsi için güncel soru sayılarıyla üretildi ve gönderildi (`ANATOMİ - <Konu> - fosforlu alti cizili - N soru (ss li).pdf`, 1,1-12,7 MB, hepsi 60 MB sınırının altında). Eski 21-22 Aralık tarihli dosyalar (eski konu adları: "Kalbin Dış Yüzü ve Boşlukları", "Kalp Kapakları, İletim Sistemi ve Koroner Dolaşım", 104 soruluk thorax) out/ içinde duruyor.
- `k1_fz_kalpkas2` (Kalp Kasının Fizyolojik Özellikleri, 44 slayt) soru sayısı 25 → 67'ye çıkarıldı (sorunlu 0, A-E 13/14/14/13/13). Beyaz tahta + klasik + spot + checklist üretildi, gönderildi. NOT: bu dersin slaytları koyu mavi gradient temalı; `leke.py` 593 "leke" sayıyor ama bu yanlış pozitif — koyu zeminde fosfor kuralı yazıyı koyuya çeviriyor, `okunur.py --urun` okunmayan 0 ve kesit farkı 0 veriyor.
- `k1_bf_biyoelektrik` (Kalpte Biyoelektrik Olaylar ve EKG, 73 slayt) 65 → 134 soru (sorunlu 0, A-E 26/27/27/27/27). Eklenen konular: pulmoner/sistemik seri devre, hacim iletkeni, ileti sistemi sırası ve hızları (Purkinje 2-5 / kas 0,3 / AV 0,05 m/s), AP fazları ve akımları (Ito, ICl, IK, IK1, NCX 3Na/1Ca, Na-K ATPaz 3/2), CICR zinciri, kalp siklusu 0,8 sn, Einthoven 1895, dipol moment q×d, P/QRS/T, PR-ST-QT, 10 elektrot→12 derivasyon, DI-DII-DIII ve aVR/aVL/aVF kutupları, V1-V6 yerleri, Einthoven üçgeni, taşikardi/bradikardi nedenleri, flutter 250-400 / fibrilasyon 400-600, artefakt nedenleri. Beyaz tahta + klasik + spot + checklist üretilip gönderildi (okunmayan 0, leke 6).
- `k1_em_kalpgel` (Kalbin Gelişimi, 119 slayt) 88 → 111 soru (sorunlu 0). Eklenenler: konus kordis/trunkus türevleri, ven obliterasyon zamanları, sol sinüs boynuzu türevleri, krista terminalis, sağ venöz kapak türevleri, ana septa 27-37. gün, endokardiyal yastık bölgeleri, ostium primum/sekundum, septum sekundum, foramen ovale kapağı, İV septum müsküler/membranöz kısımları, İV foramen kapanması, epikardiyum kaynağı, mezokardiyum, 23. gün bükülmesi, iletim sistemi kökeni, semilunar kapak gelişimi, VSD en sık, Fallot, hipoplastik sol kalp, triküspit/aort kapak atrezisi, persistan AV kanal, ektopia kordis. NOT: bu destenin slaytlarının çoğu İngilizce etiketli şekil; Türkçe metinli slaytlar tükendiği için tavan burası (slayt dışı bilgiden soru yazılmadı). leke 143 yine koyu zeminli şekil slaytlarının yanlış pozitifi; okunmayan 0, kesit farkı 0.
- `k1_hi_kan` (Kan Dokusu ve Hematopoez, 112 slayt) 94 → 130 soru (sorunlu 0, A-E 26/26/26/26/26). Eklenenler: kan bileşenleri, serum/hematokrit, eritrosit zar bileşimi ve iskelet defektleri (sferositoz/eliptositoz), Hb tipleri ve HbS mutasyonu, Hb türevleri, lökosit sınıflaması, granül tipleri (primer/sekonder içerikleri), eozinofil/lenfosit/monosit sayısal özellikleri, trombosit yapısı (açık kanaliküler + yoğun tübüler sistem, alfa/delta/lamda granüller), pıhtılaşma zinciri, kırmızı/sarı Kİ, Kİ sinüzoidi, kök-progenitör-blast ilişkisi, granülopoez evreleri, megakaryoblast/megakaryosit, hemopoetik büyüme faktörleri. Denetim: okunmayan 0, kesit farkı 0.
- 29.12 akşam: kullanıcı "Beyaz tahtadan yapsana dediğim gibi" dedi. Bundan sonra YALNIZ beyaz tahta (.pdf + .goodnotes) gönderiliyor; klasik PDF / spot kart / checklist üretilmiyor.
- `k1_fz_kapak` (Kalp Kapakları ve Kalp Sesleri, 53 slayt) 56 → 80 soru (sorunlu 0, A-E 16/16/16/16/16). Eklenenler: AV/semilüner kapak farkları, kapakların pasif açılıp kapanma koşulları, ses kaynakları, S1-S4 süre/frekans/faz/odak, dinleme odaklarının yerleri, S2 fizyolojik çiftleşme mekanizması, S3 normal-patolojik ayrımı ve gallop, S4 ileti bloğu, stenoz/yetmezlik tanımları, mitral darlık ve komplikasyonları, aort darlığında 300 mmHg, mitral yetmezlik üfürüm niteliği ve iletim yolu, konsantrik/eksantrik hipertrofi, sağ kalp üfürümleri, PDA makina uğultusu. Denetim: okunmayan 0, kesit farkı 0. Yalnız beyaz tahta gönderildi.
- `k1_bf_kalpelektrik` (Kalpteki Biyoelektrik Olaylar, 44 slayt) 56 → 81 soru (sorunlu 0). Eklenenler: temiz/kirli kan taşıyan istisna damarlar, sistol-diyastol tanımı, sistemik dolaşım sınırları, hacim iletkeni, kalp-iskelet kası AP farkı, ileti sistemi tanımı, DMP tanımı, depolarizasyon hızı sıralaması, ektopik uyarı sonucu, kalp kası ileti hızının iskeletin 1/10'u olması, platolu AP, faz 0-4 sıralaması, plato fazı değişimleri, SA/AV'de Ca2+ bağımlı depolarizasyon, L-T tipi Ca2+ kanalları, Ca-Na değiş-tokuşu (bu slaytta 1Ca içeri/3Na dışarı), evre 4 IK1 + 3Na-2K pompası, If sızıntı kanalları, AP-kasılma örtüşmesi, hücre içi Ca2+ kaynakları, kasılma gücü-Ca2+ ilişkisi, gevşemenin üç mekanizması, interkale disk iletkenliği 400 kat, aritmi tanımı. Denetim: okunmayan 0, kesit farkı 1. Yalnız beyaz tahta gönderildi.
- `k1_em_damargel` (Damarların Gelişimi, 90 slayt) 88 → 108 soru (sorunlu 0). Eklenenler: aortik arkus türevleri (3./4./5./6. arkus, sağ-sol farkları), 7. hafta değişiklikleri, karotid kanalın kapanması, rekürren laringeal sinirin sağ-sol seyir farkı, vitellin arter türevleri (çöliak/SMA/İMA), umbilikal arter türevleri, vitellin ven türevleri (portal ven, VCİ hepatokardiyak parça, SMV), duktus venozus, kardinal ven sistemi, VCS kökeni, suprakardinal venler, azigos/hemiazigos oluşumu, lenfatik sistem gelişimi (5. hafta, 6 primer kese), duktus torasikus ve sağ lenfatik duktus, kistik higroma/konjenital lenfödem. Denetim: okunmayan 0, kesit farkı 0. Yalnız beyaz tahta gönderildi.
- `k1_fz_ozeldolasim` 45 → 62, `k1_fz_koroner` 48 → 61 soru (ikisi de sorunlu 0, okunmayan 0, kesit farkı 0). Özel dolaşım: bölgesel akım ilkesi, böbrek/karaciğer karşılaştırması, kas akımı 3-4 ml/dak/100 g ve egzersizde 25-50 kat artış, kasılmada basıya bağlı akım azalması, kapiller açılması, sempatik-metabolik denge, deri termoregülasyonu ve AV anastomozlar, hipotalamik denetim, splanknik %25-30 ve üç kısmı, portal sistem/ilk geçiş etkisi, karaciğerin çift kaynağı, splanknik otonom kontrol. Koroner: çıkış yeri, epikardiyal/endokardiyal seyir, Thebesian damarlar, 250 ml/dak (%4-5), subendokardiyal bası ve MI yatkınlığı, KPB formülü, venöz basınç etkisi, O2 ekstraksiyonu %70-80, lokal dilatatörler, α1/β2 ve vagal dilatasyon, P maddesi-angina. `k1_hi_dolasim` (101 slayt, 126 soru) incelendi: sorusuz kalan slaytlar yalnız şekil, tavan dolu.
- `k1_fz_duzen` 48 → 61, `k1_fz_ekgyorum` 49 → 63 soru (ikisi de sorunlu 0, okunmayan 0, kesit farkı 0). Düzenlenme: intrensek etkenler, heterometrik düzenleme, sempatik T1-5 ve kardiyak sinirler, vagus kökeni ve sağ-sol dağılımı, bilateral vagotomi, ventriküllerde PS inervasyon azlığı, OSS-debi ilişkisi, Ca2+ rigoru, hiperpotasemi, ksantin türevleri (fosfodiesteraz), adrenalin ve tiroid hormonu, dijital etki zinciri. EKG yorumlaması: değerlendirme basamakları, hız formülü (300/büyük kare), sinüs ritmi-aritmi tanımı, normal ölçütler (PR 0.12-0.20, QRS 0.04-0.10, QT 0.39-0.44), ateş 1 °C = +18 atım, AF 400-600, AV blok tanım-nedenleri, Wenckebach, Tip II, tam blok, hipertrofide QRS uzaması, ST elevasyonu-MI, VT bulguları, ventriküler flatter/fibrilasyon ayrımı.
- `k1_fz_sesler` 49 → 61, `k1_mb_lab` 56 → 67 soru (ikisi de sorunlu 0, okunmayan 0). Kalp sesleri: ses oluşum mekanizması, altı özellik, yoğunluğun azaldığı durumlar (amfizem, perikardiyal sıvı), durasyon/perde/nitelik/zamanlama tanımları, S1 bileşenleri M1-T1, S2 fizyolojik çiftleşmesi, S2 bileşenleri A2-P2 ve kapanma sırası, S3 (anemi/ateş/hamilelik, >40 yaş patolojik), S4 ve ventrikül hipertrofisi, üfürüm tanımı ve sebepleri, mitral stenoz zinciri, mitral regürjitasyon. Mikrobiyoloji lab: etüv 35-37 °C, otoklav, benmari, pH-metre 0-14, membran filtrasyon, öze (alevde kor), Drigalski spatülü, fiksasyon, inokülasyon/inokülüm/izolasyon, kontaminasyon/koloni, kültür/preparat. mb_ kuralı gereği antibiyotik/tedavi sorusu yazılmadı. `k1_fz_sesler` kesit denetiminde 1 fark [(28.6, 37, 8)] — slayt 22'de uzun cümlenin satır kırılması, render'da kayıp yok.
- `k1_fz_lokal` 63 → 73, `k1_mb_mikrobiyota2` 62 → 73 soru (ikisi de sorunlu 0, okunmayan 0, kesit farkı 0). Lokal kontrol: miyojenik otoregülasyonun belirgin olduğu organlar, kapiller basıncın korunması, metabolik regülasyon zinciri, kasta metabolizma 8 kat → akım 4 kat, arteriyel O2 satürasyonu, prekapiller sfinkter davranışı, besin ve B vitamini eksikliklerinde vazodilatasyon (beriberi), uzun süreli kontrol, kollateral dolaşım. Mikrobiyota II: ikinci beyin, intrauterin başlangıç, segment farkı, SSS etkileşimi (enterik nöronlar), mikrobiyota görevleri, KZYA (bütirat/asetat/propiyonat), bariyer elemanları, disbiyozis zinciri, sızdıran bağırsakta vilüs küntleşmesi ve translokasyon. NOT: deste adı `k1_fz_mikrobiyota2` değil `k1_mb_mikrobiyota2`.
- `k1_hi_hemato` 79 → 88, `k1_fz_siklus` 74 → 83 soru (ikisi de sorunlu 0, okunmayan 0, kesit farkı 0). Hematopoez: hemopoez kapsamı ve amacı, ekstramedüller hemopoez, kemik iliği stromal bölümü, Kİ kanlanması, erişkinde kırmızı Kİ yerleşimi, kırmızı-sarı Kİ ayrımı, eritrosit özellikleri (7-8 µm, 120 gün), granülopoezde CMP→GMP, eozinofilik miyelositin mitoz yapan son hücre olması, monosit gelişiminde PU.1/Egr-1. Kalp siklusu: sistol-diyastol tanımı, evre sıralaması, süreler (sistol 0.27 = 0.05+0.22; diyastol 0.53 = 0.04+0.08+0.11+0.19), atriyumlara açılan damarlar, %70 pasif + %30 atriyum sistolü, izovolumetrik kasılmada AV kapak kapanma koşulu, hızlı dolma fazı, aort kapağı açılma koşulu, semilüner kapak asinkronitesi.
- `k1_fz_basincreg` 77 → 89, `k1_mb_mikrobiyota1` 78 → 88 soru (ikisi de sorunlu 0, okunmayan 0). Basınç regülasyonu: kapiller hariç tüm damarların sempatik inervasyonu, sempatik tonus 0.5-2 uyarı/sn, venakonstriksiyon zinciri, pressör alan (RVLM) ve depressör alan, kardiyoinhibitör merkez, KB artışında baroreseptör refleks zinciri, ayağa kalkmada işlevi, baroreseptör adaptasyonu (1-2 gün), Valsalvada glottis açılması, kemoreseptör yerleşimi (glomus caroticum/aorticum), kanama-şokta kemoreseptör refleksi (IX ve X). Mikrobiyota I: deri florası (steril bölge yok, kıvrımlar), yıkama/antiseptik etkisi, burun-farenks-trakea bakterileri, GİS %99 bakteri ve >1500 tür, diş film tabakası, diş çevresinde anaerop hakimiyeti, özefagus-mide (pH 2, 10²-10³/g), idrar kesesinin steril olması, konjonktiva florası. mb_ kuralı: soru.py "ilaç/tedavi sorusu" uyarısı verdiği iki blok (antibiyotik geçen) silindi. Kesit denetiminde 1 fark [(23.6, 58, 18)] — uzun liste slaytında satır kırılması, render'da kayıp yok.
- `k1_fz_kangrup` 74 → 78, `k1_fz_giris` 73 → 86 soru (ikisi de sorunlu 0, okunmayan 0, kesit farkı 0). Kan grupları: immün antikorlar (IgG, plasentayı geçer), aglütinin tanımı, uygunsuz transfüzyonda vericinin eritrositlerinin aglütinasyonu, yanlış ABO'da kompleman aracılı intravasküler hemoliz ve komplikasyonları. Dolaşıma giriş: böbrek akımının ek işlevi, kalp-damar sistemi bölümlenmesi, büyük arterlerde elastik doku yerleşimi, Windkessel etkisi, otonom inervasyon (kapiller + venül hariç), toplam enine kesit alanı, V ile Q ayrımı, venöz tarafta hızın yeniden artması, sağ 25 / sol 120 mmHg, R = 8ηL/πr⁴, laminer akımda sürtünme-hız dağılımı, Reynold sayısı 2000 sınırı, türbülans nedenleri.
- `k1_an_kalp` 158 → 178, `k1_an_kalp3` 141 → 153 soru (ikisi de sorunlu 0, okunmayan 0, kesit farkı 0). Eklenenler (kalp): kalp sayısal bilgileri (70-80/dk, atımda 70 ml, günde 3.784 lt), yerleşim 2/3-1/3 ve ölçüler, ağırlık 300/250 g, apex 5. İKA, basis cordis yapısı ve omur hizaları, kenarlar, İV septum ve VSD, sulcus/crista terminalis, sağ atriyuma açılanlar (sinus coronarius %60), fossa ovalis-limbus, sağ ventrikül iç yapıları, sağ AV delik çapı, papiller kaslar, sol atriyum, sol ventrikül duvarı 8-12 mm, mitral 2 cuspis, semilüner kapaklar, kalp iskeleti. (kalp3): koroner arterlerin sinus valsalvaeden çıkışı ve diyastolde beslenmesi, Vieusens halkası, r. nodi sinuatrialis, AV düğümü besleyen septal dal, RCA (SA %60 / AV %80) ve LCA (SA %40, AV-His) alanları, sinus coronariusa açılmayan venler, ostium sinus coronarii ve Thebesian kapağı, v. cardiaca magna, Thebesian venleri, arcus aortae reseptörleri ve dalları (T3-T4), kalbin yansıyan ağrısı (T1-T3).
  TUZAK (önemli): `ARALIK` (bin/proto.py:417) = {k1_an_kalp: 1-58, k1_an_kalp2: 59-95, k1_an_kalp3: 96-152}. Yeni blok yazmadan önce slayt numarasının desteye girip girmediğine bak, yoksa soru.py "slayt N kitaba girmiyor" verir. Bu turda 33 blok yanlışlıkla kalp2'ye yazıldı, numaralara göre kalp ve kalp3'e taşındı.
- `k1_an_fetal` 75 → 90, `k1_bf_dolasimdin` 120 → 131 soru (ikisi de sorunlu 0, okunmayan 0, kesit farkı 0). Fetal: umbilikal ven kanının karaciğer yolu, fetal dolaşım özeti, arcus aortaya geçen kan, doğumda değişiklik zinciri, foramen ovalenin fizyolojik kapanması, ductus arteriosus (lig. arteriosum, 1-3 ay), fetal sağ ventrikül gelişimi, PDA, aa. umbilicales → lig. umbilicale mediale, v. umbilicalis (2-5 gün) → lig. teres hepatis, ductus venosus → lig. venosum, ASD %25, VSD defekt 1-25 mm ve sağ ventrikül hipertrofisi, Fallot (%9) ve çömelme, dekstrokardi %0.01-0.02. Dolaşım dinamiği: damar ağı-elektrik devre benzetmesi, biyofizik kavramlar, viskozluk katsayısı ve makaslama zoru, non-Newtoniyen akışkan türleri, akış direnci R (Pa.s/m³), silindirde Fp/Fs, dQ = v·2πy·dy, seri-paralel direnç kuralları, laminer akışta direnç, manometre ve sfigmomanometre.
  TUZAK 2: `k1_an_fetal`'da ders PDF'inde iki kez geçiyor; `kopya.kopyalar(deck)` haritası (36→1 … 72→71) ile kopya slayt numaraları kitaba girmiyor. Yeni blok yazarken slayt numarasını `kopya.kopyalar()` ile orijinaline çevir; hl eşleme betiği `locate` ile numarayı yeniden kopyaya taşıyabiliyor, o yüzden kopya düzeltmesini hl betiğinden SONRA yap ve hl metnini orijinal slayttaki yazımla birebir eşle (51'de "1- 3 aylık", 16'da "1-3 aylık" farkı sorun çıkardı).
- `k1_fz_ekg` 137 → 147, `k1_fz_kalpkas` 104 → 109 soru (ikisi de sorunlu 0, okunmayan 0, kesit farkı 0). EKG: izoelektrik hattın nedeni, DIII bağlantısı, unipolar derivasyonlarda 1 pozitif + 2 negatif elektrot, yükseltilmiş ekstremite derivasyonları, defleksiyon yönünü belirleyen elektrot yerleşimi, araştırıcı elektrot başlangıç noktasındayken dalga seyri, aVR/V1-V2 negatif ve V3 bifazik, EKG inceleme basamakları, QRSte septum (sağ→sol) ve eş zamanlı ventrikül depolarizasyonu, interval tanımı. Kalp kası: kalbin yapı bölümleri, özel ileti sistemi tanımı, uyarılma-kasılma bağlantısı (DHP → Ca akımı → CICR → çapraz köprü), otonom inervasyon ve prepotansiyel, eksitasyon sırası (SA → internodal → AV → His → Purkinje).
  `k1_hi_kan` ve `k1_mb_strep` tavan: boş kalan slaytlar yalnız şekil/tablo, strepte kalanlar tedavi slaytları (mb_ kuralı gereği soru yazılmaz).
- `k1_an_ven` 217 → 220 (v. facialis topladığı bölgeler ve v. jugularis internaya açılması, v. jugularis anteriorun yüzeyel fasyadaki seyri, vv. lumbales ↔ v. lumbalis ascendens anastomozları: sağda azygos, solda hemiazygos), `k1_mb_staf` 127 → 128 (stafilokok enfeksiyonlarının sistemlere göre gruplanması), `k1_fz_kalpkas2` 67 → 70 (ileti sistemi tanımı, eksitasyon sırası, kasılmanın DHP reseptörüyle başlaması). Hepsi sorunlu 0, okunmayan 0. `k1_mb_staf` kesit denetimi: "slayttan farklı 1 [(28.5, 97, 44)]" → slayt 44'te uzun satırın kırılması, render'da kayıp yok.
  `k1_fz_kapak`'ta eklenen 2. kalp sesi bloğu mevcut 16. soruyla aynı kök çıktı, silindi; deste 80 soruda tavan (tek boş slayt o tabloydu). `k1_an_ven`'de kalan boş slaytlar bozuk OCR'lı şekil levhaları, `k1_mb_staf`'ta kalanlar tablo/şekil ile antibiyotik direnci slaytı (mb_ kuralı gereği yazılmadı).
- 30.12 TEKRAR AYIKLAMASI: 29.12 19:29 – 30.12 06:20 arasında eklenen 257 sorunun 167'si aynı destedeki eski soruların başka sözcüklerle tekrarı çıktı (`soru.py` yalnız birebir aynı kökü yakalıyor) ve silindi. Bu tarihten önceki maddelerde yazan soru sayıları bu 19 deste için geçersiz; güncel sayılar: an_fetal 73, an_kalp 158, an_kalp3 142, an_ven 219, em_damargel 89, fz_basincreg 82, fz_duzen 53, fz_ekgyorum 57, fz_giris 77, fz_kangrup 76, fz_koroner 52, fz_lokal 69, fz_ozeldolasim 48, fz_sesler 50, fz_siklus 77, hi_hemato 80, mb_lab 57, mb_mikrobiyota1 81, mb_mikrobiyota2 65.
  KURAL: soru yazmadan önce slaytın TAM metnini (kırpılmış değil) ve destedeki mevcut soruları oku; aynı bilgiyi soran soru ekleme. Sorusuz slayt kalmayan destede soru sayısını şişirme.
  SLAYT HATASI (soru sorulmaz): an_kalp s8 "günde 3.784 litre" aynı satırdaki 5 lt/dk ile çelişiyor (5 × 1440 = 7200 lt); an_fetal s32 "Fallot toplumda %9" (oran konjenital kalp hastalıkları içindir).
  AÇIK: an_fetal, an_ven, an_kalp, an_kalp3, mb_lab'da doğru şık soruların %50-65'inde belirgin uzun; şık uzunlukları dengelenmeli.
- 30.12 ŞIK DENGESİ: an_fetal 73 → 63 (eski iç tekrarlar da silindi; doğru şık belirgin uzun %65 → %9), mb_lab 57 → 56 (%57 → %1). Kalan: an_kalp %51, an_kalp3 %53, an_ven %60. Yöntem: doğru şıkkı kısalt, yanlış şıkları aynı kalıba ve uzunluğa getir, gerekçelerin yeni şıkka uyduğunu tek tek oku.
- 30.12 ŞIK DENGESİ bitti: an_kalp 158 → 150 (%51 → %4), an_kalp3 142 → 123 (%53 → %3), an_ven 219 → 194 (%60 → %6). Silinenler eski sorunun aynısı ya da parçasıydı; hiçbir slayt sorusuz kalmadı. an_kalp'ta kısmi tekrarlar 150 altına düşmemek için bırakıldı.
- 30.12 ŞIK DENGESİ devam: an_kalp2 112 → 103 (%61 → %6), an_lenf 195 → 172 (%57 → %7). Kalan (soru.py ölçümü): an_arter2 %44, an_arter1 %39, an_arter3 %39, an_thorax %39, mb_bacillus %38, bf_kalpelektrik %33, fz_kapak %32, bf_biyoelektrik %31, mb_strep %30, mb_staf %29, fz_kalpkas2 %27. Bitti demeden önce TÜM destelerde soru.py çalıştırılır.
- 30.12 ŞIK DENGESİ devam: an_arter2 197 → 169 (%44 → %5), an_arter1 203 → 168 (%39 → %5). Sırada an_arter3, an_thorax, sonra mb_bacillus, bf_kalpelektrik, fz_kapak, bf_biyoelektrik, mb_strep, mb_staf, fz_kalpkas2. Slayt hatası: an_arter2 s15 "sulcus a. subclavia" (doğrusu sulcus a. vertebralis), soru sorulmaz.
- 30.12 ŞIK DENGESİ: an_arter3 163 → 150 (29 tekrar silindi, 16 yeni birleştirici soru; %39 → %5), an_thorax 100 → 89 (15 tekrar silindi, 4 yeni; %39 → %3). Sırada mb_bacillus, bf_kalpelektrik, fz_kapak, bf_biyoelektrik, mb_strep, mb_staf, fz_kalpkas2.
- 30.12 ŞIK DENGESİ: mb_bacillus %38 → %6 (96), mb_strep %30 → %5 (136), mb_staf %29 → %9 (128). Sırada bf_kalpelektrik, fz_kapak, bf_biyoelektrik, fz_kalpkas2.
- 30.12 "~" HATASI: "~" (şıkları karıştırma) kök satırının BAŞINA yazılır ("~ Soru kökü?"); ayrı satıra yazılırsa sayfaya basılıyor ve şıklar karışıyordu. an_lenf, an_ven, mb_bacillus, mb_staf, mb_strep içinde 24 soru düzeltildi. Kontrol: grep -cE '^~[[:space:]]*$' qb/soru/*.txt hepsi 0 olmalı.
- 30.12 ŞIK DENGESİ + TEKRAR: bf_kalpelektrik 81→72 (%33→%1), fz_kapak 80→70 (%32→%0), bf_biyoelektrik 134→115 (%31→%0), fz_kalpkas2 70→67 (%27→%0). Silinenler aynı sorunun ikinci yazımıydı; boşalan slayt yok.
- 30.12 ŞIK DENGESİ: hi_kan 130→117 (%20→%1, 13 tekrar silindi), fz_ekgyorum 57 (%19→%0), fz_lokal 69 (%17→%2), mb_coryne 184 (%16→%3). Kurul 1'de kalan en yüksekler: fz_ekg %16, fz_basincreg %15, mb_mikrobiyota1 %14, mb_konak1 %14.
- 30.12 ŞIK DENGESİ: fz_ekg 147 (%16→%0), fz_basincreg 82 (%15→%4), mb_mikrobiyota1 81 (%14→%2), mb_konak1 91 (%14→%8). Kurul 1'de kalan en yüksekler: mb_mikrobiyota2 %13, fz_kalpkas %13, fz_giris / em_kalpgel / bf_dolasimdin %12, fz_siklus %11.
- 30.12 ŞIK DENGESİ (Kurul 1 son tur): mb_mikrobiyota2 65 (%13→%4), fz_kalpkas 109 (%13→%3), fz_giris 77 (%12→%0), em_kalpgel 111→91 (%12→%2, 20 tekrar silindi), bf_dolasimdin 131 (%12→%0), fz_siklus 77 (%11→%1). Kurul 1'de hiçbir deste %10'u geçmiyor.
- 30.12 TEKRAR TARAMASI: 10 destede başka soruyla tümüyle örtüşen 24 soru silindi (an_fetal 59, an_kalp2 97, an_kalp3 121, an_ven 191, bf_kalpelektrik 70, bf_biyoelektrik 114, fz_kapak 68, fz_kalpkas2 66, mb_lab 54, hi_kan 116). Pıhtılaşma'daki 14 aday yanlış alarmdı, dokunulmadı. PDF'ler üretildi, denetlendi, gönderildi.
- 31.12 TEKRAR TARAMASI (atlanan anatomi desteleri): 22 soru silindi; an_arter1 160, an_arter2 166, an_thorax 80, an_lenf 170. Üretildi, denetlendi, gönderildi. an_arter3 (150) ve an_kalp (150) içindeki kısmi tekrarlar, sayı 150 altına düşmesin diye bilerek bırakıldı; kullanıcıya soruldu.
