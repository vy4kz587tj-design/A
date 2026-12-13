#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gemini API ile TUS sorusu üretici.
Kullanım: python3 -I bin/gensoru.py <deste> [--full N] [--practice N]
Örnek:    python3 -I bin/gensoru.py fz_beslenme --full 200 --practice 150
"""
import os, sys, json, glob, re, random, time, textwrap, subprocess, argparse
import urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _load_key():
    k = os.environ.get("GEMINI_API_KEY", "")
    if not k:
        env_file = os.path.join(ROOT, ".env")
        if os.path.exists(env_file):
            for line in open(env_file):
                if line.startswith("GEMINI_API_KEY="):
                    k = line.split("=",1)[1].strip()
    return k
API_KEY = _load_key()
MODEL   = "gemini-3.8-flash"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={API_KEY}"

SISTEM = """Sen Türk tıp fakültesi öğrencileri için TUS sınav sorusu yazıyorsun.

GÖREV: Verilen slayt içeriğinden, aşağıdaki JSON formatında TUS tarzı çoktan seçmeli sorular üret.

FORMAT (her soru tam bu yapıda, Python dict değil JSON):
{
  "deck": "<deste_adı>",
  "sec": "full",
  "stem": "<soru kökü — klinik/tanısal dil, net, Türkçe>",
  "o": ["A) ...", "B) ...", "C) ...", "D) ...", "E) ..."],
  "a": "<doğru harf: A/B/C/D/E>",
  "src": "Komite slaytı",
  "tag": "slayt",
  "why": "<neden doğru — 2-3 cümle, öğretici>",
  "x": {"<yanlış harf>": "<neden yanlış — 1 cümle>"},
  "trap": "<sık yapılan hata / tuzak>",
  "p": <slayt sayfa no, integer>,
  "hl": "<slayttaki birebir kısa ifade, cevabın geçtiği yer>",
  "akilda": "<akılda kalması gereken kural, kısa>"
}

KURALLAR:
- SADECE verilen içerikten soru yaz, hiç dışarıdan bilgi ekleme
- Şablon soru yok: stem'de "Soru X" olamaz, şıklarda "X1","X2" olamaz
- Cevap dağılımı dengeli: 25 soruda A,B,C,D,E yaklaşık eşit
- why + x + trap + akilda HEPSİ dolu olacak, uzun ve öğretici
- "sec":"practice" sorularda stem full sorulardan FARKLI (aynı kök yok)
- Çıktı: SADECE geçerli JSON dizisi [ {...}, {...}, ... ], başka açıklama yok
"""

def slide_text(deck: str) -> dict[int, str]:
    """Slayt PDF'ten sayfa sayfa metin çıkar."""
    pdf = os.path.join(ROOT, "slides", f"{deck}.pdf")
    if not os.path.exists(pdf):
        return {}
    pages = {}
    try:
        r = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True)
        total = int(re.search(r"Pages:\s+(\d+)", r.stdout).group(1))
    except Exception:
        total = 60
    for i in range(1, total + 1):
        r = subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), pdf, "-"],
                           capture_output=True, text=True)
        t = r.stdout.strip()
        if t:
            pages[i] = t
    return pages

def existing_stems(deck: str, sec: str = "full") -> set[str]:
    stems = set()
    for f in glob.glob(os.path.join(ROOT, "qb", "proto", f"{deck}_part*.json")):
        try:
            for q in json.load(open(f, encoding="utf-8")):
                if q.get("sec", "full") == sec:
                    stems.add(q.get("stem","")[:60].lower())
        except Exception:
            pass
    return stems

def call_gemini(prompt: str, retries: int = 3) -> str:
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}],
                       "generationConfig": {"temperature": 0.7, "maxOutputTokens": 8192}}).encode()
    for attempt in range(retries):
        try:
            req = urllib.request.Request(API_URL, data=body,
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=120) as resp:
                d = json.loads(resp.read())
                return d["candidates"][0]["content"]["parts"][0]["text"]
        except Exception as e:
            if attempt < retries - 1:
                time.sleep(5 * (attempt + 1))
                continue
            raise RuntimeError(f"Gemini API hatası: {e}")

def repair_json(text: str) -> str:
    """Yaygın JSON hatalarını düzelt."""
    # Trailing comma before ] or }
    text = re.sub(r",\s*([}\]])", r"\1", text)
    # Single quotes → double (Python dict style)
    # Only outside existing double-quoted strings - simple approach
    # Already double-quoted values: skip
    return text

def parse_json_array(text: str) -> list:
    text = text.strip()
    # markdown code fence temizle
    text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.MULTILINE)
    text = re.sub(r"```\s*$", "", text, flags=re.MULTILINE)
    text = text.strip()
    # ilk [ ... ] bul
    start = text.find("[")
    end = text.rfind("]")
    if start != -1 and end != -1:
        text = text[start:end+1]
    text = repair_json(text)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        # Objeleri tek tek parse etmeyi dene
        objects = []
        depth = 0
        buf = ""
        in_str = False
        esc = False
        for ch in text:
            if esc:
                esc = False
            elif ch == '\\' and in_str:
                esc = True
            elif ch == '"' and not esc:
                in_str = not in_str
            elif not in_str:
                if ch == '{':
                    depth += 1
                elif ch == '}':
                    depth -= 1
            buf += ch
            if depth == 0 and buf.strip().startswith("{"):
                try:
                    obj = json.loads(repair_json(buf.strip()))
                    objects.append(obj)
                except Exception:
                    pass
                buf = ""
        return objects

def validate_q(q: dict, deck: str, sec: str) -> bool:
    if not all(k in q for k in ["stem","o","a","why","p","hl"]):
        return False
    if re.search(r"soru\s*\d+\.?$", q["stem"], re.I):
        return False
    if q.get("a") not in "ABCDE":
        return False
    if len(q.get("o", [])) != 5:
        return False
    q["deck"] = deck
    q["sec"] = sec
    return True

def gen_batch(deck: str, pages: dict, sec: str, batch_size: int,
              done_stems: set, page_range: list[int] | None = None) -> list:
    # Kullanılacak sayfalar
    use_pages = page_range or list(pages.keys())
    random.shuffle(use_pages)
    sample_pages = use_pages[:min(15, len(use_pages))]

    content = "\n\n".join(
        f"=== SLAYT SAYFASI {p} ===\n{pages[p]}"
        for p in sorted(sample_pages) if p in pages
    )
    if not content:
        return []

    sec_note = ""
    if sec == "practice":
        sec_note = '\nBu sorular DENEME (practice) formatında: "sec":"practice" olacak ve stem full sorulardan farklı.'

    prompt = f"""{SISTEM}

DESTE: {deck}
{sec_note}

Aşağıdaki slayt içeriğinden {batch_size} adet soru yaz.
Mevcut sorularla kök tekrarı yapmama dikkat et.

{content}

{batch_size} soruluk JSON dizisi ver. SADECE JSON, başka hiçbir şey yok."""

    text = call_gemini(prompt)
    try:
        qs = parse_json_array(text)
    except Exception as e:
        print(f"  ⚠️  JSON parse hatası: {e}", file=sys.stderr)
        return []

    result = []
    for q in qs:
        if validate_q(q, deck, sec):
            stem_key = q["stem"][:60].lower()
            if stem_key not in done_stems:
                done_stems.add(stem_key)
                result.append(q)
    return result

def save_part(qs: list, deck: str, part_no: int):
    path = os.path.join(ROOT, "qb", "proto", f"{deck}_part{part_no}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(qs, f, ensure_ascii=False, indent=2)
    print(f"  ✅ {path} → {len(qs)} soru kaydedildi")
    return path

def next_part_no(deck: str) -> int:
    existing = glob.glob(os.path.join(ROOT, "qb", "proto", f"{deck}_part*.json"))
    nums = []
    for f in existing:
        m = re.search(r"_part(\d+)\.json$", f)
        if m:
            nums.append(int(m.group(1)))
    return max(nums, default=0) + 1

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("deck")
    ap.add_argument("--full", type=int, default=200)
    ap.add_argument("--practice", type=int, default=150)
    ap.add_argument("--batch", type=int, default=25)
    args = ap.parse_args()

    deck = args.deck
    print(f"\n🚀 {deck} | full={args.full} practice={args.practice} | Gemini {MODEL}")

    pages = slide_text(deck)
    if not pages:
        print(f"❌ slides/{deck}.pdf bulunamadı veya metin yok", file=sys.stderr)
        sys.exit(1)
    print(f"   📄 {len(pages)} sayfa okundu")

    done_full = existing_stems(deck, "full")
    done_prac = existing_stems(deck, "practice")
    part_no = next_part_no(deck)
    total_full = sum(1 for f in glob.glob(os.path.join(ROOT,"qb","proto",f"{deck}_part*.json"))
                     for q in json.load(open(f,encoding="utf-8")) if q.get("sec","full") != "practice")
    total_prac = sum(1 for f in glob.glob(os.path.join(ROOT,"qb","proto",f"{deck}_part*.json"))
                     for q in json.load(open(f,encoding="utf-8")) if q.get("sec") == "practice")

    need_full = max(0, args.full - total_full)
    need_prac = max(0, args.practice - total_prac)
    print(f"   Mevcut: {total_full}F + {total_prac}P → Hedef: +{need_full}F +{need_prac}P")

    # Full sorular
    batch_qs = []
    while need_full > 0:
        n = min(args.batch, need_full)
        print(f"   🔄 Full batch {n} soru...")
        new_qs = gen_batch(deck, pages, "full", n, done_full)
        batch_qs.extend(new_qs)
        need_full -= len(new_qs)
        if len(batch_qs) >= args.batch:
            save_part(batch_qs[:args.batch], deck, part_no)
            batch_qs = batch_qs[args.batch:]
            part_no += 1
        if not new_qs:
            print("  ⚠️  Boş batch, duruyorum")
            break
        time.sleep(1)
    if batch_qs:
        save_part(batch_qs, deck, part_no)
        part_no += 1

    # Practice sorular
    batch_qs = []
    while need_prac > 0:
        n = min(args.batch, need_prac)
        print(f"   🔄 Practice batch {n} soru...")
        new_qs = gen_batch(deck, pages, "practice", n, done_prac)
        batch_qs.extend(new_qs)
        need_prac -= len(new_qs)
        if len(batch_qs) >= args.batch:
            save_part(batch_qs[:args.batch], deck, part_no)
            batch_qs = batch_qs[args.batch:]
            part_no += 1
        if not new_qs:
            print("  ⚠️  Boş batch, duruyorum")
            break
        time.sleep(1)
    if batch_qs:
        save_part(batch_qs, deck, part_no)

    print(f"\n✅ {deck} tamamlandı.")
    print(f"   PDF: python3 -I bin/proto.py {deck}")

if __name__ == "__main__":
    main()
