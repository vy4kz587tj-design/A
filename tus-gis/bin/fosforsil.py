# -*- coding: utf-8 -*-
"""Slayttaki eski karalamaları kaldırır: fosforlu kalem (yarı saydam kalın çizgi) ve basılı yazının altına kalemle çekilmiş çizgi.
El yazısı notlar, yıldızlar, oklar, çerçeveler kalır; notların görünmez yazı katmanı (Tr 3) silinir ki sarı fosfor ve altçizgi almasınlar.
Yanına iki dosya daha yazılır: slides/_kalemsiz/ (bütün kalem izleri çıkarılmış; ölçüm, OCR ve fosforun altındaki slayt) ve slides/_kalem/ (yalnız izler; fosforun üstüne
aynen konur, notların rengi değişmez).
Özgün dosya slides/_yedek/ altında durur ve araç hep oradan başlar: yeniden çalıştırmak güvenli.
Kullanım: python3 -I bin/fosforsil.py <deste>...   → deste başına silinen fosfor, altçizgi ve not kelimesi sayısı"""
import collections, concurrent.futures as cf, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pikepdf
import slss

YOL = {"m", "l", "c", "v", "y", "h", "re"}
BOYA = {"S", "s", "f", "F", "f*", "B", "B*", "b", "b*", "n"}
YAZI = {"Tj", "TJ", "'", '"'}
DURUM = {"cm", "w", "J", "j", "M", "d", "ri", "i", "gs", "CS", "cs", "SC", "SCN", "sc", "scn", "G", "g", "RG", "rg", "K", "k"}
QBAS, QSON, NBOS = (pikepdf.ContentStreamInstruction([], pikepdf.Operator(o)) for o in ("q", "Q", "n"))


def _carp(m, n):
    return (m[0] * n[0] + m[1] * n[2], m[0] * n[1] + m[1] * n[3], m[2] * n[0] + m[3] * n[2], m[2] * n[1] + m[3] * n[3],
            m[4] * n[0] + m[5] * n[2] + n[4], m[4] * n[1] + m[5] * n[3] + n[5])


def _alti_mi(k, ws, ph):
    """kalem izi basılı bir satırın altına çekilmiş çizgi mi? k = sayfa uzayında (x0, y0, x1, y1), köken sol alt"""
    en, boy = k[2] - k[0], k[3] - k[1]; yo = ph - (k[1] + k[3]) / 2
    if en < 12 or boy > max(4, 0.10 * en): return False
    ort = 0
    for w in ws:
        h = w["bottom"] - w["top"]; o = min(k[2], w["x1"]) - max(k[0], w["x0"])
        if o > 0 and w["bottom"] - 0.30 * h <= yo <= w["bottom"] + 0.45 * h and boy < 0.5 * h + 0.02 * en: ort += o
    return ort >= 0.6 * en


def suz(ops, gs, ph, ws, say):
    """içerik akışından karalamaları ayıklar; ws None ise altçizgiye dokunmaz. Kalem izi slaytın kendi içeriğinden (BDC…EMC) sonra gelir"""
    cik, yol, nok = [], [], []; egri = 0; kirp = False; ic = 0; yig = []
    st = {"m": (1, 0, 0, 1, 0, 0), "CA": 1.0, "w": 1.0, "J": 0, "tr": 0}
    for o in ops:
        op = str(o.operator); v = o.operands
        if op in YOL:
            yol.append(o); m = st["m"]
            if op == "re": x, y, e, b = (float(q) for q in v); P = ((x, y), (x + e, y), (x, y + b), (x + e, y + b))
            else: s = [float(q) for q in v]; P = tuple(zip(s[::2], s[1::2]))
            nok += [(m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]) for x, y in P]; egri += op in "cvy"; continue
        if op in ("W", "W*"): yol.append(o); kirp = True; continue
        if op in BOYA:
            sil = None
            if nok and not kirp and not ic:
                m = st["m"]; k = abs(m[0] * m[3] - m[1] * m[2]) ** 0.5; X, Y = [p[0] for p in nok], [p[1] for p in nok]; kutu = (min(X), min(Y), max(X), max(Y))
                if op in ("S", "s") and st["J"] == 1:
                    if st["CA"] < 0.8 and st["w"] * k >= 5: sil = "fosfor"
                    elif ws and st["CA"] > 0.98 and 0.7 <= st["w"] * k <= 8 and _alti_mi(kutu, ws, ph): sil = "altçizgi"
                elif op in ("f", "F", "f*") and egri >= 8 and ws and _alti_mi(kutu, ws, ph): sil = "altçizgi"
            if sil: say[sil] += 1
            else: cik += yol; cik.append(o)
            yol, nok, egri, kirp = [], [], 0, False; continue
        if op == "q": yig.append(dict(st))
        elif op == "Q": st = yig.pop() if yig else st
        elif op == "cm": st["m"] = _carp([float(q) for q in v], st["m"])
        elif op == "w": st["w"] = float(v[0])
        elif op == "J": st["J"] = int(v[0])
        elif op == "Tr": st["tr"] = int(v[0])
        elif op == "gs":
            g = gs.get(str(v[0]))
            if g is not None:
                if "/CA" in g: st["CA"] = float(g["/CA"])
                if "/LW" in g: st["w"] = float(g["/LW"])
        elif op in ("BDC", "BMC"): ic += 1
        elif op == "EMC": ic = max(0, ic - 1)
        elif op in YAZI and st["tr"] == 3: say["not"] += 1; continue
        cik.append(o)
    return cik + yol


def ayir(ops):
    """(kalemsiz slayt, yalnız kalem izleri): izler (not, yıldız, ok) slaytın kendi içeriği bittikten sonra çizilir. İkinci akış, izlerin başladığı
    yerdeki grafik durumunu (dönüşüm, kırpma, renk) aynen kurar; fosfor ve altçizgi slaytla notların arasına girer, notların rengi değişmez"""
    son = max([i for i, o in enumerate(ops) if str(o.operator) in YAZI | {"EMC", "Do", "sh", "INLINE IMAGE"}] or [-1])
    duz, yol = list(ops[:son + 1]), []; egri = 0; J = 0; yig = []; dur = [[]]; kir = False
    for o in ops[:son + 1]:
        op = str(o.operator)
        if op in YOL: yol.append(o); continue
        if op in ("W", "W*"): yol.append(o); kir = True; continue
        if op in BOYA:
            if kir: dur[-1] += yol + [NBOS]
            yol, kir = [], False; continue
        if op == "q": yig.append(J); dur.append([])
        elif op == "Q":
            J = yig.pop() if yig else J
            if len(dur) > 1: dur.pop()
        elif op in DURUM: dur[-1].append(o); J = int(o.operands[0]) if op == "J" else J
    kal, var = [], 0
    for n, d in enumerate(dur): kal += ([QBAS] if n else []) + d
    yol = []
    for o in ops[son + 1:]:
        op = str(o.operator)
        if op in YOL | {"W", "W*"}: yol.append(o); egri += op in "cvy"; kir = kir or op in "W*"; continue
        if op in BOYA:
            if op in ("S", "s") and J == 1 or op in ("f", "F", "f*") and egri >= 8: kal += yol + [o]; var += 1
            else:
                duz += yol + [o]
                if kir: kal += yol + [NBOS]
            yol, egri, kir = [], 0, False; continue
        if op == "q": yig.append(J)
        elif op == "Q": J = yig.pop() if yig else J
        elif op == "J": J = int(o.operands[0])
        duz.append(o); kal.append(o)
    ac = sum((str(o.operator) == "q") - (str(o.operator) == "Q") for o in kal)
    return duz + yol, kal + [QSON] * max(0, ac) if var else []


def _ic(pg):
    c = pg.obj.get("/Contents"); return b"" if c is None else b"".join(x.read_bytes() for x in c) if isinstance(c, pikepdf.Array) else c.read_bytes()


def _resim_kelime(d):
    """{sayfa: [kelime]}: resim içi ve taranmış sayfa yazılarının önbellekteki OCR kutuları; kutular harfe sıfır olduğundan satır payı eklenir"""
    try: rz = {p: list(v) for p, v in slss.resim_yazi(d).items()}; oc = slss.ocr_sayfa(d); W = slss.words(d)
    except Exception: return {}
    for p in oc:
        if p <= len(W): rz.setdefault(p, []).extend(W[p - 1][2])
    return {p: [dict(w, top=w["top"] - 0.2 * (w["bottom"] - w["top"]), bottom=w["bottom"] + 0.2 * (w["bottom"] - w["top"])) for w in v] for p, v in rz.items()}


def deste(d):
    f = os.path.join(slss.SLIDES, d + ".pdf"); y = os.path.join(slss.SLIDES, "_yedek", d + ".pdf"); os.makedirs(os.path.dirname(y), exist_ok=True)
    if not os.path.exists(y): shutil.copy2(f, y)
    say = collections.Counter(); pdf = pikepdf.open(y); ara = f + ".ara"; oku = {}
    for i, pg in enumerate(pdf.pages):       # 1. tur: fosfor ile notların görünmez yazısı
        ops = list(pikepdf.parse_content_stream(pg)); gs = (pg.obj.get("/Resources") or {}).get("/ExtGState", {}); once = sum(say.values())
        ops = suz(ops, gs, float(pg.mediabox[3]), None, say); oku[i] = (ops, gs)
        if sum(say.values()) != once: pg.obj["/Contents"] = pdf.make_stream(pikepdf.unparse_content_stream(ops))
    pdf.save(ara)
    rz = _resim_kelime(d)
    for i, (pg, k) in enumerate(zip(pdf.pages, slss.katman(ara))):      # 2. tur: basılı yazının (resim içindekiler dahil) yeri artık belli, altındaki kalem çizgileri
        ops, gs = oku[i]; once = say["altçizgi"]; ops = suz(ops, gs, float(pg.mediabox[3]), k[2] + rz.get(i + 1, []), say); oku[i] = ops
        if say["altçizgi"] != once: pg.obj["/Contents"] = pdf.make_stream(pikepdf.unparse_content_stream(ops))
    try: E = pikepdf.open(f); ayni = len(E.pages) == len(pdf.pages) and all(_ic(a) == _ic(b) for a, b in zip(E.pages, pdf.pages)); E.close()
    except Exception: ayni = False
    zaman = os.stat(f); pdf.save(ara); (os.remove(ara) if ayni else os.replace(ara, f)); P = [ayir(oku[i]) for i in range(len(pdf.pages))]; kz = os.path.join(slss.SLIDES, "_kalemsiz", d + ".pdf")
    try: E = pikepdf.open(kz); taban = len(E.pages) == len(P) and all(_ic(a) == pikepdf.unparse_content_stream(b[0]) for a, b in zip(E.pages, P)); E.close()
    except Exception: taban = False
    if taban and not ayni: os.utime(f, ns=(zaman.st_atime_ns, zaman.st_mtime_ns))      # OCR ile işaretler kalemsiz kopyadan ölçülür: o değişmediyse önbellekleri geçerli kalsın
    for n, k in enumerate(("_kalemsiz", "_kalem")):
        for i, pg in enumerate(pdf.pages):
            pg.obj["/Contents"] = pdf.make_stream(pikepdf.unparse_content_stream(P[i][n]))
            if n and "/Annots" in pg.obj: del pg.obj["/Annots"]
        if n: pdf.remove_unreferenced_resources()
        k = os.path.join(slss.SLIDES, k); os.makedirs(k, exist_ok=True); pdf.save(os.path.join(k, d + ".ara")); os.replace(os.path.join(k, d + ".ara"), os.path.join(k, d + ".pdf"))
    return d, len(pdf.pages), dict(say)


if __name__ == "__main__":
    with cf.ProcessPoolExecutor(4) as ex:
        for d, n, s in ex.map(deste, sys.argv[1:]): print(f"{d}: {n} slayt, silinen fosfor {s.get('fosfor', 0)}, altçizgi {s.get('altçizgi', 0)}, not kelimesi {s.get('not', 0)}")
