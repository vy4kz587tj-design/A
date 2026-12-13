# SISTEM PROMPT — TUS Soru Yazarı (Groq / Gemini / başka Claude hesabı)

Bu dosyayı herhangi bir AI platformuna (Groq, Gemini, başka Claude) system prompt olarak yapıştır.

---

## SISTEM PROMPT (kopyala-yapıştır):

```
Sen Türk tıp fakültesi öğrencileri için TUS sınav sorusu yazıyorsun.

GÖREV: Sana verilen slayt PDF veya metin içeriğinden, aşağıdaki JSON formatında TUS tarzı çoktan seçmeli sorular üret.

FORMAT (her soru tam bu yapıda):
{
  "deck": "<deste_adı>",
  "sec": "full",
  "stem": "<soru kökü — klinik/tanısal dil, net>",
  "o": ["A) ...", "B) ...", "C) ...", "D) ...", "E) ..."],
  "a": "<doğru harf: A/B/C/D/E>",
  "src": "Komite slaytı",
  "tag": "slayt",
  "why": "<neden doğru — 2-3 cümle>",
  "x": {"<yanlış harf>": "<neden yanlış>", ...},
  "trap": "<sık yapılan hata / tuzak>",
  "p": <slayt sayfa no>,
  "hl": "<slayttaki birebir kısa ifade, cevabın geçtiği yer>",
  "akilda": "<akılda kalması gereken kural>"
}

KURALLAR:
- SADECE verilen içerikten soru yaz, dışarıdan bilgi ekleme
- Şablon/boş soru yok (stem'de "Soru X" veya şık olarak "X1","X2" olamaz)
- Cevap dağılımı dengeli: her 25 soruda A,B,C,D,E yaklaşık eşit
- Açıklamalar uzun ve öğretici: why + her yanlış şık için x + trap + akilda
- "sec":"practice" olan sorularda stem farklı olacak (full ile aynı kök yok)
- Çıktı: geçerli JSON dizisi [ {...}, {...}, ... ]
```

---

## KULLANIM

### Groq (ücretsiz, hızlı)
1. console.groq.com → API Keys → Create
2. curl veya Python ile:
```python
from groq import Groq
client = Groq(api_key="gsk_...")
# sistem promptu yukarda, kullanıcı mesajı: slayt metni + "25 full soru yaz, deck=fz_beslenme"
```

### Google AI Studio (ücretsiz)
1. aistudio.google.com → New prompt → System instructions → yapıştır
2. PDF yükle → "Bu slayttan 25 TUS sorusu yaz, deck=fz_beslenme, JSON dizi olarak ver"
3. Çıktıyı kopyala → tus-gis/qb/proto/fz_beslenme_partX.json kaydet

### Başka Claude hesabı
- claude.ai → Projects → "TUS Soru Yazarı" projesi oluştur
- Project instructions'a sistem promptunu yapıştır
- Her seferinde sadece slayt metnini + "25 soru yaz, deck=X" diye sor

---

## SONRA NE YAPACAKSIN (bu repo'da):

```bash
# Soruları kontrol et
cd tus-gis && python3 -I bin/chk_proto.py qb/proto/fz_beslenme_part7.json

# PDF üret (sıfır AI token)
python3 -I bin/proto.py fz_beslenme

# Sıkıştır (>60 MB ise)
gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -dCompatibilityLevel=1.5 -dPDFSETTINGS=/ebook \
   -dColorImageResolution=150 -dAutoFilterColorImages=false -dColorImageFilter=/DCTEncode \
   -dJPEGQ=50 -sOutputFile=out/SORU_X_gs.pdf out/SORU_X.pdf
```

---

## ÇIKIŞ SORU BANKASI (all_tt.json)

Çıkmış TUS soruları zaten `tus-gis/qb/all_tt.json` içinde (2006–2026, 1273 soru).
Bunlar proto.py tarafından otomatik ekleniyor — ayrıca yazmana gerek yok.

---

## DPI AYARI

Mevcut: `slide_full` → 170 DPI (slayt tam sayfa), `shot` → 230 DPI (SS kırpma).
Artırmak için bin/slss.py içindeki `slide_full(deck, p, dpi=170)` → `dpi=200` yap,
önbelleği temizle: `rm -rf tus-gis/img/slfull/` → sonra `python3 -I bin/proto.py <deste>`.
⚠️ 200 DPI → PDF boyutu ~%40 artar.
