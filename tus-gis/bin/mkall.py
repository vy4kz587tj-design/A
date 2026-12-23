# -*- coding: utf-8 -*-
"""Tek PDF: GİS komitesi (Anatomi + Histoloji-Embriyoloji + Fizyoloji + Biyokimya) TUS çıkmışları, Tusdata düzeni.
Yalnız komite slaytında karşılığı bulunan sorular alınır; SS her zaman komite slaytından."""
import sys, os, json, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "bin"))
import numpy as np
import tus, mkbank, td
from pypdf import PdfReader, PdfWriter

ALLDECKS = [d for s in ("AN", "HE", "FZ", "BK", "MB") for d in mkbank.BOOKSETS[s][0]]
PARTS = [("AN", "Anatomi", "an.txt", "an_tt*.py", "Ağız, farinks, özofagus, karın duvarı, mide, karaciğer, periton, damarlar, bağırsaklar, pankreas"),
         ("HE", "Histoloji ve Embriyoloji", "he.txt", "he_tt*.py", "Sindirim kanalı ve bezlerin histolojisi, sindirim sisteminin gelişimi"),
         ("FZ", "Fizyoloji", "fz.txt", "fz_tt*.py", "GİS organizasyonu, motilite, salgı, sindirim, emilim, pankreas hormonları"),
         ("BK", "Biyokimya", "bk.txt", "bk_tt*.py", "Karbonhidrat, lipit, amino asit, nükleotid metabolizması ve entegrasyon"),
         ("MB", "Mikrobiyoloji", None, None, "Enterik bakteriler, anaeroplar, spiroketler, Salmonella ve Brucella (okul sınavı soruları)"),
         ("PN", "Panel", None, None, "Obezite ve vücut kompozisyonu paneli (okul sınavı)")]
CACHE = os.path.join(ROOT, "qb", "slidehit.json")
HC = json.load(open(CACHE)) if os.path.exists(CACHE) else {}


STOP = set("aşağıdakilerden hangisi hangileri ilgili olarak değildir yanlıştır doğrudur ifadelerden yukarıdaki sentezi enzimi eksikliği seçeneği".split())


def ctx_terms(sol, extra):
    t = " ".join(re.findall(r"\*\*(.+?)\*\*", sol["exp"])) + " " + (sol.get("kod") or "") + " " + extra
    out = {tus.fold(w) for w in re.findall(r"[\wçğıöşüÇĞİÖŞÜ]{5,}", t)}
    return {w for w in out if w not in STOP}


def deck_hit(subj, sol, extra=""):
    """komite slaytında eşleşme: (puan, deste, sayfa, ifade) ya da None.
    Otomatik bulunan sayfada, aranan ifadeden başka en az bir bağlam terimi de geçmeli (yanlış slayt SS'ini önler)."""
    if sol.get("ss") and sol["ss"][0].startswith("k_"):
        b, p, fd = sol["ss"]; return (1.0, b, p, fd)
    phrases = [x for x in [sol.get("f"), sol["ss"][2] if sol.get("ss") else None] if x]
    bold = [re.sub(r"[()*]", "", b).strip() for b in re.findall(r"\*\*(.+?)\*\*", sol["exp"])]
    phrases += [b for b in bold if 5 <= len(b) <= 40 and not re.search(r"^(I|II|III|IV|V)[ ,]|ve$", b)]
    ctx = ctx_terms(sol, extra)
    pref = sol.get("d") if (sol.get("d") or "").startswith("k_") else None
    own = mkbank.BOOKSETS[subj][0]
    for fp in phrases:
        key = f"v2|{subj}|{pref}|{fp}|{'/'.join(sorted(ctx))[:300]}"
        if key not in HC:
            best = None
            for group in ([pref] if pref else [], own, [d for d in ALLDECKS if d not in own]):
                if not group: continue
                cands = tus.search([(t, 2 if len(t) >= 6 else 1) for t in re.findall(r"[\wçğıöşüÇĞİÖŞÜ]{3,}", fp)],
                                   [(g + ".pdf", g) for g in group], top=12, show=1)
                ftoks = {tus.fold(w) for w in re.findall(r"[\wçğıöşüÇĞİÖŞÜ]+", fp)}
                for sc_, b, p, _ in cands:
                    b = b[:-4]
                    pg = tus.fold(tus.index_book(os.path.join(tus.BOOKS, b + ".pdf"))[p - 1])
                    nctx = sum(1 for w in ctx if w not in ftoks and w in pg)
                    if nctx < 1: continue
                    try: m = tus._match(mkbank.words_of(b, p), fp)[0]
                    except Exception: continue
                    if m >= 0.75 and (best is None or (nctx, m) > (best[3], best[0])): best = (m, b, p, nctx)
                if best: break
            HC[key] = list(best[:3]) if best else None
        r = HC[key]
        if r: return (r[0], r[1], r[2], fp)
    return None


def collect(subj, selfile, solpat):
    if not selfile: return [], []
    Q = {q["id"]: q for q in json.load(open(os.path.join(ROOT, "qb/all_tt.json")))}
    SOL = mkbank.load_sol(solpat)
    sections, dropped = [], []
    for line in open(os.path.join(ROOT, "sel", selfile)):
        if "|" not in line: continue
        title, ids = line.strip().split("|")
        qs = []
        for i in ids.split():
            if i not in SOL: continue
            if i not in Q:
                print(f"  SKIP {i}: not in all_tt.json", file=sys.stderr)
                continue
            base, sol = Q[i], SOL[i]
            ans = sol.get("a") or base["a"]
            ai = "ABCDE".index(ans) if ans in "ABCDE" else 0
            hit = deck_hit(subj, sol, (sol.get("o") or base["o"])[ai] + " " + base["stem"])
            if not hit: dropped.append(i)
            st = sol.get("q") or re.sub(r"[ \t]+", " ", base["stem"]).strip()
            st = re.sub(r"\s*(Bu sorunun orijinal hali.*|\(DUS.{0,3}(ta|da) sorulmaya uygun\))", "", st)
            st = re.sub(r"\n(?!\s*(I{1,3}|IV|V|VI)\.\s)", " ", st)
            st = re.sub(r"(?<=\S)\s+(?=(II|III|IV|V|VI)\.\s)", "\n", st)
            if re.search(r"(^|\n)I\.\s", st):
                # numaralı listeden sonra gelen soru cümlesini ayrı satıra al
                st = re.sub(r"(?<=[a-zçğıöşü\)\.0-9])\s+(?=(Yukarıdaki|Bu hastada|Buna göre|Bu fetusta|[A-ZÇĞİÖŞÜ][a-zçğıöşü]+ ile ilgili yukarıdaki|[A-ZÇĞİÖŞÜ][^\n]{0,60} yukarıdaki))", "\n", st, count=1)
            st = re.sub(r"[ \t]+", " ", st).strip()
            opts = sol.get("o") or [re.sub(r"\s+", " ", re.sub(r"\s*(BİLİMLERİ TESTİ.*|TESTİ\s*\d?.*|Diğer sayfaya.*|\d{4} TESTİ.*)$", "", o)).strip() for o in base["o"]]
            q = dict(id=i, q=st, o=opts, a=sol.get("a") or base["a"], exp=sol["exp"], oe=sol["oe"], kod=sol.get("kod"),
                     tag=f"({mkbank.exam_label(base['exam'])} · S{base['n']})")
            if sol.get("fig"):
                fp = mkbank.fig_crop(base)
                if fp: q["figimg"] = fp
            if hit:
                sc, b, p, fd = hit
                img, _ = tus.ss(b + ".pdf", p, fd)
                if img: q["ss"] = dict(img=img, label=mkbank.LAB.get(b, b), p=p)
            if not q.get("ss") and sol.get("schema"): q["schema"] = sol["schema"]
            qs.append(q)
        if qs: sections.append((title, qs))
    json.dump(HC, open(CACHE, "w"), ensure_ascii=False)
    return sections, dropped


BLAB = {"an_tusworld": "Tusworld", "an_meditus2": "Meditus", "an_meditus19": "Meditus", "an_klinisyen": "Klinisyen", "an_tusem_soru": "TUSEM", "an_vaka": "Klinisyen Vaka",
        "bk_24deneme": "Deneme", "bk_prime": "Prime", "bk_vaka": "Vaka", "bk_tbk": "Tustime BK", "bk_tipak": "Tıpak BK", "bk_sampiyon1": "Şampiyon", "bk_sampiyon2": "Şampiyon",
        "fz_vaka": "Vaka", "fz_24deneme": "Deneme", "an_24deneme": "Deneme", "an_tipak": "Tıpak", "an_kamp": "Kamp",
        "fz_med200": "Meditus Salgı", "fz_med200b": "Meditus Motilite", "fz_med148": "Meditus 148", "fz_tipak": "Tıpak FZ",
        "tb_tipak": "Tıpak TB", "an_paranazal30": "Paranazal", "an_thorax30": "Thorax"}
DTOP = {"k_an_agiz": "Ağız Boşluğu, Damak ve Dişler", "k_an_tukuruk": "Tükürük Bezleri", "k_an_dil": "Dil", "k_an_pharynx": "Pharynx", "k_an_ozofagus": "Oesophagus",
        "k_an_inguinal": "Karın Duvarı ve İnguinal Kanal", "k_an_mide": "Mide", "k_an_karaciger": "Karaciğer ve Safra Yolları", "k_an_periton": "Periton",
        "k_an_karin_arter": "Karın Arterleri, Portal Dolaşım ve Otonom İnervasyon", "k_an_bagirsak": "Bağırsaklar ve Anal Kanal", "k_an_pankreas": "Pankreas ve Dalak",
        "k_bk_glikojen": "Glikojen Metabolizması ve Glikojen Depo Hastalıkları", "k_bk_kh": "Glikoliz, Glukoneogenez ve Pirüvat Metabolizması",
        "k_bk_uronik": "Pentoz Fosfat Yolu, Uronik Asit Yolu, Fruktoz-Galaktoz-Sorbitol", "k_bk_sas": "Sitrik Asit Siklusu",
        "k_bk_solunum": "Elektron Transport Zinciri, Oksidatif Fosforilasyon ve Serbest Radikaller", "k_bk_oksijen": "Elektron Transport Zinciri, Oksidatif Fosforilasyon ve Serbest Radikaller",
        "k_bk_lipit": "Yağ Asidi Oksidasyonu, Keton Cisimleri ve Lipoliz", "k_bk_lipojenez": "Lipojenez, Kolesterol, Lipoproteinler ve Kompleks Lipitler",
        "k_bk_amino": "Amino Asit Metabolizması, Üre Döngüsü ve Amino Asit Türevleri", "k_bk_nukleotid": "Nükleotid Metabolizması",
        "k_fz_sindirim": "Sindirim Biyokimyası: Pankreas Enzimleri ve Safra Asitleri", "k_fz_salgi": "Sindirim Biyokimyası: Pankreas Enzimleri ve Safra Asitleri",
        "k_em_sindirim": "Sindirim Sisteminin Gelişimi (Embriyoloji)"}


def add_bank(subj, sections):
    SOLB = mkbank.load_sol("bank/*.py")
    SL = {q["id"]: q for q in json.load(open(os.path.join(ROOT, "qb/bank_slide.json")))}
    bysec = {t: qs for t, qs in sections}; order = [t for t, _ in sections]; nadd = 0; drop = []
    for i, sol in SOLB.items():
        bank = i.split("#")[0]; sj = sol.get("subj") or (SL[i]["subj"] if i in SL else {"an": "AN", "bk": "BK", "fz": "FZ", "hi": "HE"}[bank[:2]])
        if sj != subj: continue
        if sol.get("f"):
            hit = deck_hit(subj, sol, sol["q"] + " " + " ".join(sol["o"]))
        elif i in SL:
            sl = SL[i]["slide"]; hit = (1.0, sl["deck"], sl["page"], sl["find"])
        else: hit = deck_hit(subj, sol, sol["q"] + " " + " ".join(sol["o"]))
        img = None; b = None
        if hit:
            sc, b, p, fd = hit
            img, _ = tus.ss(b + ".pdf", p, fd)
        if not hit and not img: drop.append(i)
        n = i.split("#")[1].split("@")[0]
        q = dict(id=i, q=sol["q"], o=sol["o"], a=sol["a"], exp=sol["exp"], oe=sol["oe"], kod=sol.get("kod"),
                 tag=f"({BLAB.get(bank, bank)} · S{n})")
        if img: q["ss"] = dict(img=img, label=mkbank.LAB.get(b, b), p=p)
        title = DTOP.get(b, "Diğer") if b else "Diğer"
        if title not in bysec: bysec[title] = []; order.append(title)
        bysec[title].append(q); nadd += 1
    print(f"  banka: {subj} +{nadd}, slayt dışı {len(drop)}: {drop}", flush=True)
    return [(t, bysec[t]) for t in order if bysec[t]]


HETOP = {"k_hi_agiz": "Ağız Boşluğu Histolojisi", "k_hi_tukuruk": "Tükürük Bezleri ve Pankreas Histolojisi", "k_hi_ozofagus_mide": "Özofagus ve Mide Histolojisi", "k_hi_bagirsak": "İnce ve Kalın Bağırsak Histolojisi", "k_hi_kc": "Karaciğer ve Safra Yolları Histolojisi", "k_em_sindirim": "Sindirim Sisteminin Gelişimi (Embriyoloji)"}
FZTOP = {"k_fz_org": "Sindirim Sisteminin Yapısı, Düz Kas ve Motilite", "k_fz_motilite": "Sindirim Sisteminin Yapısı, Düz Kas ve Motilite",
         "k_fz_salgi": "GİS Hormonları ve Salgı İşlevleri", "k_fz_sindirim": "Sindirim ve Emilim", "k_fz_emilim": "Sindirim ve Emilim", "k_fz_pankreas": "Pankreas Hormonları"}


def split_exp(q):
    """Meditus açıklaması: ilk kısım doğru şıkkı, sonra 'Şık; açıklama.' parçaları → şık şık oe"""
    exp = re.sub(r"^\s*\[(Komite|TUS)\]\s*", "", q["exp"]); src = re.match(r"^\s*\[(Komite|TUS)\]", q["exp"])
    ai = "ABCDE".index(q["a"]); opts = q["o"]; pos = {}
    low = exp.lower()
    for i, o in enumerate(opts):
        key = re.sub(r"\s+", " ", re.sub(r"[∅θ√Ø☆]", "", o)).strip().lower()[:28]
        j = low.find(key, 1 if i == ai else 0) if key else -1
        if i != ai and j > 3: pos[i] = j
    if not pos: return None
    first = min(pos.values()); main = exp[:first].strip()
    order = sorted(pos.items(), key=lambda kv: kv[1]); seg = {}
    for n, (i, j) in enumerate(order):
        end = order[n + 1][1] if n + 1 < len(order) else len(exp)
        t = exp[j:end].strip(); t = re.sub(r"^[^;:\.]{0,90}[;:]\s*", "", t, count=1) if re.match(r"^[^;:\.]{0,90}[;:]", t) else t
        seg[i] = t
    oe = []; good = re.sub(r"\s+", " ", re.sub(r"[∅θ√Ø☆]", "", opts[ai])).strip()
    for i in range(5):
        if i == ai: oe.append("Doğru. " + (main.split(". ")[0].rstrip(".") + "." if main else "Doğru yanıt."))
        else:
            t = seg.get(i) or ""
            t = re.sub(r"\s*Bu PDF.{0,10}sayfa.*$", "", t).strip()
            if (not t) or re.match(r"^(doğru cevap değildir|doğru cevap değil)", t.lower()) or len(t) < 25:
                t = f"Yanlış. Soru kökünün istediği bilgiyi vermez; doğru yanıt {q['a']}) {good[:90]}."
            t = re.sub(r"^\s*(doğru cevap değildir\.?)\s*", "Yanlış. ", t, flags=re.I)
            oe.append(t)
    return main, oe


HISTO = re.compile(r"(histolojik|epitel|hücre tipi|sinüzoid|brunner|kupffer|villus|kript|paneth|goblet|esas hücre|parietal hücre|safra kesesi|lobül|periodontal|mikrovillus)", re.I)


def add_medfz(sections, hesections=None):
    import bank_slide, bank_gis
    bysec = {t: qs for t, qs in sections}; order = [t for t, _ in sections]; nadd = 0; skip = 0
    hes = {} if hesections is None else {t: qs for t, qs in hesections}; heorder = [] if hesections is None else [t for t, _ in hesections]
    seen = []
    def toks(x): return bank_gis.toks(x["stem"] + " " + " ".join(x["o"]))
    jobs = [("fz_med200", "Meditus Salgı 200", lambda x: True), ("fz_med200b", "Meditus Motilite 200", lambda x: True),
            ("fz_med148", "Meditus 148 soru", lambda x: True),
            ("hi_meditus", "Meditus Fizyoloji-Histoloji", lambda x: 154 <= x["page"] <= 185 or (x["page"], x["n"]) in ((33, 35), (37, 44)))]
    osym = [bank_gis.toks(x["stem"] + " " + " ".join(x["o"])) for x in json.load(open(os.path.join(ROOT, "qb/all_tt.json")))]
    for bank, lab, flt in jobs:
        bpath = os.path.join(ROOT, "qb/banks", bank + ".json")
        if not os.path.exists(bpath): print(f"  SKIP {bank}: no JSON", flush=True); continue
        for q in json.load(open(bpath)):
            if not flt(q) or len(q["o"]) != 5: continue
            tk = toks(q)
            if bank == "hi_meditus" and (any(len(tk & o) / max(1, len(tk | o)) >= 0.62 for o in seen) or any(len(tk & o) / max(1, len(tk | o)) >= 0.62 for o in osym)): skip += 1; continue
            seen.append(tk)
            r = split_exp(q)
            main, oe = r if r else (re.sub(r"\s+", " ", q["exp"]).strip()[:700], None)
            if oe is None:
                good = re.sub(r"\s+", " ", q["o"]["ABCDE".index(q["a"])]).strip()
                oe = [("Doğru. " + main.split(". ")[0].rstrip(".") + ".") if i == "ABCDE".index(q["a"]) else f"Yanlış. Soru kökünün istediği bilgiyi vermez; doğru yanıt {q['a']}) {good[:90]}." for i in range(5)]
            ishe = bool(HISTO.search(q["stem"] + " " + " ".join(q["o"]))) and bank == "hi_meditus"
            cand = dict(subj="HE" if ishe else "FZ", stem=q["stem"], o=q["o"], a=q["a"])
            best = bank_slide.find_slide(cand)
            img = None; b = p = None
            if best:
                b, p, ph, m, nctx = best; img, _ = tus.ss(b + ".pdf", p, ph)
            title = FZTOP.get(b, "GİS Hormonları ve Salgı İşlevleri") if b else "GİS Hormonları ve Salgı İşlevleri"
            if ishe: title = HETOP.get(b, "Karaciğer ve Safra Yolları Histolojisi")
            st = re.sub(r"\s*∅|\s*θ", "", q["stem"]); st = re.sub(r"^VAKA:\s*", "", st)
            qq = dict(id=f"{bank}#{q['n']}@{q['page']}", q=st, o=[re.sub(r"\s*[∅θ√Ø☆]\s*", " ", o).strip() for o in q["o"]], a=q["a"], exp=main, oe=oe, kod=None,
                      tag=f"({lab} · S{q['n']})")
            if img: qq["ss"] = dict(img=img, label=mkbank.LAB.get(b, b), p=p)
            tgt, tord = (hes, heorder) if ishe else (bysec, order)
            if title not in tgt: tgt[title] = []; tord.append(title)
            tgt[title].append(qq); nadd += 1
    print(f"  Meditus FZ/HE: +{nadd}, atlanan {skip}", flush=True)
    return [(t, bysec[t]) for t in order if bysec[t]], [(t, hes[t]) for t in heorder if hes[t]]


MBTOP = {"k_mb_enterik": "Enterik Bakteriler (E. coli, Shigella, Vibrio, Helicobacter)", "k_mb_salmonella": "Salmonella ve Enterik Enfeksiyonlar (ishal, tifo)",
         "k_mb_anaerop": "Anaerop Bakteriler", "k_mb_anaerop_spor": "Sporlu Anaeroplar (Clostridium) ve Besin Zehirlenmeleri"}
MB_ANS_FIX = {"mb_tusworld#1@3": "D"}
MB_SKIP = {"mb_tusworld#169@137", "mb_tusworld#35@300", "mb_tusworld#74@310", "mb_tusworld#120@320", "mb_tusworld#175@331"}


def add_mb(subj, sections):
    if subj != "MB": return sections
    import re as _re
    sel = [x for x in json.load(open(os.path.join(ROOT, "qb/mb_final.json"))) if x["id"] not in MB_SKIP]
    exist = [toks_(x["q"] + " " + " ".join(x["o"])) for _, qs in sections for x in qs]
    bysec = {t: qs for t, qs in sections}; order = [t for t, _ in sections]; nadd = 0
    for q in sel:
        o = [_re.sub(r"\s+", " ", _re.sub(r"(\w)- (?=[a-zçğıöşü])", r"\1", x)).strip() for x in q["o"]]
        mx = max(len(x.split()) for x in o[:4]); ew = o[4].split(); extra = ""
        if len(ew) > mx + 1: extra = " ".join(ew[mx:]); o[4] = " ".join(ew[:mx])
        tk = toks_(q["stem"] + " " + " ".join(o))
        if any(len(tk & e) / max(1, len(tk | e)) >= 0.62 for e in exist): continue
        exist.append(tk)
        stem = _re.sub(r"(\w)- (?=[a-zçğıöşü])", r"\1", _re.sub(r"\s+", " ", q["stem"])).strip()
        a = MB_ANS_FIX.get(q["id"], q["a"]); ai = "ABCDE".index(a); good = o[ai]
        note = _re.sub(r"\s+", " ", (extra + " " + q.get("exp", "")).strip())[:600]
        oe = [(f"Doğru. {good}" + (f" — {note.split('. ')[0]}." if note else ".")) if i == ai else f"Yanlış. Soru kökünün istediği bilgiyi vermez; doğru yanıt {a}) {good[:90]}." for i in range(5)]
        deck = q["slide"]["deck"]; img, _ = tus.ss(deck + ".pdf", q["slide"]["page"], q["slide"]["find"])
        qq = dict(id=q["id"], q=stem, o=o, a=a, exp=note or f"Doğru yanıt {a}) {good}.", oe=oe, kod=None, tag=f"(Tusworld Mikrobiyoloji · S{q['n']})")
        if img: qq["ss"] = dict(img=img, label=mkbank.LAB.get(deck, deck), p=q["slide"]["page"])
        title = MBTOP.get(deck, "Gastrointestinal Sistem Mikrobiyolojisi")
        if title not in bysec: bysec[title] = []; order.append(title)
        bysec[title].append(qq); nadd += 1
    print(f"  Tusworld MB: +{nadd}", flush=True)
    return [(t, bysec[t]) for t in order if bysec[t]]


def toks_(s):
    import bank_gis
    return bank_gis.toks(s)


def add_flash(subj, sections):
    if subj != "AN": return sections
    fp = os.path.join(ROOT, "qb/flash_q.json")
    if not os.path.exists(fp): print("  Netter flash: SKIP (no flash_q.json)", flush=True); return sections
    qs = json.load(open(fp)); sections = list(sections); by = {}; order = []; skip = 0
    for x in qs:
        imgp = os.path.join(ROOT, x["img"])
        if not os.path.exists(imgp): skip += 1; continue
        t = "Netter Flash Card – " + x["card"]
        if t not in by: by[t] = []; order.append(t)
        by[t].append(dict(id=x["id"], q=x["q"], o=x["o"], a=x["a"], exp=x["exp"], oe=x["oe"], kod=None, tag=f"(Netter Anatomy Flash Cards · kart {x['page']})",
                          figimg=imgp, figcap="Netter Flash Card – kırmızı okla gösterilen numaralı yapı"))
    print(f"  Netter flash: +{len(qs)-skip}, resim eksik {skip}", flush=True)
    return sections + [(t, by[t]) for t in order]


def add_lab(subj, sections):
    """Anatomi pratik fotoğraflarından spot soruları: seçilen etiket kutusu kapatılır, '?' konur."""
    if subj != "AN": return sections
    labdir = os.path.join(ROOT, "qb2/lab")
    if not os.path.isdir(labdir): print("  pratik spot: SKIP (no qb2/lab)", flush=True); return sections
    import random
    from PIL import Image, ImageDraw, ImageFont
    sys.path.insert(0, os.path.join(ROOT, "sol", "lab")); import spots
    bysec = {t: qs for t, qs in sections}; order = [t for t, _ in sections]; n = 0
    fnt = ImageFont.truetype(tus.FONTS["DJB"], 120)
    for pg, ans, cx, cy, bw, bh, dis, topic in spots.LAB:
        src = os.path.join(ROOT, f"qb2/lab/p-{pg:02d}.png")
        if not os.path.exists(src): continue
        im = Image.open(src).convert("RGB"); W, H = im.size
        qo = os.path.join(tus.IMG, f"lab_q_{pg}.jpg"); oo = os.path.join(tus.IMG, f"lab_o_{pg}.jpg")
        if not (os.path.exists(qo) and os.path.exists(oo)):
            q_im = im.copy(); d = ImageDraw.Draw(q_im)
            x0, y0, x1, y1 = (cx - bw / 2 * 1.08) * W, (cy - bh / 2 * 1.12) * H, (cx + bw / 2 * 1.08) * W, (cy + bh / 2 * 1.12) * H
            d.rounded_rectangle([x0, y0, x1, y1], radius=22, fill=(235, 235, 235), outline=(200, 30, 30), width=8)
            tw_ = d.textlength("?", font=fnt); d.text(((x0 + x1) / 2 - tw_ / 2, (y0 + y1) / 2 - 70), "?", font=fnt, fill=(200, 30, 30))
            for im_, out in ((q_im, qo), (im, oo)):
                a = np.array(im_.convert("L")); ys, xs = np.where(a < 245)
                box = (max(0, xs.min() - 10), max(0, ys.min() - 10), min(W, xs.max() + 10), min(H, ys.max() + 10)) if len(xs) else (0, 0, W, H)
                c = im_.crop(box); c.thumbnail((1500, 1900)); c.save(out, "JPEG", quality=88)
        rnd = random.Random(pg * 7919); opts = [ans] + list(dis); rnd.shuffle(opts); a = "ABCDE"[opts.index(ans)]
        oe = []
        for o in opts:
            oe.append(f"Doğru. Kırmızı '?' ile kapatılan etiket **{ans}**'dir." if o == ans else f"Yanlış. **{o}**, aynı bölgenin başka bir yapısıdır; işaretli yapı değildir.")
        q = dict(id=f"lab#{pg}", q="Pratik soru: Anatomi laboratuvarı modelinde, fotoğrafta kırmızı '?' ile kapatılan etiketin gösterdiği yapı aşağıdakilerden hangisidir?",
                 o=opts, a=a, exp=f"Okla gösterilen yapı **{ans}**'dir ({topic.lower()}). Aşağıdaki etiketli fotoğraf aynı modelin cevap anahtarıdır.", oe=oe, kod=None,
                 tag=f"(Anatomi Pratik · Komite · fotoğraf {pg})", figimg=qo, ss=dict(img=oo, label="Anatomi pratik – etiketli fotoğraf", p=pg))
        if topic not in bysec: bysec[topic] = []; order.append(topic)
        bysec[topic].append(q); n += 1
    print(f"  pratik spot: +{n}", flush=True)
    return [(t, bysec[t]) for t in order if bysec[t]]


def add_exam(subj, sections):
    SOLE = mkbank.load_sol("exam/*.py"); items = sorted([(v["n"], k, v) for k, v in SOLE.items() if v["sec"] == subj])
    if not items: return sections
    qs = []; nohit = []
    for n, k, sol in items:
        hit = deck_hit(subj, sol, sol["q"] + " " + " ".join(sol["o"]))
        q = dict(id=k, q=sol["q"], o=sol["o"], a=sol["a"], exp=sol["exp"], oe=sol["oe"], kod=sol.get("kod"),
                 tag=f"(Arel GİS Kurul Sınavı · S{n} · {sol['doc']})")
        if sol.get("fig"): q["figimg"] = os.path.join(ROOT, sol["fig"])
        img = None
        if hit:
            sc, b, p, fd = hit; img, _ = tus.ss(b + ".pdf", p, fd)
            if img: q["ss"] = dict(img=img, label=mkbank.LAB.get(b, b), p=p)
        if not img and sol.get("f"):
            try: h2 = mkbank.find_ss(sol["f"], subj, sol.get("d"), minscore=0.6)
            except Exception: h2 = None
            if h2:
                sc, b, p = h2; img, _ = tus.ss(b + ".pdf", p, sol["f"])
                if img: q["ss"] = dict(img=img, label=mkbank.LAB.get(b, b), p=p)
        if not q.get("ss"): nohit.append(k)
        qs.append(q)
    print(f"  sınav: {subj} {len(qs)} soru, SS yok: {nohit}", flush=True)
    return [("Arel GİS Kurul Sınavı (20.12.2024)", qs)] + sections


def cover(b, total, counts):
    b.new_page(plain=True); c = b.c; W, H = td.W, td.H
    c.setFillColorRGB(0.55, 0.06, 0.20); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColorRGB(1, 1, 1); c.rect(36, 36, W - 72, H - 72, stroke=0, fill=1)
    c.setFillColorRGB(0.55, 0.06, 0.20); c.rect(36, H - 250, W - 72, 150, stroke=0, fill=1)
    c.setFillColorRGB(0.1, 0.1, 0.1)
    t = "Dönem II · 3. Ders Kurulu · Konu Konu Sıralı Soru Kitabı"; tus.draw(c, (W - tus.tw(t, "LSB", 13)) / 2, H - 75, t, "LSB", 13)
    c.setFillColorRGB(1, 1, 1)
    for t, s, y in (("TÜM TUS", 46, H - 165), ("SORULARI", 46, H - 215)):
        tus.draw(c, (W - tus.tw(t, "LSB", s)) / 2, y, t, "LSB", s)
    c.setFillColorRGB(0.1, 0.1, 0.1)
    t = "GİS KOMİTESİ"; tus.draw(c, (W - tus.tw(t, "LSB", 30)) / 2, H - 310, t, "LSB", 30)
    t = "Gastrointestinal Sistem ve Metabolizma Ders Kurulu"; tus.draw(c, (W - tus.tw(t, "LS", 13)) / 2, H - 334, t, "LS", 13)
    t = "TUS 2006 – 2026 · Temel Bilimler"; tus.draw(c, (W - tus.tw(t, "LSI", 13)) / 2, H - 354, t, "LSI", 13)
    y = H - 420
    for name, n in counts:
        c.setFillColorRGB(0.93, 0.93, 0.93); c.roundRect(130, y - 8, W - 260, 30, 4, stroke=0, fill=1)
        c.setFillColorRGB(0.1, 0.1, 0.1); tus.draw(c, 146, y + 2, name, "LSB", 15)
        s = f"{n} soru"; tus.draw(c, W - 146 - tus.tw(s, "LS", 14), y + 2, s, "LS", 14); y -= 42
    lines = [f"Toplam {total} soru · konu konu sıralı · her soruda şık şık çözüm",
             "TUS çıkmışları + soru bankalarının tümü GİS'e filtrelenmiş",
             "Her sorunun altında cevabın geçtiği komite slaytı (kırmızı kutu)",
             "Her dersin sonunda cevap anahtarı"]
    y -= 10
    for l in lines:
        tus.draw(c, (W - tus.tw(l, "LS", 11.5)) / 2, y, l, "LS", 11.5); y -= 19


def toc_pdf(path, entries, total_pages):
    b = td.Book("İçindekiler"); b.new_page(plain=True); c = b.c; W, H = td.W, td.H
    tus.draw(c, 70, H - 90, "İÇİNDEKİLER", "LSB", 24); c.setLineWidth(2); c.line(70, H - 100, W - 70, H - 100)
    y = H - 135
    for lvl, t, p in entries:
        if y < 60:
            b.new_page(plain=True); y = H - 70
        f, s, ind = ("LSB", 12.5, 0) if lvl == 0 else ("LS", 10.2, 18)
        if lvl == 0: y -= 8
        tus.draw(c, 70 + ind, y, t, f, s); ps = str(p)
        x1 = W - 70 - tus.tw(ps, f, s); tus.draw(c, x1, y, ps, f, s)
        xd = 70 + ind + tus.tw(t, f, s) + 6
        c.setFillColorRGB(0.6, 0.6, 0.6)
        while xd < x1 - 8: c.circle(xd, y + 2.5, 0.6, stroke=0, fill=1); xd += 4
        c.setFillColorRGB(0, 0, 0); y -= 17 if lvl == 0 else 14.5
    return b.save(path)


def add_cand(subj, sections):
    import bank_slide, bank_gis
    cpath = os.path.join(ROOT, "qb/bank_cand.json")
    if not os.path.exists(cpath): return sections
    cands = [q for q in json.load(open(cpath)) if q.get("subj") == subj]
    if not cands: return sections
    bysec = {t: qs for t, qs in sections}; order = [t for t, _ in sections]
    exist_ids = {q["id"] for _, qs in sections for q in qs}
    exist_toks = [bank_gis.toks(q["q"] + " " + " ".join(q["o"])) for _, qs in sections for q in qs]
    nadd = 0; skip = 0
    for q in cands:
        if q["id"] in exist_ids: continue
        if q.get("a") not in "ABCDE?": skip += 1; continue
        tk = bank_gis.toks(q["stem"] + " " + " ".join(q["o"]))
        if any(len(tk & e) / max(1, len(tk | e)) >= 0.62 for e in exist_toks): skip += 1; continue
        cand = dict(subj=subj, stem=q["stem"], o=q["o"], a=q["a"])
        best = bank_slide.find_slide(cand)
        img = None; b = p = ph = None
        if best:
            b, p, ph, m, nctx = best
            img, _ = tus.ss(b + ".pdf", p, ph)
        bank = q["bank"]
        if q["a"] in "ABCDE":
            ai = "ABCDE".index(q["a"]); good = q["o"][ai]
            exp = re.sub(r"\s+", " ", q.get("exp", "")).strip()[:600] or f"Doğru yanıt {q['a']}) {good}."
            oe = [(f"Doğru. {good}.") if i == ai else f"Yanlış. Doğru yanıt {q['a']}) {good[:90]}." for i in range(5)]
        else:
            exp = re.sub(r"\s+", " ", q.get("exp", "")).strip()[:600] or "Cevap anahtarında belirtilmemiş."
            oe = ["" for _ in range(5)]
        st = re.sub(r"\s+", " ", q["stem"]).strip()
        qq = dict(id=q["id"], q=st, o=[re.sub(r"\s+", " ", o).strip() for o in q["o"]], a=q["a"],
                  exp=exp, oe=oe, kod=None, tag=f"({BLAB.get(bank, bank)} · S{q['n']})")
        if img: qq["ss"] = dict(img=img, label=mkbank.LAB.get(b, b), p=p)
        title = DTOP.get(b, HETOP.get(b, FZTOP.get(b, "Diğer"))) if b else "Diğer"
        if title not in bysec: bysec[title] = []; order.append(title)
        bysec[title].append(qq); exist_toks.append(tk); nadd += 1
    print(f"  bank_cand: {subj} +{nadd}, atlanan {skip}", flush=True)
    return [(t, bysec[t]) for t in order if bysec[t]]


def main(outname):
    data = []; hex_ = []
    for subj, name, sel, pat, sub in PARTS:
        secs, drop = collect(subj, sel, pat)
        secs = add_bank(subj, secs)
        if subj == "FZ": secs, hex_ = add_medfz(secs)
        secs = add_cand(subj, secs)
        secs = add_mb(subj, secs)
        secs = add_flash(subj, secs)
        secs = add_lab(subj, secs)
        secs = add_exam(subj, secs)
        n = sum(len(q) for _, q in secs)
        print(f"{name}: {n} soru, slayt dışı çıkarılan {len(drop)}: {drop}", flush=True)
        data.append((subj, name, sub, secs))
    for i, (sj, nm, sb, sc) in enumerate(data):
        if sj == "HE" and hex_:
            d = {t: q for t, q in sc}
            for t, q in hex_:
                if t in d: d[t] += q
                else: sc.append((t, q))
            data[i] = (sj, nm, sb, sc)
    total = sum(len(q) for *_, s in data for _, q in s)
    b = td.Book(outname[:-4])
    cover(b, total, [(nm, sum(len(q) for _, q in s)) for _, nm, _, s in data])
    toc = []
    TOCP = 2                       # içindekiler sonradan 2 sayfa olarak eklenecek
    b.page += TOCP
    for subj, name, sub, secs in data:
        part_start = b.page + 1
        td.part_page(b, name, sub, sum(len(q) for _, q in secs), [(t, len(q)) for t, q in secs])
        toc.append((0, td.tr_upper(name), part_start))
        n = 0; allq = []
        for title, qs in secs:
            b.tab = name
            if b.y < td.H - td.MT - 1 and b.y - 200 < td.MB:
                if b.col == 0: b.col = 1; b.y = td.H - td.MT
                else: b.new_page()
            toc.append((1, title, b.page))
            td.topic_head(b, title, len(qs))
            for q in qs:
                n += 1; q["n"] = n; td.render_q(b, q); allq.append(q)
        td.answer_key(b, name, allq)
    out = os.path.join(tus.OUT, outname)
    tmp = out + ".body.pdf"; b.save(tmp)
    tp = toc_pdf(out + ".toc.pdf", toc, b.page)
    body = PdfReader(tmp); tocr = PdfReader(tp); w = PdfWriter()
    w.add_page(body.pages[0])
    tocpages = list(tocr.pages)[:TOCP]
    for pg in tocpages: w.add_page(pg)
    for _ in range(TOCP - len(tocpages)): w.add_blank_page(td.W, td.H)
    for pg in body.pages[1:]: w.add_page(pg)
    w.add_metadata({"/Title": outname[:-4]})
    w.write(out); os.remove(tmp); os.remove(tp)
    print(out, f"{os.path.getsize(out)/1e6:.1f} MB", total, "soru", flush=True)
    return out


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "GIS Komitesi - TUM TUS SORULARI 2006-2026 (Tusdata duzeni, tek kitap).pdf")
