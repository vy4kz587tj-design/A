#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ters mühendislik kapısı (katı): her soru 1) kesin kurallardan (hl slaytta mı, sayı slaytta mı, hepsi/hiçbiri
şıkkı yok mu), 2) cevabı görmeyen İKİ bağımsız hakemden (Gemini flash-lite, sonra Gemma) geçer. İkisi de
anahtarla aynı tek cevabı slayttan bulamazsa, doğru şık slaytla teyit edilemezse ya da çift cevap şüphesi
varsa soru elenir. Şüpheli = elenir.
Kullanım: python3 -I bin/dogrula.py <deste|dosya.json> ... [--limit N] [--red]
  --red : elenen soruları (üretilmiş, banka, çıkmış hepsi) qb/_red/<deste>.json'a taşır"""
import os, sys, json, glob, re, time, hashlib, unicodedata, argparse, threading
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gensoru as G
import slss

ROOT = G.ROOT
CACHE = os.path.join(ROOT, "qb", "_dogrulama.json")
HAKEM1 = os.environ.get("HAKEM1", "gemini-flash-lite-latest,gemini-3.1-flash-lite").split(",")
HAKEM2 = os.environ.get("HAKEM2", "gemini-3-flash-preview,gemini-3.5-flash,gemma-4-31b-it").split(",")
RPM = {"gemini-flash-lite-latest": 14, "gemini-3.1-flash-lite": 14, "gemini-3-flash-preview": 9, "gemma-4-31b-it": 28}
PAR = {1: 3, 2: 3}
BATCH, SURUM = 10, 3
NEG = re.compile(r"değildir|yanlıştır|yoktur|beklenmez|olamaz|hariç|dışında|bulunmaz|görülmez|söylenemez|yanlış olan")
# Kurulda sorulmayan konular (kullanıcı: "mikrobiyolojide hoca antibiyotik/tedavi sormuyor; farmakoloji bu kurulda yok")
KONU_DISI = {"mb_": re.compile(
    r"antibiyo|antimikrob|antifung|antiviral|antitoksin|tedavi|profilaksi|penisilin|sefalospor|sefazolin|seftriakson|"
    r"sefotaksim|seftazidim|vankomisin|teikoplanin|metronidazol|doksisiklin|tetrasiklin|tigesiklin|makrolid|eritromisin|"
    r"azitromisin|klaritromisin|kinolon|floksasin|aminoglikozid|gentamisin|amikasin|streptomisin|karbapenem|imipenem|"
    r"meropenem|kolistin|polimiksin|klindamisin|linezolid|daptomisin|rifampi|izoniazid|kloramfenikol|trimetoprim|"
    r"sülfametoksazol|sülfonamid|kotrimoksazol|ampisilin|amoksisilin|laktam|metisilin|aztreonam|klavulan|sulbaktam|"
    r"tazobaktam|fosfomisin|nitrofurantoin|dapson|amfoterisin|flukonazol")}
KONU_NEDEN = "konu dışı: antibiyotik/tedavi (bu kurulda sorulmuyor)"
HEPSI = re.compile(r"^(yukarıdakilerin |bunların )?(hepsi|hiçbiri|tümü|hiçbirisi)( doğrudur| yanlıştır)?\.?$")
LETTER = re.compile(r"^\s*[A-E]\s*[).:\-]\s*")
_lock, _last, _dead = threading.Lock(), {}, set()


def fold(s):
    s = unicodedata.normalize("NFC", str(s)).replace("İ", "i").replace("I", "ı").lower()
    return re.sub(r"\s+", " ", s).strip()


def opt(t):
    return LETTER.sub("", str(t)).strip()


def qkey(q):
    return hashlib.sha1(json.dumps([q.get("deck"), q.get("stem"), q.get("o"), q.get("a")],
                                   ensure_ascii=False).encode()).hexdigest()[:16]


def uzun_ipucu(q):
    L = [len(opt(x)) for x in q["o"]]; ai = "ABCDE".index(q["a"])
    return L[ai] >= 25 and L[ai] == max(L) and L[ai] > 1.5 * (sum(L) - L[ai]) / 4


def konu_disi(q, deck=None):
    if fakulte(q): return False  # fakülte çıkmışı: kullanıcı hepsini istedi
    """Kök ya da doğru şık konu dışıysa (olumsuz kökte tüm şıklar doğru bilgi taşıdığından hepsine bakılır)."""
    d = str(deck or q.get("deck", ""))
    o, a, stem = [str(t) for t in q.get("o", [])], q.get("a"), str(q.get("stem", ""))
    parts = o if NEG.search(fold(stem)) or a not in list("ABCDE") or len(o) != 5 else [o["ABCDE".index(a)]]
    return any(d.startswith(pre) and rx.search(fold(" ".join([stem] + parts))) for pre, rx in KONU_DISI.items())


def red_ekle(deck, items):
    os.makedirs(os.path.join(ROOT, "qb", "_red"), exist_ok=True)
    rf = os.path.join(ROOT, "qb", "_red", f"{deck}.json")
    old = json.load(open(rf, encoding="utf-8")) if os.path.exists(rf) else []
    json.dump(old + items, open(rf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def det_check(q, pages):
    """Model çağırmadan kesin hatalar; hl başka sayfadaysa p'yi düzeltir."""
    err = []
    if konu_disi(q): err.append(KONU_NEDEN)
    o = q.get("o", [])
    if len(o) != 5: err.append("şık!=5")
    if q.get("a") not in list("ABCDE"): err.append("cevap harfi")
    if len({fold(opt(x)) for x in o}) != len(o): err.append("tekrarlı şık")
    if any(HEPSI.match(fold(opt(x))) for x in o): err.append("hepsi/hiçbiri şıkkı")
    if not str(q.get("hl", "")).strip(): err.append("hl yok")
    if err: return err
    try: p = int(q.get("p", 0))
    except Exception: p = 0
    try:
        sc, pg = slss.locate(q["deck"], p, q["hl"])
    except Exception as e:
        return [f"slayt okunamadı: {str(e)[:40]}"]
    if sc < 0.6: return [f"hl slaytta bulunamadı ({sc:.2f})"]
    if pg != p: q["p"] = p = pg
    if p not in pages: return ["sayfa metni yok"]
    ctx = fold("\n".join(pages.get(i, "") for i in (p - 1, p, p + 1)))
    for n in re.findall(r"\d+(?:[.,]\d+)?", opt(o["ABCDE".index(q["a"])])):
        if not any(v in ctx for v in {n, n.replace(",", "."), n.replace(".", ",")}):
            err.append(f"doğru şıktaki sayı slaytta yok: {n}")
    return err


def _pace(model):
    gap = 60.0 / RPM.get(model, 10)
    with _lock:
        t = max(time.time(), _last.get(model, 0) + gap)
        _last[model] = t
    time.sleep(max(0.0, t - time.time()))


def call(model, prompt):
    if model in _dead or G.kota_bitti(model): raise RuntimeError("günlük kota bitti")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={G.API_KEY}"
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}],
                       "generationConfig": {"temperature": 0, "maxOutputTokens": 12000}}).encode()
    for att in range(3):
        _pace(model)
        try:
            req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=240) as r:
                d = json.loads(r.read())
            return "".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"] if not p.get("thought"))
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "ignore")[:600]
            if e.code == 429 and "PerDay" in msg:
                _dead.add(model); G.kota_isaretle(model); raise RuntimeError("günlük kota bitti")
            if e.code in (400, 401, 403, 404): raise RuntimeError(f"HTTP {e.code}")
            time.sleep(20 * (att + 1) if e.code in (429, 503) else 5)
        except Exception:
            time.sleep(5)
    raise RuntimeError("model yanıt vermedi")


PROMPT = """Sen TUS sınav denetçisisin. Cevap anahtarını BİLMİYORSUN. Ana bilgi kaynağın aşağıdaki SLAYT METNİ.
Her soru için alanlar:
- "cevap": slayta göre doğru şıkkın harfi (kök olumsuzsa -değildir/yanlıştır vb.- istenen şık)
- "siklar": A-E sırasıyla 5 harf; şık ifadesi slayta göre doğruysa D, slayta göre yanlışsa Y, slayttan anlaşılamıyorsa ?
- "cevaplanabilir": soru yalnız bu slayt metniyle TEK ve kesin cevaplanabiliyorsa true
- "tek_dogru": kendi tıp bilgine göre de yalnız TEK şık savunulabiliyorsa (çift cevap/tartışma yoksa) true
- "kanit": doğru cevabı gösteren cümleyi SLAYT METNİNDEN BİREBİR kopyala (en fazla 25 kelime)
- "not": en fazla 12 kelime
SADECE JSON dizi ver: [{{"id":1,"cevap":"C","siklar":"YYDYY","cevaplanabilir":true,"tek_dogru":true,"kanit":"...","not":"..."}}]

SLAYT METNİ:
{ctx}

SORULAR:
{qs}"""


def _tok(s):
    return set(re.findall(r"\w{3,}", fold(s)))


def judge(q, r, ctx=""):
    if not r: return "yanıt yok"
    if r.get("cevaplanabilir") is not True: return "slayttan tek/kesin cevaplanamıyor: " + str(r.get("not", ""))
    if r.get("tek_dogru") is not True: return "çift cevap şüphesi: " + str(r.get("not", ""))
    c = str(r.get("cevap", "")).strip().upper()[:1]
    if c != q["a"]: return f"kör çözüm {c}, anahtar {q['a']}: {r.get('not', '')}"
    s = str(r.get("siklar", "")).upper().replace(" ", "")
    if len(s) == 5:
        neg = bool(NEG.search(fold(q["stem"])))
        hedef = "Y" if neg else "D"
        i = "ABCDE".index(q["a"])
        if s[i] != hedef: return f"~hakem çelişkili: doğru şık slaytla teyit edilemedi ({s})"
        if s.count(hedef) > 1: return f"~hakem çelişkili: birden fazla olası doğru şık ({s})"
        if neg and "?" in s: return f"olumsuz kökte slaytta olmayan şık ({s})"
    k = _tok(r.get("kanit", ""))
    if ctx and (len(k) < 2 or len(k & _tok(ctx)) / len(k) < 0.85):
        return "kanıt alıntısı slaytta yok: " + str(r.get("kanit", ""))[:60]
    return ""


def _chunks(qs, pages):
    """Yakın sayfaları birleştirip çağrı sayısını azaltır."""
    by = {}
    for q in qs: by.setdefault(int(q["p"]) // 3, []).append(q)
    out = []
    for _, grp in sorted(by.items()):
        for i in range(0, len(grp), BATCH):
            part = grp[i:i + BATCH]
            ps = sorted({int(q["p"]) for q in part})
            rng = range(ps[0] - 1, ps[-1] + 2)
            ctx = "\n".join(f"[s.{k}] {pages[k]}" for k in rng if k in pages)[:7000]
            out.append((ctx, part))
    return out


def _ask(models, ctx, part, log):
    qtxt = "\n\n".join(f"{j}. {q['stem']}\n" + "\n".join(f"{L}) {opt(t)}" for L, t in zip("ABCDE", q["o"]))
                       for j, q in enumerate(part, 1))
    res = None
    for model in models:
        if model in _dead or G.kota_bitti(model): continue
        try:
            res = G.parse_json_array(call(model, PROMPT.format(ctx=ctx, qs=qtxt))); break
        except Exception as e:
            log(f"  ⚠️ {model}: {str(e)[:80]}")
    if res is None: return None
    byid = {}
    for r in res:
        try: byid[int(r.get("id", 0))] = r
        except Exception: pass
    return [judge(q, byid[j], ctx) if j in byid else None for j, q in enumerate(part, 1)]


def _stage(models, qs, pages, cache, log, no):
    if not qs: return []
    chunks = _chunks(qs, pages)
    with ThreadPoolExecutor(PAR.get(no, 2)) as ex:
        res = list(ex.map(lambda c: _ask(models, c[0], c[1], log), chunks))
    passed = []
    for (_, part), verdicts in zip(chunks, res):
        if verdicts is None: continue
        for q, w in zip(part, verdicts):
            if w is None: continue
            if w and not (no == 1 and w.startswith("~")):
                cache[qkey(q)] = {"ok": False, "neden": f"{no}. hakem: {w.lstrip('~')}", "v": SURUM}
            else: passed.append(q)
    return passed


def verify(qs, deck, pages, cache, log=print):
    """Geçenleri döndürür; kararları cache'e yazar. Hakem yanıtı alınamayanlar cache'e yazılmaz (sonra denenir)."""
    ok, todo = [], []
    for q in qs:
        q.setdefault("deck", deck)
        c = cache.get(qkey(q))
        if c and c.get("v") == SURUM:
            if c["ok"]: ok.append(q)
            continue
        e = det_check(q, pages)
        if e: cache[qkey(q)] = {"ok": False, "neden": "kural: " + "; ".join(e), "v": SURUM}
        else: todo.append(q)
    p1 = _stage(HAKEM1, todo, pages, cache, log, 1)
    p2 = _stage(HAKEM2, p1, pages, cache, log, 2)
    for q in p2: cache[qkey(q)] = {"ok": True, "neden": "", "v": SURUM, "uzun": uzun_ipucu(q)}
    return ok + p2


def load_cache():
    try: return json.load(open(CACHE, encoding="utf-8"))
    except Exception: return {}


def save_cache(c):
    """Birleştirerek yaz: aynı anda çalışan başka süreçlerin (denetim, banka, onarım) kararları silinmesin."""
    import fcntl
    with open(CACHE + ".lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        try: disk = json.load(open(CACHE, encoding="utf-8"))
        except Exception: disk = {}
        for k, v in disk.items(): c.setdefault(k, v)
        tmp = CACHE + ".tmp"
        json.dump(c, open(tmp, "w", encoding="utf-8"), ensure_ascii=False)
        os.replace(tmp, CACHE)


def fakulte(q):
    """Arel fakülte çıkmışı: kullanıcı (15.12) "çıkmış soruların hepsini ekle" dedi → hiçbir kapı elemez."""
    return str(q.get("src", "")).startswith("Arel") or q.get("tag") == "fakülte"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("hedef", nargs="+")
    ap.add_argument("--limit", type=int, default=0, help="bu çalıştırmada en fazla N yeni soru denetle")
    ap.add_argument("--red", action="store_true")
    a = ap.parse_args()
    files = []
    for h in a.hedef:
        files += [h] if h.endswith(".json") else sorted(
            glob.glob(os.path.join(ROOT, "qb", "proto", f"{h}_part*.json")) +
            glob.glob(os.path.join(ROOT, "qb", "proto", f"{h}_bank*.json")))
    cache = load_cache()
    budget = a.limit or 10 ** 9
    T = P = R = 0
    seen = {}
    for fn in files:
        qs = json.load(open(fn, encoding="utf-8"))
        if not qs: continue
        deck = qs[0].get("deck") or re.sub(r"_(part|bank).*", "", os.path.basename(fn))
        dis = [q for q in qs if konu_disi(q, deck)]          # kesin kural: banka dahil her dosyadan çıkar
        if dis and a.red:
            red_ekle(deck, [dict(q, _neden=KONU_NEDEN, _kaynak=os.path.basename(fn)) for q in dis])
            qs = [q for q in qs if not konu_disi(q, deck)]
            json.dump(qs, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        if dis: print(f"✗ {os.path.basename(fn)}: {len(dis)} soru {KONU_NEDEN}{'' if a.red else ' (--red ile çıkar)'}")
        if not qs: continue
        if not os.path.exists(os.path.join(ROOT, "slides", f"{deck}.pdf")):
            print(f"– {os.path.basename(fn)}: slayt PDF yok, denetlenmedi"); continue
        orig_p = [q.get("p") for q in qs]
        ok_v = lambda q: (cache.get(qkey(q)) or {}).get("v") == SURUM
        why = lambda q: (cache.get(qkey(q)) or {"ok": True}).get("neden") if not (cache.get(qkey(q)) or {"ok": True})["ok"] else "tekrar soru (Jaccard≥0.62)"
        new = [q for q in qs if not ok_v(q)][:max(0, budget)]
        if new:
            verify(new, deck, G.slide_text(deck), cache)
            budget -= len(new)
            save_cache(cache)
        bad = [q for q in qs if ok_v(q) and not cache[qkey(q)]["ok"] and not fakulte(q)]
        kept = seen.setdefault(deck, [])
        for q in qs:
            if q in bad: continue
            t = _tok(q.get("stem", ""))
            if t and not fakulte(q) and any(len(t & u) / len(t | u) >= 0.62 for u in kept):
                bad.append(q)
            else: kept.append(t)
        T += len(qs); R += len(bad); P += sum(1 for q in qs if ok_v(q) and cache[qkey(q)]["ok"] and q not in bad)
        for q in bad:
            print(f"✗ {os.path.basename(fn)} | {why(q)[:110]} | {q['stem'][:50]}")
        # Slaytta doğrulanmayan soru, kaynağı ne olursa olsun (üretilmiş, banka, çıkmış) çıkar.
        # Sigorta: üretilmiş (_part) dosyada %50+ elenme ya da elenmelerin çoğu sistem hatasıysa dokunma.
        sistem = [q for q in bad if re.search(r"metni yok|yanıt yok|yanıt vermedi|hakem yanıtı", str(why(q)))]
        if a.red and len(qs) >= 10 and len(bad) > 0.5 * len(qs) and ("_part" in os.path.basename(fn) or len(sistem) > 0.5 * len(bad)):
            print(f"⚠️ {os.path.basename(fn)}: elenme %{100 * len(bad) // len(qs)} — sistem hatası olabilir, dosyaya dokunulmadı")
        elif a.red:
            drop = bad
            if drop:
                red_ekle(deck, [dict(q, _neden=why(q), _kaynak=os.path.basename(fn)) for q in drop])
            if drop or any(q.get("p") != o for q, o in zip(qs, orig_p)):
                ids = {id(q) for q in drop}
                json.dump([q for q in qs if id(q) not in ids], open(fn, "w", encoding="utf-8"),
                          ensure_ascii=False, indent=2)
        if budget <= 0: break
    print(f"TOPLAM {T} | geçti {P} | elendi {R} | denetlenmemiş {T - P - R}")


if __name__ == "__main__":
    main()
