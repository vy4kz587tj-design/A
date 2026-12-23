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

# Ölçütün yakalayamadığı (ucu kıvrık, iki kez gidip gelen, tablo satırını kesen) altçizgiler: gözle bakılıp eklendi. {deste: {sayfa: [(x0, y0, x1, y1)]}}; pt, sol üst köken
ELLE = {
    "k1_bf_dolasimdin": {18: [(59, 178, 125, 186)], 25: [(562, 100, 651, 113)], 35: [(215, 305, 309, 318), (443, 327, 664, 340), (70, 339, 119, 348)], 67: [(305, 495, 429, 514)]},
    "k1_bf_kalpelektrik": {14: [(41, 462, 447, 477)]},
    "k1_em_damargel": {79: [(466, 44, 639, 44)]},
    "k1_em_kalpgel": {6: [(412, 442, 701, 460)]},
    "k1_fz_arterbasinc": {6: [(597, 274, 630, 276)], 9: [(374, 473, 437, 480)]},
    "k1_fz_ekg": {11: [(34, 34, 386, 34)], 42: [(750, 212, 786, 213)], 70: [(225, 50, 278, 50)], 79: [(834, 194, 906, 195)]},
    "k1_fz_ekgyorum": {4: [(158, 281, 293, 296)]},
    "k1_fz_kalpkas": {55: [(434, 282, 473, 282), (437, 363, 466, 363), (438, 396, 482, 396), (436, 439, 471, 439)]},
    "k1_fz_mikro": {9: [(59, 260, 132, 260)], 15: [(75, 329, 428, 329), (81, 391, 424, 391), (84, 424, 429, 424)], 16: [(75, 434, 589, 434), (76, 466, 592, 466)], 17: [(63, 312, 617, 312), (559, 468, 624, 468)]},
    "k1_fz_sesler": {17: [(160, 364, 214, 370)]},
    "k1_fz_siklus": {22: [(572, 250, 597, 250)]},
    "k1_hi_dolasim": {12: [(389, 254, 520, 270)], 26: [(172, 152, 252, 160)], 41: [(73, 496, 332, 526)], 48: [(54, 232, 161, 248)], 71: [(255, 190, 448, 210)], 74: [(227, 320, 308, 331)], 77: [(472, 242, 573, 259)]},
    "k1_hi_hemato": {43: [(50, 362, 116, 362)]},
    "k1_hi_kalpdamar": {47: [(430, 207, 550, 207)]},
    "k1_hi_kan": {15: [(198, 370, 502, 391)], 16: [(318, 509, 566, 522)], 55: [(489, 189, 638, 204)], 71: [(154, 188, 227, 199), (181, 229, 551, 250), (123, 279, 569, 312), (99, 309, 491, 342), (161, 366, 524, 407)]},
}


GOLGE = {"k1_bf_kalpelektrik": {42}, }      # koyu yazısının altında bulanık gölge resmi olan slaytlar: sarı bandın üstünde harfler pütürlü çıkıyordu


BUYUT = {"k1_fz_kalpkas": {4: 6}, }      # not sayfanın köşesinde minicik duruyor: sol üst köşeden bu kat büyütülür


def _golgesiz(ops, pg):
    """yazı gölgelerini (piksel ölçüsü yerleşimiyle bire bir, saydam maskeli küçük resimler) at"""
    xo = (pg.obj.get("/Resources") or {}).get("/XObject", {}); im = {k: x for k, x in xo.items() if x.get("/Subtype") == "/Image" and "/SMask" in x}; m, cik = None, []
    for o in ops:
        op = str(o.operator)
        if op == "cm": m = [float(v) for v in o.operands]
        if op == "Do" and m and str(o.operands[0]) in im:
            x = im[str(o.operands[0])]
            if abs(abs(m[0]) - int(x.Width)) < 1.5 and abs(abs(m[3]) - int(x.Height)) < 1.5 and int(x.Height) < 90: continue
        cik.append(o)
    return cik


def _carp(m, n):
    return (m[0] * n[0] + m[1] * n[2], m[0] * n[1] + m[1] * n[3], m[2] * n[0] + m[3] * n[2], m[2] * n[1] + m[3] * n[3],
            m[4] * n[0] + m[5] * n[2] + n[4], m[4] * n[1] + m[5] * n[3] + n[5])


def _alti_mi(nok, ws, ph, dolu):
    """kalem izi basılı bir satırın altına çekilmiş (düz, eğik ya da hafif dalgalı) çizgi mi? nok = sayfa uzayında yol noktaları, köken sol alt; dolu = kalem ucu dolgu olarak çizilmiş
    → 0 değil, 1 altçizgi, 2 en az üç harfli bir kelimenin altını boydan boya çizen altçizgi"""
    P = [(x, ph - y) for x, y in nok]; X = [p[0] for p in P]; Y = [p[1] for p in P]; x0, x1, y0, y1 = min(X), max(X), min(Y), max(Y); en, boy = x1 - x0, y1 - y0
    if en < 12 or boy > max(4, 0.17 * en): return 0
    n = len(P); ox, oy = sum(X) / n, sum(Y) / n; xx = sum((x - ox) ** 2 for x in X); a = sum((x - ox) * (y - oy) for x, y in P) / xx if xx else 0; f = lambda x: a * (x - ox) + oy
    if not dolu:
        for u, son in ((X.index(x1), P[X.index(x1) + 1:]), (X.index(x0), P[X.index(x0) + 1:]), (X.index(x1), P[:X.index(x1)][::-1]), (X.index(x0), P[:X.index(x0)][::-1])):      # ucunda iki yana açılan kısa dönüş: ok
            if son and max(abs(q[0] - X[u]) for q in son) < 0.3 * en and max(q[1] - Y[u] for q in son) > 1.5 and min(q[1] - Y[u] for q in son) < -1.5: return 0
    kenar = lambda T: max(p[0] for p in T) - min(p[0] for p in T) if T else 0
    if boy > 8 and min(kenar([p for p in P if p[1] < y0 + 0.25 * boy]), kenar([p for p in P if p[1] > y1 - 0.25 * boy])) >= 0.7 * en and any(w["x0"] < x1 and w["x1"] > x0 and y0 < (w["top"] + w["bottom"]) / 2 < y1 for w in ws): return 0      # üstü de altı da boydan boya çizili, içinde yazı var: çerçeve
    kut = duz = uz = 0; ust = boydan = False; yol = sum(((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** 0.5 for p, q in zip(P, P[1:]))
    egri = abs(a) > 0.17 or max(abs(y - f(x)) for x, y in P) > max(3, 0.045 * en) or yol > (2.7 if dolu else 1.35) * en and boy > 6      # çerçeve ya da halka: çizgi geri dönüyor
    for w in ws:
        o = min(x1, w["x1"]) - max(x0, w["x0"]); h = w["bottom"] - w["top"]
        if o <= 0 or h <= 0: continue
        c = f((max(x0, w["x0"]) + min(x1, w["x1"])) / 2); u = (c - w["bottom"]) / h; k = -0.30 <= ((y0 + y1) / 2 - w["bottom"]) / h <= 0.45 and boy <= max(4, 0.10 * en) and boy < 0.5 * h + 0.02 * en; d = not egri and -0.35 <= u <= (0.6 if en >= 40 else 0.35); kut += o * k; duz += o * d
        boydan = boydan or (k or d) and o >= 0.7 * (w["x1"] - w["x0"]) and sum(q.isalnum() for q in w["text"]) >= 3
        if 0.6 < u <= 1.6 and any(q.isalnum() for q in w["text"]): uz += o
        elif u < -0.35 and c > w["top"] - 0.3 * h: ust = True                         # başka satırın üstünden geçiyor
    return (2 if boydan else 1) if kut >= 0.6 * en or duz >= 0.5 * en else int(not egri and en >= 40 and uz >= 0.6 * en and not ust)


def _degen(A, B, w):
    """B izinin bir noktası A çizgisinin üstünde mi (iki iz kesişiyor ya da değiyor)"""
    x0, x1 = min(p[0] for p in A), max(p[0] for p in A); L = sorted(A)
    for q, r in zip(B, B[1:] + B[-1:]):
        for t in (0, 0.25, 0.5, 0.75):
            x, y = q[0] + t * (r[0] - q[0]), q[1] + t * (r[1] - q[1])
            if x0 - w <= x <= x1 + w and min(abs(y - p[1]) + max(0, abs(x - p[0]) - 6) for p in L) <= w: return True
    return False


def suz(ops, gs, ph, ws, say, elle=()):
    """içerik akışından karalamaları ayıklar; ws None ise altçizgiye dokunmaz. Kalem izi slaytın kendi içeriğinden (BDC…EMC) sonra gelir"""
    cik, yol, nok = [], [], []; egri = 0; kirp = False; ic = 0; yig = []
    st = {"m": (1, 0, 0, 1, 0, 0), "CA": 1.0, "w": 1.0, "J": 0, "tr": 0}; izler = {}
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
                    elif ws and st["CA"] > 0.98 and 0.7 <= st["w"] * k <= 8: izler[len(cik)] = (nok, st["w"] * k, _alti_mi(nok, ws, ph, False))
                elif op in ("f", "F", "f*") and egri >= 8 and ws: izler[len(cik)] = (nok, 2.0, _alti_mi(nok, ws, ph, True))
            if sil: say[sil] += 1
            elif len(cik) in izler: cik.append(yol + [o])                               # karar bütün izler görülünce verilir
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
    for i, (n, w, alt) in list(izler.items()):
        k = (min(p[0] for p in n), ph - max(p[1] for p in n), max(p[0] for p in n), ph - min(p[1] for p in n))
        if any(max(abs(a - b) for a, b in zip(k, e)) < 2 for e in elle): izler[i] = (n, w, 2)
    for i, (n, w, alt) in izler.items():      # başka bir ize değen ve tam bir kelimenin altını çizmeyen iz el yazısının ya da şeklin parçasıdır (+, T, A çubuğu …): notlar silinmez
        X, Y = [p[0] for p in n], [p[1] for p in n]; b = (min(X) - 4, min(Y) - 4, max(X) + 4, max(Y) + 4)
        if alt == 1 and any(j != i and not a and max(X) - min(X) <= 3 * (max(p[1] for p in m) - min(p[1] for p in m)) and min(p[0] for p in m) < b[2] and max(p[0] for p in m) > b[0] and min(p[1] for p in m) < b[3] and max(p[1] for p in m) > b[1] and _degen(n, m, max(1.5, w)) for j, (m, _, a) in izler.items()): alt = 0
        if alt: say["altçizgi"] += 1; cik[i] = []
    return [q for o in cik for q in (o if isinstance(o, list) else [o])] + yol


def _ilk_iz(ops, son, ph):
    """Slayta sonradan yapıştırılan resim ya da yazı, kalem izlerinden sonra gelebilir. İzlerin kesin imzası not uygulamasının koordinat dönüşümüdür
    (a 0 0 -a 0 sayfa boyu cm). → (son yazı/resimden önceki ilk izin yolunun başladığı yer, sonradan üstüne resim yapıştırılıp örtülen izler)"""
    m = (1, 0, 0, 1, 0, 0); yig = []; J = ic = egri = 0; nok = []; bas = None; ilk = None; iz, res = [], []
    for i, o in enumerate(ops[:son + 1]):
        op, v = str(o.operator), o.operands
        if op in YOL:
            if bas is None: bas = i
            egri += op in "cvy"
            if op != "h": q = [float(x) for x in v][:6]; nok += [(m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]) for x, y in zip(q[::2], q[1::2])]
            continue
        if op in ("W", "W*"): continue
        if op in BOYA:
            if nok and not ic and op != "n" and (op in ("S", "s") and J == 1 or op in ("f", "F", "f*") and egri >= 8) and m[0] > 0 and abs(m[0] + m[3]) < 1e-3 and abs(m[1]) + abs(m[2]) < 1e-6 and abs(m[4]) < 1.5 and abs(m[5] - ph) < 1.5:
                ilk = bas if ilk is None else ilk; iz.append((i, sum(x for x, _ in nok) / len(nok), sum(y for _, y in nok) / len(nok)))
            nok, bas, egri = [], None, 0; continue
        if op == "q": yig.append((m, J))
        elif op == "Q": m, J = yig.pop() if yig else (m, J)
        elif op == "cm": m = _carp([float(x) for x in v], m)
        elif op == "J": J = int(v[0])
        elif op in ("BDC", "BMC"): ic += 1
        elif op == "EMC": ic = max(0, ic - 1)
        elif op == "Do" and ilk is not None: X, Y = sorted((m[4], m[4] + m[0] + m[2])), sorted((m[5], m[5] + m[1] + m[3])); res.append((i, *X, *Y))
    return ilk, {i for i, x, y in iz if any(j > i and x0 < x < x1 and y0 < y < y1 for j, x0, x1, y0, y1 in res)}, {i for i, *_ in iz}


def ayir(ops, ph):
    """(kalemsiz slayt, yalnız kalem izleri): izler (not, yıldız, ok) slaytın kendi içeriği bittikten sonra çizilir. İkinci akış, izlerin başladığı
    yerdeki grafik durumunu (dönüşüm, kırpma, renk) aynen kurar; fosfor ve altçizgi slaytla notların arasına girer, notların rengi değişmez"""
    son = max([i for i, o in enumerate(ops) if str(o.operator) in YAZI | {"EMC", "Do", "sh", "INLINE IMAGE"}] or [-1])
    ilk, ortulu, imza = _ilk_iz(ops, son, ph); eski = son
    if ilk is not None: son = ilk - 1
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
    yol = []; metin = False
    for i, o in enumerate(ops[son + 1:], son + 1):
        op = str(o.operator)
        if op in YOL | {"W", "W*"}: yol.append(o); egri += op in "cvy"; kir = kir or op in "W*"; continue
        if op in BOYA:
            if (op in ("S", "s") and J == 1 or op in ("f", "F", "f*") and egri >= 8) and i not in ortulu and (i > eski or i in imza): kal += yol + [o]; var += 1      # yapıştırılan kartın yuvarlak köşeli zemini kalem izi değil
            else:
                duz += yol + [o]
                if kir: kal += yol + [NBOS]
            yol, egri, kir = [], 0, False; continue
        if op == "q": yig.append(J)
        elif op == "Q": J = yig.pop() if yig else J
        elif op == "J": J = int(o.operands[0])
        duz.append(o); metin = op == "BT" or metin and op != "ET"
        if i > eski or not (metin or op in YAZI | {"ET", "Do", "sh", "INLINE IMAGE", "BDC", "BMC", "EMC"}): kal.append(o)      # yapıştırılan resim ve yazı slaytta kalır
    ac = sum((str(o.operator) == "q") - (str(o.operator) == "Q") for o in kal)
    return duz + yol, kal + [QSON] * max(0, ac) if var else []


YENI = {"k1_hi_hemato": {24: "hemato24.pdf"}}      # altçizgileri kalemle değil, yapıştırılan ekran görüntüsünün içinde olan tablo: temiz çizilmiş sayfa slides/ek/ altından gelir (bin/arac/tablo24.py)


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
    for p, k in BUYUT.get(d, {}).items():
        pg = pdf.pages[p - 1]; pg.obj["/Contents"] = pdf.make_stream(b"q %g 0 0 %g 0 %g cm\n" % (k, k, -(k - 1) * float(pg.mediabox[3])) + _ic(pg) + b"\nQ")
    for p, yn in YENI.get(d, {}).items():
        k = pikepdf.open(os.path.join(slss.SLIDES, "ek", yn)); y = k.pages[0]; pg = pdf.pages[p - 1]; pg.obj["/Resources"] = pdf.copy_foreign(k.make_indirect(y.obj["/Resources"])); pg.obj["/Contents"] = pdf.make_stream(_ic(y))
    for i, pg in enumerate(pdf.pages):       # 1. tur: fosfor ile notların görünmez yazısı
        ops = list(pikepdf.parse_content_stream(pg)); gs = (pg.obj.get("/Resources") or {}).get("/ExtGState", {}); once = sum(say.values())
        ops = suz(ops, gs, float(pg.mediabox[3]), None, say); oku[i] = (ops, gs)
        if sum(say.values()) != once: pg.obj["/Contents"] = pdf.make_stream(pikepdf.unparse_content_stream(ops))
    pdf.save(ara)
    rz = _resim_kelime(d)
    for i, (pg, k) in enumerate(zip(pdf.pages, slss.katman(ara))):      # 2. tur: basılı yazının (resim içindekiler dahil) yeri artık belli, altındaki kalem çizgileri
        ops, gs = oku[i]; once = say["altçizgi"]; ops = suz(ops, gs, float(pg.mediabox[3]), k[2] + rz.get(i + 1, []), say, ELLE.get(d, {}).get(i + 1, ())); oku[i] = ops
        if i + 1 in GOLGE.get(d, ()): oku[i] = ops = _golgesiz(ops, pg); once = -1
        if say["altçizgi"] != once: pg.obj["/Contents"] = pdf.make_stream(pikepdf.unparse_content_stream(ops))
    try: E = pikepdf.open(f); ayni = len(E.pages) == len(pdf.pages) and all(_ic(a) == _ic(b) for a, b in zip(E.pages, pdf.pages)); E.close()
    except Exception: ayni = False
    zaman = os.stat(f); pdf.save(ara); (os.remove(ara) if ayni else os.replace(ara, f)); P = [ayir(oku[i], float(pg.mediabox[3])) for i, pg in enumerate(pdf.pages)]; kz = os.path.join(slss.SLIDES, "_kalemsiz", d + ".pdf")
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
