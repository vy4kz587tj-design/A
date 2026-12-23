#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Şık açıklaması tamamlama (kullanıcı 15.12: "şıkların açıklaması hiçbirinde yok").
Açıklamalı (full) soruda her YANLIŞ şık için slayta dayanan 1 cümlelik "neden yanlış" yazdırır.
Kök, şıklar, cevap DEĞİŞMEZ (kapı kaydı etkilenmez). Açıklamanın içerik kelimelerinin yarısı destede geçmeli
(uydurma terim engeli); geçmeyen açıklama alınmaz. Var olan ≥25 harflik açıklamaya dokunulmaz.
Kullanım: python3 -I bin/sik_aciklama.py [deste...] [--limit N] [--sure DAKİKA] [--kuru]"""
import os, sys, json, glob, re, time, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gensoru as G
import dogrula as D
from onar import sozluk, KELIME

PROMPT = """Sen TUS soru editörüsün. Her soruda doğru cevap verilmiştir. Her soru için YALNIZ yanlış şıkların HER BİRİNE ayrı bir
açıklama yaz; öğrenci "bu şık neden yanlış?" sorusunun cevabını ve o şıktaki kavramın doğrusunu öğrenmeli:
- 1 cümle (12-28 kelime), bilgiyi doğrudan ver; "Slaytta ... belirtilmiştir / geçmez" gibi kalıp KULLANMA.
  İyi örnek: "Piyosiyanin yalnız P. aeruginosa'ya özgüdür; floresan grubun ortak pigmenti piyoverdindir."
- Her açıklama O ŞIKKA ÖZGÜ olsun: şıktaki kavramın gerçek özelliğini / ait olduğu yapıyı söyle ve doğru cevapla farkını belirt;
  aynı cümleyi iki şıkta tekrarlama.
- Sayı/ölçü şıklarında yanlış değeri doğru değerle karşılaştır; o değer slaytta başka bir yapıya aitse onu söyle
  (ör. "7-20 flajella Borrelia'ya aittir; Leptospira'da yalnız 2 flajella bulunur.").
- Bilgiyi önce SLAYT METNİNDEN al; slaytta yoksa yalnız kesin bilinen, ders kitabı düzeyinde temel bilgi kullan.
  Emin değilsen o şıkkı x'e hiç koyma. Uydurma sayı/terim YOK.
- Olumsuz kökte (değildir/yanlıştır/yoktur/görülmez) yanlış şıklar aslında DOĞRU ifadelerdir: neden doğru olduğunu söyle.
- Kökü, şıkları, cevabı değiştirme. Antibiyotik/tedavi bilgisi ekleme.
SADECE JSON dizi döndür, başka metin yazma: [{{"id":1,"x":{{"A":"...","B":"...","D":"...","E":"..."}}}}]  (doğru şıkkın harfi x'te OLMASIN)

SLAYT METNİ:
{ctx}

SORULAR:
{qs}"""

GENEL = set("slaytta slayta slayt bilgi doğru cevap yanlış değil değildir özgüdür aittir ilgili yalnız sadece olarak "
            "için göre belirtilir belirtilmiş geçer geçmez yoktur vardır şıkla şıkkı ifade açıklama tanımlanır denir olmaz "
            "bulunur bulunmaz neden nedeniyle ayrıca daha olan veya gibi kadar fazla ancak sonra önce arasında birlikte "
            "tarafından şeklinde olur bulunan farklı aynı başka diğer türü tipi grubu oluşur sağlar yapar".split())


def slayta_dayali(text, voc):
    ts = [t for t in KELIME.findall(D.fold(text)) if t not in GENEL]
    return not ts or sum(t[:5] in voc for t in ts) / len(ts) >= 0.4


def eksik(q):
    x = q.get("x") or {}
    return sum(1 for L in "ABCDE" if L != q.get("a") and len(str(x.get(L, ""))) >= 25) < 4


def gruplar(aday, pages, maxq=15, maxc=14000):
    """Sayfa sırasıyla en çok 12 soruluk paket; bağlam = her sorunun p-1..p+1 sayfaları (≤12000 harf) → az çağrı."""
    ctx = lambda ps: "\n".join(f"[s.{k}] {pages[k]}" for k in sorted(ps) if k in pages)
    out, cur, pg = [], [], set()
    for q in sorted(aday, key=lambda q: int(q["p"])):
        p = int(q["p"]); yeni = pg | {p - 1, p, p + 1}
        if cur and (len(cur) >= maxq or len(ctx(yeni)) > maxc):
            out.append((ctx(pg)[:maxc], cur)); cur, yeni = [], {p - 1, p, p + 1}
        cur.append(q); pg = yeni
    if cur: out.append((ctx(pg)[:maxc], cur))
    return out


def anahtar(q): return (q.get("stem"), tuple(q.get("o") or []))


def sor(ctx, part):
    qtxt = "\n\n".join(f"{j}. KÖK: {q['stem']}\n" + "\n".join(f"{'ABCDE'[k]}) {D.opt(t)}" for k, t in enumerate(q["o"]))
                       + f"\nDOĞRU: {q['a']}" for j, q in enumerate(part, 1))
    return ayikla(G.call_gemini(PROMPT.format(ctx=ctx, qs=qtxt)))


def ayikla(r):
    """Yanıttan [{"id", "x"}] çıkar; JSON bozuksa her "id"+"x" çiftini tek tek al."""
    s = re.sub(r"```(?:json)?", "", r)
    try:
        v = json.loads(s[s.find("["): s.rfind("]") + 1])
        if isinstance(v, list): return v
    except Exception: pass
    out = []
    for m in re.finditer(r'"id"\s*:\s*(\d+)\s*,\s*"x"\s*:\s*(\{[^{}]*\})', s):
        try: out.append({"id": int(m.group(1)), "x": json.loads(m.group(2))})
        except Exception: pass
    return out


def yaz(sonuc, kuru):
    """Ara kayıt: .kilit altında dosyayı yeniden okuyup yalnız x'i ekler (başka iş varsa bekler, değişikliği ezmez)."""
    if kuru or not sonuc: return
    import fcntl
    with open(os.path.join(G.ROOT, ".kilit_json"), "a") as k:   # kısa yazma kilidi (banka_deste ile)
        fcntl.flock(k, fcntl.LOCK_EX)
        for fn, ek in sonuc.items():
            qs = json.load(open(fn, encoding="utf-8"))
            for q in qs:
                x = ek.get(anahtar(q))
                if x: q["x"] = {**x, **{L: v for L, v in (q.get("x") or {}).items() if len(str(v)) >= 25}}
            tmp = fn + ".tmp"; json.dump(qs, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=2); os.replace(tmp, fn)


def main():
    from concurrent.futures import ThreadPoolExecutor, as_completed
    ap = argparse.ArgumentParser()
    ap.add_argument("desteler", nargs="*")
    ap.add_argument("--limit", type=int, default=6000)
    ap.add_argument("--sure", type=int, default=80, help="dakika bütçesi")
    ap.add_argument("--is", type=int, default=4, dest="isci", help="eşzamanlı çağrı")
    ap.add_argument("--kuru", action="store_true")
    a = ap.parse_args(); bit = time.time() + 60 * a.sure; G.DUSUN = "medium"
    # hızlı lite modeller önce (15 soru ~16 s, kalite örnekte yeterli); flash kotası soru yazımı/kapı için kalır, 3.5-flash hakemin
    G.WRITERS[:] = os.environ.get("YAZARLAR", "gemini-3.5-flash-lite,gemini-3.1-flash-lite-preview,gemini-3.6-flash,gemini-3.8-flash,"
                                  "gemini-3-flash-preview,gemini-flash-latest").split(",")
    desteler = a.desteler or sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(G.ROOT, "slides", "*.pdf")))
    isler = []; budget = a.limit; voc = {}
    # soruyu "deck" alanından seç: mb_ozet/enterik/salmonella/neisseria/sporlu soruları mbA/mbB/mbC/mbN/mbS_part*.json'da
    hepsi = {}
    for fn in sorted(glob.glob(os.path.join(G.ROOT, "qb", "proto", "*.json"))):
        for q in json.load(open(fn, encoding="utf-8")): hepsi.setdefault(q.get("deck"), []).append((fn, q))
    for deck in desteler:
        aday = [(fn, q) for fn, q in hepsi.get(deck, []) if q.get("sec") == "full" and len(q.get("o", [])) == 5
                and q.get("a") in list("ABCDE") and int(q.get("p") or 0) > 0 and eksik(q)]
        aday = aday[:budget]; budget -= len(aday)
        if not aday: continue
        pages = G.slide_text(deck); voc[deck] = sozluk(pages); yer = {id(q): fn for fn, q in aday}
        for ctx, part in gruplar([q for _, q in aday], pages):
            isler.append((deck, ctx, part, [yer[id(q)] for q in part]))
        if budget <= 0: break
    print(f"{len(isler)} çağrı, {sum(len(p) for _, _, p, _ in isler)} soru", flush=True)
    T = OK = RED = n = 0; sonuc = {}   # dosya → {anahtar: x}
    with ThreadPoolExecutor(a.isci) as ex:
        fut = {}
        for i in isler:
            fut[ex.submit(lambda i=i: None if time.time() > bit or all(G.kota_bitti(m) for m in G.WRITERS) else sor(i[1], i[2]))] = i
        for f in as_completed(fut):
            deck, ctx, part, fns = fut[f]
            try: res = f.result()
            except Exception as e: print(f"  ⚠️ yazar: {str(e)[:80]}", flush=True); continue
            if res is None: continue
            T += len(part)
            for r in res:
                try: j = int(r.get("id", 0))
                except Exception: continue
                if not 1 <= j <= len(part) or not isinstance(r.get("x"), dict): continue
                q = part[j - 1]; x = dict(q.get("x") or {}); once = dict(x)
                say = {}
                for v in r["x"].values(): v = re.sub(r"\s+", " ", str(v)).strip(); say[v] = say.get(v, 0) + 1
                for L, v in r["x"].items():
                    L = str(L).strip()[:1].upper(); v = re.sub(r"\s+", " ", str(v)).strip()
                    if L not in "ABCDE" or L == q["a"] or len(v) < 15 or len(str(x.get(L, ""))) >= 25 or say.get(v, 0) > 1: continue
                    if slayta_dayali(v, voc[deck]): x[L] = v
                    else: RED += 1
                if x != once:
                    OK += 1; sonuc.setdefault(fns[j - 1], {})[anahtar(q)] = x
                    if a.kuru and OK <= 4: print(json.dumps({k: q.get(k) for k in ("stem", "a")} | {"x": x}, ensure_ascii=False)[:700], flush=True)
            if (n := n + 1) % 30 == 0: yaz(sonuc, a.kuru); sonuc = {}; print(f"  {n}/{len(isler)} çağrı, {OK} soru", flush=True)
    yaz(sonuc, a.kuru)
    print(f"ŞIK AÇIKLAMASI: {T} soru işlendi, {OK} soruya açıklama eklendi ({RED} açıklama slayt dışı kelime yüzünden alınmadı)")


if __name__ == "__main__":
    main()
