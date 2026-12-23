#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Açıklama yenileme (kullanıcı 15.12: "Böyle açıklama mı olur... sorunun şeyi yokken... adam gibi açıklama yap").
Açıklamalı (full) her soruda:
  1) SS yeri: destenin TÜM cümlelerinden doğru şık/kök/açıklama terimleriyle aday cümleler → model cevabın geçtiği
     cümleyi seçer → p/hl (eski hl çoğu zaman kökteki kelimeye takılıp alakasız satırı gösteriyordu).
  2) why: doğru cevabın gerekçesi (olumsuz kökte doğru şıktaki ifadenin neden yanlış olduğu + doğrusu), 2-3 cümle.
  3) x: her yanlış şık; 4) trap; 5) akilda: konuyu toparlayan uzun tekrar notu (slayt satırının kopyası DEĞİL).
Kök/şık/cevap DEĞİŞMEZ (kapı kaydı etkilenmez). Fakülte (Arel) sorularına dokunulmaz (elle yazıldı).
Kullanım: python3 -I bin/aciklama.py [deste...] [--limit N] [--sure DK] [--is N] [--kuru] [--yeniden]"""
import os, sys, json, glob, re, time, argparse, math, urllib.request, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gensoru as G
import dogrula as D
import slss
from onar import sozluk
from sik_aciklama import slayta_dayali, anahtar

SURUM = 1
ROOT = G.ROOT
PUA = re.compile(r"[-□▪►▶◦●■➢✓•]\s*")
YASAK = re.compile(r"slayt\w*\b.{0,70}?(belirtil|gecer|gecmekte|yer al|ifade edil|vurgulan|verilmis|bildiril|anlatil)|"
                   r"literatur|kaynaklarda|bu ifade dogrudur\.?$|bilgisi dogrudur|sorunun koku|koku olumsuz|dogru sik|"
                   r"iddia eden|bu soruda|ingilizce|\bthe\b|\bis\b")
NEG = re.compile(r"degil|yanlis|yoktur|olamaz|beklenmez|disinda|haric|bulunmaz|gorulmez|icermez|olmaz|gecmez")

PROMPT = """Sen TUS soru kitabı editörüsün. Her sorunun DOĞRU cevabı verilmiştir; kökü, şıkları, cevabı DEĞİŞTİRME.
Öğrenci bu açıklamayı okuyunca konuyu öğrenmeli. Bilgiyi verilen SLAYT METNİNDEN ve ADAY CÜMLELERDEN al; slaytta yoksa yalnız
ders kitabı düzeyinde kesin temel bilgi kullan. Uydurma sayı/terim/isim YOK. Dil: akıcı, doğru Türkçe.

Her soru için:
- "kanit": cevabın DOĞRUDAN geçtiği aday cümlenin kodu (K1, K2...). Doğru şıkkın doğru olduğunu (olumsuz kökte: doğru şıktaki
  ifadenin YANLIŞ olduğunu) gösteren cümle olmalı. Yalnız konu başlığını ya da kökteki kelimeleri taşıyıp cevabı söylemeyen
  cümleyi SEÇME. Hiçbir aday cevabı söylemiyorsa "yok".
- "why": 2-3 cümle (35-75 kelime). İlk cümle doğrudan bilgiyle başlasın ("sorunun kökü / doğru şık / bu soruda" gibi
  üst anlatım YOK) ve doğru cevabın NEDEN doğru olduğunu açıkça söylesin. Olumsuz kökte
  (değildir/yanlıştır/yoktur/görülmez/beklenmez) doğru şıktaki ifadenin neden yanlış olduğunu ve DOĞRUSUNU yaz
  (ör. "Aktin polimerizasyonu geni benekli ateş grubunda VARDIR; bu grup konak aktinlerini polimerize ederek hücreden çıkar.
  Bu gen tifüs grubunda yoktur."). Sonraki cümle mekanizma/bağlam/karşılaştırma versin. Anahtar terimleri **kalın** yaz.
- "x": her YANLIŞ şık için 1 cümle (12-30 kelime): o şıktaki bilginin doğrusu ve neden cevap olmadığı; olumsuz kökte yanlış
  şıklar DOĞRU ifadelerdir, neden doğru olduğunu söyle. Her cümle o şıkka özgü olsun, tekrar etme.
- "trap": 1 cümle (10-30 kelime): öğrenciyi yanlış şıkka çeken karışıklık (benzer grup/sayı/terim) ve ayırt edici nokta.
- "akilda": 3-4 cümle (45-90 kelime): sınav öncesi tekrar notu; sorunun konusunu bütün olarak toparlayan karşılaştırmalı
  özet/liste (ör. "Benekli ateş grubu (R. rickettsii, R. akari): aktin polimerizasyonu VAR → hücreden hücreye yayılır. Tifüs
  grubu (R. prowazekii, R. typhi): gen YOK → hücre ölünce salınır, dışarıda kararsızdır."). Tek slayt cümlesini aynen kopyalama.
- "sorun": verilen doğru cevap slayta göre yanlış ya da birden çok şık doğruysa kısa gerekçe; sorun yoksa "".
YASAK: "slaytta belirtilmiştir / slaytta geçer / literatürde / bu ifade doğrudur" gibi boş kalıplar; antibiyotik ve tedavi bilgisi.
SADECE JSON dizi döndür, başka metin yazma:
[{{"id":1,"kanit":"K2","why":"...","x":{{"A":"...","B":"...","D":"...","E":"..."}},"trap":"...","akilda":"...","sorun":""}}]
(doğru şıkkın harfi x'te OLMASIN)

SLAYT METNİ:
{ctx}

SORULAR:
{qs}"""


HPROMPT = """Sen titiz bir TUS editörüsün. Her soru için yazılmış açıklamaları SLAYT METNİ ile karşılaştır.
Yanlış bilgi içeren alanları listele: slaytla çelişen, tıbben yanlış olan ya da verilen doğru cevapla çelişen ifade
(ör. slayt "sitoplazma ve çekirdekte çoğalır" derken açıklama "çekirdekte çoğalmaz" diyorsa). Alan adları: "why", "trap",
"akilda", "x.A", "x.B", "x.C", "x.D", "x.E". Üslup, eksiklik ya da slaytta geçmeyen ama doğru bilgi hata DEĞİLDİR; yalnız
yanlış bilgiyi işaretle. Hatası olmayan soruda "hatali": [] yaz.
SADECE JSON dizi döndür: [{{"id":1,"hatali":["x.C"],"neden":"kısa"}}]

SLAYT METNİ:
{ctx}

SORULAR VE AÇIKLAMALAR:
{qs}"""


def temiz(s): return re.sub(r"\s+", " ", PUA.sub("", str(s or ""))).strip()


def cumleler(deck):
    """destedeki tüm cümleler: [(sayfa, metin, kök kümesi)] — SS motoruyla aynı bölütleme (hl birebir eşleşsin)."""
    out = []
    for i, (pw, ph, ws) in enumerate(slss.words(deck), 1):
        for s in slss._sentences(ws):
            t = temiz(" ".join(w["text"] for w in s if w["text"].strip() not in slss.BUL + ("-", "–")))
            if len(t) >= 12 and len(slss._tk(t)) >= 2: out.append((i, t, slss._tk(t)))
    return out


def idf_tablo(C):
    df = {}
    for _, _, T in C:
        for t in T: df[t] = df.get(t, 0) + 1
    n = len(C) or 1
    return {t: math.log((n + 1) / (c + 0.5)) for t, c in df.items()}


def adaylar(q, C, idf, k=7):
    ai = "ABCDE".index(q["a"]); corr = q["o"][ai]
    ka, ks, kw = slss._tk(corr), slss._tk(q["stem"]), slss._tk(re.sub(r"\*", "", q.get("why", "")))
    def puan(T):
        sc = 0.0
        for toks, w in ((ka, 3.0), (kw, 1.2), (ks, 1.0)):
            for t in toks:
                if t in T: sc += w * idf.get(t, 1.0)
        return sc / (1 + 0.015 * len(T))
    sira = sorted(range(len(C)), key=lambda i: -puan(C[i][2]))
    sec = [i for i in sira[:k] if puan(C[i][2]) > 0]
    # mevcut hl'nin cümlesi de aday olsun (modeli yönlendirmeden)
    hl = temiz(q.get("hl", "")); p = int(q.get("p") or 0)
    if hl and p:
        th = slss._tk(hl)
        cur = [i for i in range(len(C)) if C[i][0] == p and th and len(th & C[i][2]) >= 0.6 * len(th)]
        for i in cur[:1]:
            if i not in sec: sec.append(i)
    sec.sort(key=lambda i: (C[i][0], i))
    return sec


def paketle(isler, pages, C, maxq=5, maxc=11000):
    """aynı desteden ≤5 soruluk paket; bağlam = adayların sayfaları (sayfa sırasıyla)"""
    out, cur, pg = [], [], []
    def ctx(ps): return "\n".join(f"[s.{k}] {temiz(pages.get(k, ''))[:1800]}" for k in sorted(set(ps)) if k in pages)
    for q, fn, ad in isler:
        sp = [C[i][0] for i in ad[:3]] + ([int(q.get("p"))] if int(q.get("p") or 0) else [])
        if cur and (len(cur) >= maxq or len(ctx(pg + sp)) > maxc):
            out.append((ctx(pg)[:maxc], cur)); cur, pg = [], []
        cur.append((q, fn, ad)); pg += sp
    if cur: out.append((ctx(pg)[:maxc], cur))
    return out


def soru_metni(j, q, ad, C):
    s = f"### SORU {j}\nKÖK: {q['stem']}\n" + "\n".join(f"{'ABCDE'[k]}) {D.opt(t)}" for k, t in enumerate(q["o"]))
    s += f"\nDOĞRU: {q['a']}\nADAY CÜMLELER:\n" + "\n".join(f"K{m} [s.{C[i][0]}] {C[i][1][:400]}" for m, i in enumerate(ad, 1))
    return s


DUSUN = "medium"
def cagir(prompt, sira):
    last = None
    for tur in range(3):
        ad = [m for m in sira if not G.kota_bitti(m)]
        if not ad: raise RuntimeError("kota bitti")
        for model in [m for m in ad if G.MESGUL.get(m, 0) <= time.time()] or ad:
            gc = {"temperature": 0.4, "maxOutputTokens": 32768}
            if model.startswith("gemini-3"): gc["thinkingConfig"] = {"thinkingLevel": DUSUN}
            body = json.dumps({"contents": [{"parts": [{"text": prompt}]}], "generationConfig": gc}).encode()
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={G.API_KEY}"
            try:
                req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=240) as r: d = json.loads(r.read())
                return model, "".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"] if not p.get("thought"))
            except Exception as e:
                last = e; es = str(e)
                try: es += e.read().decode(errors="ignore")[:2000]
                except Exception: pass
                if "PerDay" in es: G.kota_isaretle(model)
                elif "503" in es or "500" in es: G.MESGUL[model] = time.time() + 120
                elif "429" in es: G.MESGUL[model] = time.time() + 40
        time.sleep(8)
    raise RuntimeError(f"API: {str(last)[:80]}")


def ayikla(r):
    s = re.sub(r"```(?:json)?", "", r or "")
    try:
        v = json.loads(s[s.find("["): s.rfind("]") + 1])
        if isinstance(v, list): return v
    except Exception: pass
    try:
        v = json.loads(G.repair_json(s[s.find("["): s.rfind("]") + 1]))
        if isinstance(v, list): return v
    except Exception: pass
    return []


def metin_ok(v, voc, lo, hi, deck):
    v = temiz(v)
    if not lo <= len(v) <= hi: return None
    f = D.fold(v)
    if YASAK.search(f): return None
    if deck.startswith("mb_") and D.KONU_DISI["mb_"].search(f): return None
    if not slayta_dayali(re.sub(r"\*", "", v), voc): return None
    return v


ROMA = {"iii", "yalni"}
def ka_(q): return {t for t in slss._tk(q["o"]["ABCDE".index(q["a"])]) if t not in ROMA}


def degerlendir(q, r, ad, C, voc, deck):
    """modelin yanıtı → güncellenecek alanlar (geçmeyen alan eskisi gibi kalır) + not"""
    yeni, notlar = {}, []
    ka = ka_(q)
    why = metin_ok(r.get("why"), voc, 90, 700, deck)
    if why and (not ka or slss._hit(ka, slss._tk(why)) >= 1): yeni["why"] = why
    else: notlar.append("why")
    # kanıt cümlesi → SS yeri
    k = str(r.get("kanit", "")).strip().upper()
    m = re.fullmatch(r"K(\d+)", k)
    if m and 1 <= int(m.group(1)) <= len(ad):
        p, t, T = C[ad[int(m.group(1)) - 1]]
        ref = ka | slss._tk(re.sub(r"\*", "", str(r.get("why") or q.get("why", ""))))
        kah = max((slss._hit(ka, C[i][2]) for i in ad), default=0) if ka else 0
        # cevabın terimi adaylardan birinde geçiyorsa seçilen cümlede de geçmeli (konu başlığına takılma)
        if slss._hit(T, ref) >= 2 and (not kah or slss._hit(ka, T) >= 1):
            yeni["p"], yeni["hl"] = p, t
        else: notlar.append("kanit_zayif")
    else: notlar.append("kanit_yok")
    hl = yeni.get("hl", q.get("hl", ""))
    ak = metin_ok(r.get("akilda"), voc, 75, 800, deck)
    if ak and len(slss._tk(ak) - slss._tk(hl)) >= 4: yeni["akilda"] = ak
    else: notlar.append("akilda")
    tr = metin_ok(r.get("trap"), voc, 30, 350, deck)
    if tr: yeni["trap"] = re.sub(r"^\s*Tuzak:\s*", "", tr)
    x = r.get("x") if isinstance(r.get("x"), dict) else {}
    xx, say = {}, {}
    for v in x.values(): v = temiz(v); say[v] = say.get(v, 0) + 1
    for L, v in x.items():
        L = str(L).strip()[:1].upper(); v = metin_ok(v, voc, 40, 400, deck)
        if L in "ABCDE" and L != q["a"] and v and say.get(v, 0) <= 1 and "ABCDE".index(L) < len(q["o"]): xx[L] = v
    if len(xx) == 4: yeni["x"] = xx
    elif xx or r.get("_dus"):   # eksik/eskiyi tamamla
        eski = {L: v for L, v in (q.get("x") or {}).items() if len(str(v)) >= 25 and L not in (r.get("_dus") or [])}
        yeni["x"] = {**xx, **{L: v for L, v in eski.items() if L not in xx}}
        notlar.append("x_kismi")
    else: notlar.append("x")
    if str(r.get("sorun", "")).strip(): notlar.append("SORUN: " + temiz(r["sorun"])[:300])
    return yeni, notlar


def hakem_metni(part, res):
    out = []
    for r in res:
        q = part[int(r["id"]) - 1][0]
        x = r.get("x") if isinstance(r.get("x"), dict) else {}
        out.append(f"### SORU {r['id']}\nKÖK: {q['stem']}\n" + "\n".join(f"{'ABCDE'[k]}) {D.opt(t)}" for k, t in enumerate(q["o"]))
                   + f"\nDOĞRU: {q['a']}\nwhy: {r.get('why')}\ntrap: {r.get('trap')}\nakilda: {r.get('akilda')}\n"
                   + "\n".join(f"x.{L}: {v}" for L, v in x.items()))
    return "\n\n".join(out)


KILIT = threading.Lock()
def yaz(sonuc, kuru):
    """.kilit_json altında dosyayı yeniden oku, yalnız bu alanları güncelle (banka/şık işleriyle çakışmaz)"""
    if kuru or not sonuc: return
    import fcntl
    with KILIT, open(os.path.join(ROOT, ".kilit_json"), "a") as k:
        fcntl.flock(k, fcntl.LOCK_EX)
        for fn, ek in sonuc.items():
            qs = json.load(open(fn, encoding="utf-8"))
            for q in qs:
                u = ek.get(anahtar(q))
                if u: q.update(u)
            tmp = fn + ".tmp"; json.dump(qs, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=2); os.replace(tmp, fn)


def main():
    from concurrent.futures import ThreadPoolExecutor, as_completed
    ap = argparse.ArgumentParser()
    ap.add_argument("desteler", nargs="*")
    ap.add_argument("--limit", type=int, default=99999)
    ap.add_argument("--sure", type=int, default=100)
    ap.add_argument("--is", type=int, default=6, dest="isci")
    ap.add_argument("--kuru", action="store_true")
    ap.add_argument("--yeniden", action="store_true", help="işlenmişleri de yeniden yaz")
    a = ap.parse_args(); bit = time.time() + 60 * a.sure
    # 15.12 denemesi: en iyi açıklamayı 3.1-flash-lite-preview yazdı; ilk YAZ model sırayla yazar, gerisi yedek
    modeller = os.environ.get("YAZARLAR", "gemini-3.1-flash-lite-preview,gemini-3.1-flash-lite,gemini-flash-lite-latest,"
                              "gemini-3.5-flash-lite").split(",")
    hakemler = os.environ.get("HAKEMLER", "gemini-flash-lite-latest,gemini-3.5-flash-lite,gemini-3.1-flash-lite").split(",")
    YAZ = int(os.environ.get("YAZ", "2"))
    desteler = a.desteler or sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(ROOT, "slides", "*.pdf")))
    hepsi = {}
    for fn in sorted(glob.glob(os.path.join(ROOT, "qb", "proto", "*.json"))):
        for q in json.load(open(fn, encoding="utf-8")): hepsi.setdefault(q.get("deck"), []).append((fn, q))
    paketler, voc, Cs, budget = [], {}, {}, a.limit
    for deck in desteler:
        if not os.path.exists(os.path.join(slss.SLIDES, deck + ".pdf")): continue
        aday = [(fn, q) for fn, q in hepsi.get(deck, []) if q.get("sec") == "full" and len(q.get("o", [])) == 5
                and q.get("a") in list("ABCDE") and not str(q.get("src", "")).startswith("Arel")
                and (a.yeniden or int(q.get("av", 0)) < SURUM)]
        aday = aday[:budget]; budget -= len(aday)
        if not aday: continue
        C = cumleler(deck); idf = idf_tablo(C); Cs[deck] = C
        pages = G.slide_text(deck); voc[deck] = sozluk(pages)
        isler = sorted(((q, fn, adaylar(q, C, idf)) for fn, q in aday), key=lambda t: int(t[0].get("p") or 0))
        for ctx, part in paketle(isler, pages, C): paketler.append((deck, ctx, part))
        if budget <= 0: break
    print(f"{len(paketler)} çağrı, {sum(len(p) for _, _, p in paketler)} soru", flush=True)
    T = OK = n = 0; sonuc = {}; rapor = []; ist = {}
    def is_(i, pk):
        if time.time() > bit: return None
        deck, ctx, part = pk
        qs = "\n\n".join(soru_metni(j, q, ad, Cs[deck]) for j, (q, fn, ad) in enumerate(part, 1))
        sira = modeller[i % YAZ:YAZ] + modeller[:i % YAZ] + modeller[YAZ:]
        model, txt = cagir(PROMPT.format(ctx=ctx, qs=qs), sira)
        res = [r for r in ayikla(txt) if isinstance(r, dict) and str(r.get("id", "")).isdigit() and 1 <= int(r["id"]) <= len(part)]
        if not res: return model, [], None
        # ikinci model hakem: slaytla çelişen alanları işaretler (işaretli alan yazılmaz)
        hk = [m for m in hakemler if m != model] + [model]
        try:
            _, ht = cagir(HPROMPT.format(ctx=ctx, qs=hakem_metni(part, res)), hk)
            hres = {int(h["id"]): h for h in ayikla(ht) if isinstance(h, dict) and str(h.get("id", "")).isdigit()}
        except Exception:
            hres = None
        return model, res, hres
    with ThreadPoolExecutor(a.isci) as ex:
        fut = {ex.submit(is_, i, pk): pk for i, pk in enumerate(paketler)}
        for f in as_completed(fut):
            deck, ctx, part = fut[f]
            try: res = f.result()
            except Exception as e: print(f"  ⚠️ {deck}: {str(e)[:90]}", flush=True); continue
            if res is None: continue
            model, res, hres = res
            if hres is None: print(f"  ⚠️ {deck}: hakem yanıt vermedi, paket sonraya", flush=True); continue
            T += len(part)
            for r in res:
                j = int(r["id"]); q, fn, ad = part[j - 1]
                h = hres.get(j, {}); bad = {str(b).strip() for b in (h.get("hatali") or []) if isinstance(b, str)}
                if bad:
                    for b in bad:
                        if b in ("why", "trap", "akilda"): r[b] = None
                        elif b.startswith("x.") and isinstance(r.get("x"), dict): r["x"].pop(b[2:3], None); r.setdefault("_dus", []).append(b[2:3])
                    rapor.append({"deck": deck, "stem": q["stem"], "a": q["a"], "hakem": sorted(bad), "neden": str(h.get("neden", ""))[:300]})
                    ist["hakem_" + ("why" if "why" in bad else "diger")] = ist.get("hakem_" + ("why" if "why" in bad else "diger"), 0) + 1
                yeni, notlar = degerlendir(q, r, ad, Cs[deck], voc[deck], deck)
                for nn in notlar: ist[nn.split(":")[0]] = ist.get(nn.split(":")[0], 0) + 1
                if notlar: rapor.append({"deck": deck, "stem": q["stem"], "a": q["a"], "not": notlar, "model": model})
                if "why" in yeni and "akilda" in yeni: yeni["av"] = SURUM; OK += 1
                if yeni: sonuc.setdefault(fn, {})[anahtar(q)] = yeni   # kısmi (ör. yalnız SS yeri) de yazılır; av yoksa sonra yeniden denenir
                if a.kuru and yeni and OK <= 6:
                        print(json.dumps({"stem": q["stem"], "o": q["o"], "a": q["a"], "eski_hl": q.get("hl"), "eski_p": q.get("p")} | yeni,
                                         ensure_ascii=False, indent=1)[:2500], flush=True)
            if (n := n + 1) % 20 == 0:
                yaz(sonuc, a.kuru); sonuc = {}
                print(f"  {n}/{len(paketler)} çağrı, {OK}/{T} soru yenilendi", flush=True)
    yaz(sonuc, a.kuru)
    rp = os.path.join(ROOT, "qb", "_aciklama_rapor.json")
    try: eski = json.load(open(rp, encoding="utf-8"))
    except Exception: eski = []
    if not a.kuru: json.dump(eski + rapor, open(rp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"AÇIKLAMA: {T} soru işlendi, {OK} yenilendi; notlar: {ist}")


if __name__ == "__main__":
    main()
