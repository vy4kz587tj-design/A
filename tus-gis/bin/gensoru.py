#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gemini API ile TUS sorusu üretici.
Kullanım: python3 -I bin/gensoru.py <deste> [--full N] [--practice N]
Örnek:    python3 -I bin/gensoru.py fz_beslenme --full 200 --practice 150
"""
import os, sys, json, glob, re, random, time, textwrap, subprocess, argparse
import urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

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
Gerçek TUS çıkmış soruları incelemiş, TUS tarzını çok iyi bilen bir uzman gibi davran.

GÖREV: Verilen slayt içeriğinden, aşağıdaki JSON formatında yüksek kaliteli TUS tarzı sorular üret.

FORMAT (her soru tam bu yapıda, Python dict değil JSON):
{
  "deck": "<deste_adı>",
  "sec": "full",
  "stem": "<klinik/tanısal dil, net, kısa vaka veya doğrudan soru — TUS tarzı>",
  "o": ["A) ...", "B) ...", "C) ...", "D) ...", "E) ..."],
  "a": "<doğru harf: A/B/C/D/E>",
  "src": "Komite slaytı",
  "tag": "slayt",
  "why": "<neden doğru — 3-4 cümle, mekanizma, klinik önemi, slayttaki dayanak>",
  "x": {"A": "<neden yanlış>", "B": "<neden yanlış>", "C": "<neden yanlış>", "D": "<neden yanlış>", "E": "<neden yanlış>"},
  "trap": "<TUS'ta sık karıştırılan nokta — somut>",
  "p": <slayt sayfa no, integer>,
  "hl": "<slayttaki birebir 3-8 kelimelik ifade — cevabın geçtiği yer>",
  "akilda": "<tek cümle akılda kalıcı kural — mnemonic veya klinik ipucu>"
}

SORU KALİTESİ KURALLARI:
1. SADECE verilen slayt içeriğinden soru yaz; slayt dışı bilgi ekleme
2. Şablon/boş soru yok: her stem özgün klinik senaryo veya doğrudan kavram sorusu
3. Şıklar homojen: tümü aynı kategoriden (hepsi ilaç, hepsi bakteri, hepsi anatomik yapı gibi)
4. Cevap dağılımı dengeli: her 20 soruda A,B,C,D,E yaklaşık eşit
5. x alanında DOĞRU OLAN harf hariç diğer 4 şıkkın açıklaması ayrı ayrı yaz
6. hl alanı slayttan birebir kopyalanmış kısa ifade olmalı (büyük-küçük önemli)
7. TUS tarzı: vaka varsa yaş/cinsiyet/belirti + ne sorulduğu net
8. why + x + trap + akilda HEPSİ dolu, uzun, öğretici
9. "sec":"practice" sorularda stem full sorulardan TAMAMEN FARKLI açıdan
10. Çıktı: SADECE geçerli JSON dizisi [ {...}, {...}, ... ], başka hiçbir şey yok

SORUYU TERSTEN KUR (her soru bağımsız bir denetçiye yalnız slayt metniyle çözdürülecek; tutmayan atılır):
11. Önce slayttan tek bir cümle seç (hl), cevabı O cümleden çıkar, sonra kökü yaz.
12. Çeldiriciler aynı slaytta YANLIŞ olduğu açıkça görülen ya da başka bir yapıya/kavrama ait bilgiler olsun;
    "kısmen doğru" veya slaytta hiç geçmeyen şık koyma — tek ve kesin doğru şık olmalı.
13. Doğru şıktaki sayı/oran/isim slayttaki ile birebir aynı olsun; doğru şık diğerlerinden belirgin uzun olmasın.
14. Mikrobiyoloji (mb_) destelerinde antibiyotik, tedavi, ilaç, profilaksi, antibiyogram sorusu YAZMA; slayttaki tedavi bölümlerini atla (bu kurulda sorulmuyor).
15. Kökte "slayta göre", "slaytta", "slayttaki" gibi ifadeler KULLANMA: Arel fakülte sınavı ve TUS soruları gibi doğal sınav dili kullan
    (verilen gerçek sınav sorusu örneklerinin tarzında; örnekleri kopyalama, slayttaki başka bilgilerden yeni soru kur).
"""

def slide_text(deck: str) -> dict[int, str]:
    """Sayfa sayfa slayt metni: önce slides/txt/<deste>.txt (OCR'lu, bin/metin.py), yoksa pdftotext."""
    txt = os.path.join(ROOT, "slides", "txt", f"{deck}.txt")
    if os.path.exists(txt):
        parts = re.split(r"=== SLAYT (\d+) ===", open(txt, encoding="utf-8").read())
        pages = {int(parts[k]): parts[k + 1].replace("\x0c", "").strip()
                 for k in range(1, len(parts) - 1, 2) if parts[k + 1].replace("\x0c", "").strip()}
        if len(pages) >= 3 or len(parts) <= 5:
            return pages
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
    for pattern in [f"{deck}_part*.json", f"{deck}_bank*.json"]:
        for f in glob.glob(os.path.join(ROOT, "qb", "proto", pattern)):
            try:
                for q in json.load(open(f, encoding="utf-8")):
                    if q.get("sec", "full") == sec:
                        stems.add(q.get("stem","")[:60].lower())
            except Exception:
                pass
    return stems

# her modelin ücretsiz günlük kotası ayrı (3-flash-preview: 20/gün) → çok model sırayla; YAZARLAR ortam değişkeniyle değişir
WRITERS = os.environ.get("YAZARLAR", "gemini-3.8-flash,gemini-3.6-flash,gemini-3-flash-preview,gemini-flash-latest").split(",")


KOTA = os.path.join(ROOT, "qb", "_kota.json")   # günlük kotası biten model → yeniden deneme zamanı (kota 08:00 UTC'de sıfırlanır)


def kota_bitti(model):
    try: return json.load(open(KOTA)).get(model, 0) > time.time()
    except Exception: return False


def kota_isaretle(model):
    import datetime as dt
    now = dt.datetime.now(dt.timezone.utc)
    r = now.replace(hour=8, minute=0, second=0, microsecond=0)
    if r <= now: r += dt.timedelta(days=1)
    try: k = json.load(open(KOTA))
    except Exception: k = {}
    k[model] = r.timestamp()
    json.dump(k, open(KOTA, "w"))


DUSUN = "low"   # gemini-3 düşünme düzeyi (sik_aciklama "medium" kullanır)
MESGUL = {}   # 503 veren model → bu saate kadar atlanır (aynı modelde 20-40 s beklemek yerine sıradakine geç)


def call_gemini(prompt: str, retries: int = 2) -> str:
    """Yazar modeli; 503'te hemen sıradaki modele geçer (5 dk atlar), 429'da kısa bekler.
    maxOutputTokens 32768 + gemini-3'te thinkingLevel=low: 8192 sınırında düşünme tokenleri yanıtı kesiyordu (15.12)."""
    last = None
    for tur in range(4):
        adaylar = [m for m in WRITERS if not kota_bitti(m)]
        if not adaylar: break
        for model in [m for m in adaylar if MESGUL.get(m, 0) <= time.time()] or adaylar:   # hepsi meşgulse yine dene
            gc = {"temperature": 0.7, "maxOutputTokens": 32768}
            if model.startswith("gemini-3"): gc["thinkingConfig"] = {"thinkingLevel": DUSUN}
            body = json.dumps({"contents": [{"parts": [{"text": prompt}]}], "generationConfig": gc}).encode()
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={API_KEY}"
            for attempt in range(retries):
                try:
                    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
                    with urllib.request.urlopen(req, timeout=300) as resp:
                        d = json.loads(resp.read())
                    return "".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"] if not p.get("thought"))
                except Exception as e:
                    last = e; es = str(e)
                    try: es += e.read().decode(errors="ignore")[:3000]
                    except Exception: pass
                    if "PerDay" in es: kota_isaretle(model); break
                    if "503" in es: MESGUL[model] = time.time() + 300; break
                    if "404" in es or "400" in es: break
                    time.sleep(15 * (attempt + 1) if "429" in es else 5)
            print(f"  ↪ {model} yanıt vermedi ({str(last)[:40]}), sıradaki model", file=sys.stderr)
        time.sleep(20)
    raise RuntimeError(f"Gemini API hatası: {last}")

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

def arel_ornek(deck: str, n: int = 6) -> str:
    """Aynı dersin gerçek Arel sınav soruları (önce aynı deste): tarz örneği — kullanıcı 15.12: "ona benzer sorular hazırla"."""
    import glob as _g
    pfx = deck.split("_")[0] + "_"; qs = []
    for f in _g.glob(os.path.join(ROOT, "qb", "proto", pfx + "*.json")):
        try: qs += [q for q in json.load(open(f, encoding="utf-8")) if str(q.get("src", "")).startswith("Arel")]
        except Exception: pass
    same = [q for q in qs if q.get("deck") == deck]; rest = [q for q in qs if q.get("deck") != deck]
    random.shuffle(same); random.shuffle(rest)
    return "\n\n".join(f"ÖRNEK ({q['src']}): {q['stem']}\n" + "\n".join(f"{'ABCDE'[i]}) {re.sub(r'^[A-E][).]\s*', '', str(o))}" for i, o in enumerate(q["o"][:5]))
                       for q in (same + rest)[:n])


def gen_batch(deck: str, pages: dict, sec: str, batch_size: int,
              done_stems: set, page_range: list[int] | None = None) -> list:
    # Kullanılacak sayfalar
    use_pages = page_range or list(pages.keys())
    random.shuffle(use_pages)
    # Büyük slaytlarda prompt küçük olsun; her sayfayı 600 karakterle kırp
    sample_pages = use_pages[:min(10, len(use_pages))]

    content = "\n\n".join(
        f"=== SLAYT SAYFASI {p} ===\n{pages[p][:600]}"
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

GERÇEK AREL SINAV SORULARI (bu dersten) — TARZ ÖRNEĞİ (aynı tarzda yaz, kopyalama):
{arel_ornek(deck)}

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
    if result:
        import dogrula
        cache = dogrula.load_cache()
        n0 = len(result)
        result = dogrula.verify(result, deck, pages, cache, log=lambda s: print(s, file=sys.stderr))
        dogrula.save_cache(cache)
        print(f"  🔎 ters kontrol: {len(result)}/{n0} geçti", file=sys.stderr)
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
    _all_files = (glob.glob(os.path.join(ROOT,"qb","proto",f"{deck}_part*.json")) +
                  glob.glob(os.path.join(ROOT,"qb","proto",f"{deck}_bank*.json")))
    total_full = sum(1 for f in _all_files
                     for q in json.load(open(f,encoding="utf-8")) if q.get("sec","full") != "practice")
    total_prac = sum(1 for f in _all_files
                     for q in json.load(open(f,encoding="utf-8")) if q.get("sec") == "practice")

    need_full = max(0, args.full - total_full)
    need_prac = max(0, args.practice - total_prac)
    print(f"   Mevcut: {total_full}F + {total_prac}P → Hedef: +{need_full}F +{need_prac}P")

    # Sayfa grupları: her batch farklı sayfa grubunu kullanır
    all_page_keys = list(pages.keys())
    group_size = 10
    page_groups = [all_page_keys[i:i+group_size] for i in range(0, len(all_page_keys), group_size)]
    group_idx = 0
    empty_streak = 0

    # Full sorular
    batch_qs = []
    while need_full > 0:
        n = min(args.batch, need_full)
        pg = page_groups[group_idx % len(page_groups)] if page_groups else None
        group_idx += 1
        print(f"   🔄 Full batch {n} soru (sayfa grubu {group_idx}/{len(page_groups)})...")
        new_qs = gen_batch(deck, pages, "full", n, done_full, pg)
        batch_qs.extend(new_qs)
        need_full -= len(new_qs)
        if len(batch_qs) >= args.batch:
            save_part(batch_qs[:args.batch], deck, part_no)
            batch_qs = batch_qs[args.batch:]
            part_no += 1
        if not new_qs:
            empty_streak += 1
            if empty_streak >= len(page_groups) or empty_streak >= 3:
                print("  ⚠️  Tüm sayfa grupları denendi, duruyorum")
                break
        else:
            empty_streak = 0
        time.sleep(1)
    if batch_qs:
        save_part(batch_qs, deck, part_no)
        part_no += 1

    # Practice sorular
    group_idx = 0; empty_streak = 0
    batch_qs = []
    while need_prac > 0:
        n = min(args.batch, need_prac)
        pg = page_groups[group_idx % len(page_groups)] if page_groups else None
        group_idx += 1
        print(f"   🔄 Practice batch {n} soru (sayfa grubu {group_idx}/{len(page_groups)})...")
        new_qs = gen_batch(deck, pages, "practice", n, done_prac, pg)
        batch_qs.extend(new_qs)
        need_prac -= len(new_qs)
        if len(batch_qs) >= args.batch:
            save_part(batch_qs[:args.batch], deck, part_no)
            batch_qs = batch_qs[args.batch:]
            part_no += 1
        if not new_qs:
            empty_streak += 1
            if empty_streak >= len(page_groups) or empty_streak >= 3:
                print("  ⚠️  Tüm sayfa grupları denendi, duruyorum")
                break
        else:
            empty_streak = 0
        time.sleep(1)
    if batch_qs:
        save_part(batch_qs, deck, part_no)

    print(f"\n✅ {deck} tamamlandı.")
    print(f"   PDF: python3 -I bin/proto.py {deck}")

if __name__ == "__main__":
    main()
