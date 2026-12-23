# -*- coding: utf-8 -*-
"""Klasik düzen (kullanıcı referansı: "ANATOMİ - Pancreas ve Dalak ... 240 soru (ss li, okla)"):
önce fosforlu slaytlar; sonra iki sütun: kök/şık, slayt cümlesi, çeldirici gerekçeleri, cevap rozeti ve cevabın slayttaki yeri
(lacivert kutu + ok). Slaytlar VEKTÖR gömülür (vektor.py): yazı her yakınlaştırmada keskin, slayt PDF'te bir kez yer alır.
Slaydın ilk sorusunda slaytın tamamı, sonrakilerde cevabın çevresi; KODLA kutusu grubun sonunda bir kez.
Kullanım: python3 -I bin/klasik.py <deste> [--ornek SAYFA]"""
import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from tus import draw, tw
from functools import lru_cache
import pypdfium2
from PIL import Image, ImageChops
import slss, proto, karikatur, kapak, vektor

W, H = 551.6, 777.6                      # yayınevi soru kitabı boyutu
M = 38; GAP = 22; CW = (W - 2 * M - GAP) / 2; TOP = H - 72; BOT = 52
RED = (0.78, 0.07, 0.09); INK = (0.08, 0.08, 0.08); BLK = (0, 0, 0); GRAY = (0.45, 0.45, 0.45)
NAVY = (0.11, 0.22, 0.45)
LACI = (0.11, 0.22, 0.45)
CERC = (0.80, 0.05, 0.08)                              # SS'de cevabın çerçevesi
SOL, SAG = 23, 5                         # SS'de ok payı, sağ pay
SSUST, SSPT, SSALT, SSBOY = 10.6, 8.7, 7.7, 150        # SS yazısı: en büyük, bölünmüş satırda hedef, en küçük punto; çerçevenin en büyük boyu
MOR = (0.42, 0.18, 0.62); MORZ = (0.955, 0.935, 1.0)  # KODLA kutusu (sarı slayttan ayrılsın)

_belge = lru_cache(4)(lambda deck: pypdfium2.PdfDocument(os.path.join(slss.SLIDES, deck + ".pdf")))
_sayfa = lru_cache(256)(lambda deck, p: _belge(deck)[p - 1].render(scale=1).to_pil().convert("RGB"))      # slaydın 72 dpi görüntüsü (kesit sınırı ararken)

@lru_cache(256)
def _simgeler(deck, p):
    """slayttaki küçük süs resimleri (x0, üst, x1, alt; pt): ok bunların üstüne binmesin"""
    import pypdfium2.raw as R
    pg = _belge(deck)[p - 1]; gw, gh = pg.get_size(); pw, ph, _ = slss.words(deck)[p - 1]; out = []
    for o in pg.get_objects(max_depth=4):
        if o.type != R.FPDF_PAGEOBJ_IMAGE: continue
        try: l, b, r, t = o.get_bounds() if hasattr(o, "get_bounds") else o.get_pos()
        except Exception: continue
        if 0.0004 < (r - l) * (t - b) / (gw * gh) < 0.05: out.append((l / gw * pw, (gh - t) / gh * ph, r / gw * pw, (gh - b) / gh * ph))
    return out

NUM = re.compile(r"[ \t]*[,;]?[ \t]+(?=(?:\*\*)?(?:\d{1,2}[.)]|\d\.\d)(?:\*\*)?\s+(?:\*\*)?[A-ZÇĞİÖŞÜ])")
def liste(t):
    """numaralı maddeleri (1. … 2. …) alt alta yaz"""
    return NUM.sub("\n", t) if len(NUM.findall(t)) >= 2 else t


class K:
    def __init__(self, path, ders, title):
        self.c = canvas.Canvas(path, pagesize=(W, H)); self.ders = ders; self.title = title
        self.page = 0; self.col = 0; self.y = TOP; self.top = TOP; self._box = None
    def new_page(self):
        c = self.c
        if self.page: c.showPage()
        c.setPageSize((W, H)); self.page += 1; self.col = 0; self.y = self.top = TOP
        sol = f"{self.title} Çalışma Soruları"; sag = self.ders
        c.setFillColorRGB(*NAVY)
        w1 = tw(sol, "LSB", 7.8) + 26; c.roundRect(M, H - 46, w1, 16, 8, stroke=0, fill=1)
        w2 = tw(sag, "LSB", 7.8) + 26; c.roundRect(W - M - w2, H - 46, w2, 16, 8, stroke=0, fill=1)
        c.setFillColorRGB(1, 1, 1)
        draw(c, M + 13, H - 41.5, sol, "LSB", 7.8)
        draw(c, W - M - w2 + 13, H - 41.5, sag, "LSB", 7.8)
        c.setStrokeColorRGB(*NAVY); c.setLineWidth(1.0); c.line(M, H - 54, W - M, H - 54)
        c.setLineWidth(0.6); c.line(W / 2, H - (104 if self.page == 1 else 60), W / 2, BOT - 12)          # sütun ayracı
        c.line(M, BOT - 20, W - M, BOT - 20)
        n = str(self.page)
        c.setFillColorRGB(*NAVY); c.circle(W / 2, BOT - 20, 9, stroke=0, fill=1)
        c.setFillColorRGB(1, 1, 1); draw(c, W / 2 - tw(n, "LSB", 8) / 2, BOT - 23, n, "LSB", 8)
    def x(self): return M + self.col * (CW + GAP)
    def need(self, h):
        if self.y - h < BOT:
            acik = self._box is not None                  # soru kutusu sütun/sayfa sonunda kapanır
            self.box_kapat()
            if self.col == 0: self.col = 1; self.y = self.top
            else: self.new_page()
            if acik: self._box = self.y + 6

    def box_bas(self):
        """soru kutusunu başlat (kökün üstünden)"""
        self._box = self.y + 6

    def box_kapat(self, alt=None):
        """açık soru kutusunu çiz; alt verilmezse o anki y'nin biraz altı"""
        if self._box is None: return
        ust = self._box; self._box = None
        if alt is None: alt = self.y - 4
        if ust - alt < 6: return
        c = self.c; c.saveState(); c.setStrokeColorRGB(.76, .78, .85); c.setLineWidth(.7)
        c.roundRect(self.x() - 5, alt, CW + 10, ust - alt, 5, stroke=1, fill=0); c.restoreState()
    def lines(self, segs, size, width):
        toks = [(w, f, col) for t, f, col in segs for k, part in enumerate(t.split("\n"))
                for w in ([None] if k else []) + part.split()]  # None = zorunlu satır sonu
        sp = pdfmetrics.stringWidth(" ", "LS", size); out, cur, cw = [], [], 0
        for w, f, col in toks:
            if w is None:
                if cur: out.append(cur)
                cur, cw = [], 0; continue
            ww = tw(w, f, size)
            if cur and cw + sp + ww > width: out.append(cur); cur, cw = [], 0
            cur.append((w, f, col)); cw += (sp if len(cur) > 1 else 0) + ww
        if cur: out.append(cur)
        return out
    def para(self, segs, size, ld, indent=0, lead=None, keep=False):
        L = self.lines(segs, size, CW - indent)
        if keep: self.need(len(L) * ld)
        c = self.c; sp = pdfmetrics.stringWidth(" ", "LS", size)
        for i, ln in enumerate(L):
            self.need(ld); cx = self.x() + indent
            if i == 0 and lead:
                c.setFillColorRGB(*lead[2]); draw(c, self.x() + lead[3], self.y - size, lead[0], lead[1], size)
            for w, f, col in ln:
                c.setFillColorRGB(*col); cx = draw(c, cx, self.y - size, w, f, size) + sp
            self.y -= ld
    def h(self, segs, size, ld, indent=0): return len(self.lines(segs, size, CW - indent)) * ld

    def band(self, text, sub=""):
        """kırmızı bölüm bandı (sütun genişliği)"""
        c = self.c; hh = 34 if sub else 22; self.need(hh + 12)
        c.setFillColorRGB(*RED); c.rect(self.x(), self.y - hh, CW, hh, stroke=0, fill=1)
        c.setFillColorRGB(1, 1, 1)
        draw(c, self.x() + (CW - tw(text, "LSB", 9)) / 2, self.y - 14, text, "LSB", 9)
        if sub: draw(c, self.x() + (CW - tw(sub, "LSB", 9)) / 2, self.y - 26, sub, "LSB", 9)
        self.y -= hh + 14

    def bolum(self, ad):
        """konu başlığı: sol kırmızı çubuk + lacivert başlık (sütun genişliği)"""
        c = self.c; L = self.lines([(proto.U(ad), "LSB", NAVY)], 9.6, CW - 14); hh = len(L) * 12.4 + 7
        self.need(hh + 120); x = self.x(); y = self.y
        c.setFillColorRGB(0.93, 0.95, 0.985); c.rect(x, y - hh, CW, hh, stroke=0, fill=1)
        c.setFillColorRGB(*RED); c.rect(x, y - hh, 3.2, hh, stroke=0, fill=1); c.setFillColorRGB(*NAVY)
        for i, ln in enumerate(L): draw(c, x + 10, y - 12.6 - i * 12.4, " ".join(w for w, _, _ in ln), "LSB", 9.6)
        ad_ = f"b{self.page}_{self.col}_{int(y)}"; c.bookmarkPage(ad_); c.addOutlineEntry(ad, ad_, 1, 0)
        self.y -= hh + 12

    def stem(self, n, q):
        st = [(q["stem"], "LSB", BLK)]
        ind = max(15, tw(f"{n}.", "LSB", 9.2) + 6)
        fig = None
        if q.get("fig"):     # soru şekli: kökün altına, sütun içinde ortalı
            fig = ImageReader(os.path.join(slss.ROOT, q["fig"])); fw, fh = fig.getSize(); k = min((CW - ind) / fw, 170 / fh); fw, fh = fw * k, fh * k
        self.need(self.h(st, 9.2, 11.8, ind) + sum(self.h([(o, "LS", BLK)], 9.0, 12.4, ind + 16) for o in q["o"][:5]) + 12 + (fh + 8 if fig else 0))
        self.box_bas()                                    # kutu, kök hangi sütuna düştüyse orada başlar
        self.para(st, 9.2, 11.8, indent=ind, lead=(f"{n}.", "LSB", BLK, 0))
        self.y -= 4
        if fig:
            self.c.drawImage(fig, self.x() + ind + (CW - ind - fw) / 2, self.y - fh, fw, fh, mask="auto"); self.y -= fh + 8
        for i, o in enumerate(q["o"][:5]):
            self.para([(o, "LS", BLK)], 9.0, 12.4, indent=ind + 16, lead=(f"{'ABCDE'[i]})", "LS", BLK, ind + 2))
        self.y -= 8

    @staticmethod
    def etiket(q):
        t = q.get("tag", "slayt")
        if t == "tus":   # yılı bilinmeyenler kaynakta "çıkmış TUS sorusu" diye yazılı: iki kez basma
            src = q.get("src") or ""
            return "[Çıkmış TUS sorusu" + (f" – {src}" if re.search(r"\d{4}", src) else "") + "]"
        if t == "fakulte": return f"[ÇIKMIŞ SORU{(' – ' + q['src']) if q.get('src') else ''}]"
        if t in ("banka", "kitap"): return f"[{q.get('src') or 'Soru bankası'}]"
        return "[Slayt sorusu]"

    @staticmethod
    def just(q):
        """slayt cümlesi: açıklama (kalınsız); yoksa hl"""
        w = re.sub(r"\*\*", "", q.get("why", "")).strip(); h = (q.get("hl") or "").strip(); h = "" if h[:1] == "-" or "…" in h else h
        return w if len(w) >= len(h) else h

    def answer(self, q):
        a = q["a"]
        just = liste(self.just(q))
        if just: self.para([(just, "LSI", INK)], 8.6, 11.2, indent=6, keep=True)
        for L, why in (q.get("x") or {}).items():
            if L not in "ABCDE" or L == a: continue
            o = q["o"]["ABCDE".index(L)]
            self.para([(f"{L}) {o.rstrip('. ')}:", "LSB", INK), (why, "LS", INK)], 8.1, 10.5, indent=12, lead=("•", "LSB", NAVY, 3))
        if q.get("trap"):
            t = re.sub(r"^\s*Tuzak:\s*", "", q["trap"])
            self.para([("Dikkat:", "LSB", RED), (t, "LS", INK)], 8.1, 10.5, indent=6)
        self.y -= 4
        self.cevap_rozet(a, self.etiket(q))

    def cevap_rozet(self, a, et=""):
        """yayınevi tarzı 'CEVAP (X)' rozeti, sütunun sağına yaslı"""
        c = self.c; rw, rh = 58, 15; self.need(rh + 8)
        x = self.x() + CW - rw; y = self.y - rh
        c.setFillColorRGB(*NAVY); c.roundRect(x, y, rw, rh, 7.5, stroke=0, fill=1)
        c.setFillColorRGB(1, 1, 1); draw(c, x + 9, y + 4.4, "CEVAP", "LSB", 7.4)
        c.circle(x + rw - 11, y + rh / 2, 6.2, stroke=0, fill=1)
        c.setFillColorRGB(*NAVY); draw(c, x + rw - 11 - tw(a, "LSB", 7.6) / 2, y + rh / 2 - 2.6, a, "LSB", 7.6)
        if et:       # uzun etiket (iki sınavda çıkmış soru) rozetin altına girmesin: iki satır
            c.setFillColorRGB(*GRAY); ls = [et]
            if tw(et, "LS", 6.8) > CW - rw - 6: ls = [" ".join(v for v, _, _ in ln) for ln in self.lines([(et, "LS", GRAY)], 6.4, CW - rw - 6)]
            for i, v in enumerate(ls): draw(c, self.x(), y + 4.4 + (len(ls) - 1 - 2 * i) * 3.7, v, "LS", 6.8 if len(ls) == 1 else 6.4)
        self.y -= rh + 8

    @staticmethod
    def kes_yeri(par, hedef, alt, ust, lh):
        """[alt, ust] aralığında hedefe en yakın yatay kesim: yazıyı bölmez, altçizgiyi de elinden geldiğince bölmez"""
        ad = [hedef] + [p[2] - 0.09 * (p[3] - p[2]) for p in par] + [p[3] + 0.24 * (p[3] - p[2]) for p in par]
        def ceza(y):
            n = 0
            for p in par:
                h = p[3] - p[2]; n += 12 * (p[2] + 0.12 * h < y < p[3] - 0.04 * h) + 0.6 * (p[3] - 0.04 * h <= y < p[3] + 0.2 * h)
            return n + abs(y - hedef) / lh
        return min((y for y in ad + [alt, ust] if alt <= y <= ust), key=ceza)

    @staticmethod
    def bol(g, kap):
        """satırı kelime arasından dengeli parçalara böl (en az parça, sonra en eşit genişlik); her parça en çok kap (slayt pt) geniş"""
        n = len(g); en = lambda i, j: g[j - 1]["x1"] - g[i]["x0"]; iyi = [(0, 0.0, 0)] + [None] * n
        bag = {i for i in range(1, n) if g[i]["x0"] - g[i - 1]["x1"] < 0.12 * max(g[i]["bottom"] - g[i]["top"], g[i - 1]["bottom"] - g[i - 1]["top"])}      # O₂, Na⁺: alt/üst simge ayrı kelime gibi durur ama harfinden ayrılmaz
        for j in range(1, n + 1):
            if j in bag: continue
            for i in range(j - 1, -1, -1):
                if en(i, j) > kap and any(m not in bag for m in range(i + 1, j)): break
                if i in bag: continue
                v = (iyi[i][0] + 1, iyi[i][1] + (kap - en(i, j)) ** 2, i)
                if iyi[j] is None or v[:2] < iyi[j][:2]: iyi[j] = v
        par, j = [], n
        while j: par.insert(0, g[iyi[j][2]:j]); j = iyi[j][2]
        return par

    def ok_ciz(self, kuyruk, uc, kal):
        """lacivert ok, ince beyaz kenarlı (koyu resim üstünde de görünür); koordinatlar sayfa pt"""
        import math
        (ax, ay), (bx, by) = kuyruk, uc; L = math.hypot(bx - ax, by - ay) or 1
        ux, uy = (bx - ax) / L, (by - ay) / L; px, py = -uy, ux; bas = min(3.4 * kal, 0.62 * L); c = self.c
        for renk, e in (((1, 1, 1), 0.9), (NAVY, 0)):
            g, h = kal / 2 + e, 1.75 * kal + e; cx, cy = bx - ux * bas, by - uy * bas
            n = [(ax - ux * e + px * g, ay - uy * e + py * g), (cx + px * g, cy + py * g), (cx + px * h - ux * e, cy + py * h - uy * e),
                 (bx + ux * e, by + uy * e), (cx - px * h - ux * e, cy - py * h - uy * e), (cx - px * g, cy - py * g), (ax - ux * e - px * g, ay - uy * e - py * g)]
            pt = c.beginPath(); pt.moveTo(*n[0])
            for v in n[1:]: pt.lineTo(*v)
            pt.close(); c.setFillColorRGB(*renk); c.drawPath(pt, stroke=0, fill=1)

    def pencere(self, ws, fr, rows, lh, pt, pw, ph):
        """tek pencerelik yakın çekim: (k, a0, üst, alt, çerçeve); yazı küçük kalıyor ya da kenarda yarım kelime kalıyorsa None (satır bölmeye geç)"""
        ic = CW - SOL - SAG; k0 = max(CW / pw, min(SSUST / pt, ic / (fr[2] - fr[0]), SSBOY / (fr[3] - fr[1]))); iyi = {id(w) for g in rows for w in g}
        par = []                                          # sayfadaki bitişik yazı parçaları (x0, x1, üst, alt, çerçevede mi)
        for g in slss._rows(ws):
            cur = [g[0]]
            for w in g[1:] + [None]:
                if w is not None and w["x0"] - cur[-1]["x1"] < 1.3 * (w["bottom"] - w["top"]): cur.append(w); continue
                hh = max(v["bottom"] - v["top"] for v in cur)
                par.append((cur[0]["x0"], cur[-1]["x1"], min(v["top"] for v in cur), max(v["bottom"] for v in cur), any(id(v) in iyi for v in cur), hh)); cur = [w]
        if any(p[4] and p[0] < fr[0] - 1.2 * lh and not re.fullmatch(r"\W*|\W*\d+\W*", "".join(w["text"] for w in ws if w["x1"] <= fr[0] + 1 and p[0] <= w["x0"] and w["bottom"] > p[2] + 1 and w["top"] < p[3] - 1)) for p in par): return None   # cümle satır ortasında başlıyor
        dis = [p for p in par if not p[4] and p[0] < fr[2] and p[1] > fr[0]]      # aynı sütunun komşu satırları: çerçeve onlara değmesin
        ust = max([fr[1]] + [min(p[3] + 0.02 * lh, fr[1] + 0.12 * lh) for p in dis if fr[1] - 0.5 * lh < p[3] <= fr[1] + 0.5 * lh])
        alt = min([fr[3]] + [max(p[2] - 0.04 * lh, fr[3] - 0.24 * lh) for p in dis if fr[3] - 0.5 * lh <= p[2] < fr[3] + 0.5 * lh])
        fr = (fr[0], ust, fr[2], alt)
        for pay in (max(1.6 * lh, (66 / k0 - (fr[3] - fr[1])) / 2), 1.15 * lh, 0.25 * lh):
            p1 = 0.8 / k0; b = self.kes_yeri(par, min(ph, fr[3] + pay), min(ph, fr[3] + p1), ph, lh); a = self.kes_yeri(par, max(0, fr[1] - pay), 0, max(0, fr[1] - p1), lh)
            x0, x1, k = fr[0], fr[2], k0
            for _ in range(4):
                a0 = min(x0 - SOL / k, max(0, pw - CW / k)); a1 = a0 + CW / k
                kes = [p for p in par if p[3] > a + 1 and p[2] < b - 1 and p[5] > 0.55 * lh and (p[0] < a0 - 1 < p[1] - 2 or p[0] + 2 < a1 + 1 < p[1])]
                if not kes: return (k, a0, a, b, fr) if k * pt >= SSALT or CW / k >= pw * 0.98 and k * pt >= SSALT - .4 else None
                x0 = min([x0] + [p[0] for p in kes]); x1 = max([x1] + [p[1] for p in kes]); k = min(k, ic / (x1 - x0))
                if k * pt < SSALT: break
        return None

    def ss(self, q):
        """cevabın slayttaki yeri, yakın çekim (kullanıcı referansı): sarı fosforlu cümle kırmızı çerçevede, köşesine lacivert ok.
        Cümle sütuna okunur boyda sığıyorsa slayttan tek pencere; slayt boyunca uzanıyorsa satırları bölünüp alt alta dizilir."""
        pg, fr, rows, lh, pw, ph = slss.yer_satir(q["deck"], int(q["p"]), q.get("hl", ""), q["o"]["ABCDE".index(q["a"])], q["stem"])
        ws = slss.words(q["deck"])[pg - 1][2]; bh = 13; w = CW; c = self.c; P = None; engel = []
        if fr:
            pt = sorted(v["bottom"] - v["top"] for g in rows for v in g); pt = pt[len(pt) // 2] / 1.17      # slayttaki punto
            P = self.pencere(ws, fr, rows, lh, pt, pw, ph)
        if fr and not P:      # uzun cümle → satır bölme
            k = SSPT / pt; ic = w - SOL - SAG - 5
            for _ in range(4):
                par = [p for g in rows for p in self.bol(sorted(g, key=lambda v: v["x0"]), ic / k)]
                k = min(SSUST / pt, ic / max(p[-1]["x1"] - p[0]["x0"] for p in par))      # parçalar kısaysa sütunu doldur
                h = 13 + sum((max(v["bottom"] for v in p) - min(v["top"] for v in p)) * 1.33 * k for p in par) + 6
                if h <= SSBOY + 20: break
                k *= 0.9
            self.need(h + bh + 4); x = self.x(); y = self.y; yy = y - 13; sag = 0
            c.setFillColorRGB(1, 1, 1); c.rect(x, y - h, w, h, stroke=0, fill=1)
            for p in par:
                t = min(v["top"] for v in p); b = max(v["bottom"] for v in p); hh = b - t; a0 = p[0]["x0"] - 0.10 * hh; a1 = p[-1]["x1"] + 0.10 * hh
                self.serit(pg, k, x + SOL + 2, yy, a0, t - 0.05 * hh, a1, b + 0.17 * hh); sag = max(sag, (a1 - a0) * k); yy -= hh * 1.33 * k
            kut = (x + SOL, yy + 0.5, x + SOL + 4 + sag, y - 11)
        else:
            satir, cer = [[(P[1], P[2], P[1] + w / P[0], P[3])]] if P else [[(0, 0, pw, ph)]], P[4] if P else None; sinir, zemin = self.yarim(q["deck"], pg, pw, fr, *satir[0][0]) if P else (pw, (1, 1, 1))
            if q["hl"][:2] == "-@":      # şekil slaytı: bölgeler yüzde; '+' alt alta, '*' alt alta aynı ölçekte (etiket + açıklama), '/' yan yana; ';' sonrası kırmızı çerçeve
                yz = lambda t: tuple(float(v) / 100 * (pw, ph)[i % 2] for i, v in enumerate(t.split(",")))
                ws = ws + slss.resim_yazi(q["deck"]).get(pg, []); B, _, F = q["hl"][2:].partition(";"); cer = None if not F else slss.metin_kutu(ws, F[1:], pw, ph) if F[0] == "=" else yz(F)
                satir = [[yz(t) for t in r.split("/")] for r in re.split(r"[+*]", B)]
            olc = [(w - 6 * (len(r) - 1)) / sum(b[2] - b[0] for b in r) for r in satir]; olc = [min(olc)] * len(olc) if "*" in q["hl"][:2] + q["hl"][2:].partition(";")[0] and q["hl"][:2] == "-@" else olc; boy = [max(b[3] - b[1] for b in r) * k for r, k in zip(satir, olc)]
            h = sum(boy) + 5 * (len(satir) - 1); self.need(h + bh + 4); x = self.x(); y = yy = self.y; kut = None
            c.setFillColorRGB(*zemin); c.rect(x, y - h, w, h, stroke=0, fill=1)
            simge = [{"x0": v[0], "top": v[1], "x1": v[2], "bottom": v[3]} for v in _simgeler(q["deck"], pg)]
            for r, k, by in zip(satir, olc, boy):
                xx = x
                for a0, a, a1, b in r:
                    s0, s1 = max(0, a0), min(pw, a1, sinir); self.dilim(pg, ph, k, xx + (s0 - a0) * k, yy, s0, a, s1, b)
                    engel += [(xx + (v["x0"] - a0) * k, yy - (v["bottom"] - a) * k, xx + (v["x1"] - a0) * k, yy - (v["top"] - a) * k) for v in ws + simge if v["x1"] > s0 and v["x0"] < s1 and v["bottom"] > a and v["top"] < b]
                    if cer and a <= (cer[1] + cer[3]) / 2 <= b and a0 <= (cer[0] + cer[2]) / 2 <= a1: kut = (xx + (cer[0] - a0) * k, yy - (cer[3] - a) * k, xx + (cer[2] - a0) * k, yy - (cer[1] - a) * k)
                    xx += (a1 - a0) * k + 6
                yy -= by + 5
        if kut:
            c.setStrokeColorRGB(*CERC); c.setLineWidth(1.15); c.rect(kut[0], kut[1], kut[2] - kut[0], kut[3] - kut[1])
            self.ok_ciz(*self.ok_yer(kut, (x, y - h, x + w, y), engel), 2.6)
        t = f"Slayt {pg}"; tw_ = tw(t, "LSB", 7.2) + 14
        c.setStrokeColorRGB(.72, .72, .72); c.setLineWidth(.6); c.rect(x, y - h, w, h)
        c.setFillColorRGB(*NAVY); c.roundRect(x, y - h - bh, tw_, bh - 2.5, 4, stroke=0, fill=1)
        c.setFillColorRGB(1, 1, 1); draw(c, x + 7, y - h - bh + 3, t, "LSB", 7.2)
        self.y -= h + bh + 6
        if q.get("kod"): self.kod_kutu(q["kod"])
        self.ayrac()

    @staticmethod
    def ok_yer(kut, dis, engel):
        """çerçeveye giden ok (kuyruk, uç): önce sol üst köşe; yazıya, çerçevenin içine ya da resmin dışına en az taşan yön"""
        x0, y0, x1, y1 = kut; ym = (y0 + y1) / 2; aday = []; g = lambda f: x0 + f * (x1 - x0); d = 0.72
        yer = [((x0 - .5, y1 + .5), (-d, d)), ((x0 - .5, ym), (-1, 0)), ((x0 - .5, y1 - min(6, (y1 - y0) / 2)), (-1, 0)), ((g(.5), y1 + .5), (0, 1)), ((g(.85), y1 + .5), (d, d)), ((x1 + .5, y1 + .5), (d, d)),
               ((g(.15), y1 + .5), (0, 1)), ((x1 + .5, ym), (1, 0)), ((x0 - .5, y0 - .5), (-d, -d)), ((g(.5), y0 - .5), (0, -1)), ((x1 + .5, y0 - .5), (d, -d))]
        for i, ((ux, uy), (a, b)) in enumerate(yer):
            for L in (25, 20, 15, 11):
                pn = 0
                for t in (.12, .3, .48, .66, .84, 1):
                    for s in (-3, 0, 3):
                        px, py = ux + a * L * t - b * s, uy + b * L * t + a * s
                        pn += 3 * (not (dis[0] + .5 < px < dis[2] - .5 and dis[1] + .5 < py < dis[3] - .5)) + 2 * (x0 < px < x1 and y0 < py < y1) + any(e[0] < px < e[2] and e[1] < py < e[3] for e in engel)
                aday.append((pn + (25 - L) * 0.16 + i * 0.25, (ux + a * L, uy + b * L), (ux, uy)))
        return min(aday)[1:]

    def yarim(self, deck, pg, pw, fr, a0, a, a1, b):
        """pencerenin sağ kenarı bir resmi/kutuyu ortadan kesiyorsa: (kesilecek x, oradaki zemin rengi); kesmiyorsa (pw, beyaz)"""
        bos = (pw, (1, 1, 1))
        if a1 >= pw - 2: return bos
        im = _sayfa(deck, pg); k = im.width / pw; sol = int((fr[2] + 3) * k); sag = min(im.width, int((a1 + 4) * k))
        if sag - sol < 12: return bos
        kr = im.crop((sol, max(0, int(a * k)), sag, int(b * k))); g = kr.convert("L"); n = kr.width
        if kr.height < 4: return bos
        fark = ImageChops.lighter(ImageChops.difference(g, ImageChops.offset(g, 1, 0)), ImageChops.difference(g, ImageChops.offset(g, 0, 1))).point(lambda v: 255 if v > 14 else 0).crop((1, 1, n, kr.height))
        kol = [v > 1 for v in fark.resize((n - 1, 1), Image.BOX).tobytes()]
        if not any(kol[-int(8 * k) - 1:]): return bos      # kenarda kesilen bir şey yok
        ort = lambda m: kr.crop((m, 0, m + 1, kr.height)).resize((1, 1), Image.BOX).getpixel((0, 0))
        ilk = next((m for m in range(len(kol) - 2) if not any(kol[m:m + 3])), None)
        if ilk is None or ilk > 6 * k: return bos
        zem = ort(ilk + 1); i = len(kol) - 1
        while i > 0:
            if not kol[i]:
                j = i
                while j > 0 and not kol[j - 1]: j -= 1
                m = (i + j) // 2; ren = ort(m)
                if (i - j >= 5 * k or j == 0 and i > 2 * k) and max(abs(u - v) for u, v in zip(ren, zem)) < 12: return (sol + m) / k, tuple(v / 255 for v in ren)
                i = j
            i -= 1
        return bos

    def serit(self, pg, k, x, y, a0, t, a1, b):
        """bölünmüş cümlenin tek satırı: komşu satırın kuyruğu ve çizgisi görünmesin diye ayrı form (içini vektor.serit_kur doldurur)"""
        L = self.__dict__.setdefault("seritler", []); v = (pg, *(round(float(u), 3) for u in (a0, t, a1, b)))
        if v not in L: L.append(v)
        c = self.c; en, boy = (a1 - a0) * k, (b - t) * k; c.saveState(); kl = c.beginPath(); kl.rect(x, y - boy, en, boy); c.clipPath(kl, stroke=0, fill=0)
        c.translate(x, y - boy); c.scale(k, k); c.doForm(f"SC{L.index(v)}"); c.restoreState()

    def dilim(self, pg, ph, k, x, y, a0, t, a1, b):
        """slaydın (a0,t)-(a1,b) dikdörtgeni (pt, y aşağı) sayfada sol üstü (x, y) olacak biçimde, k ölçekle; vektör"""
        c = self.c; c.saveState(); kl = c.beginPath(); kl.rect(x, y - (b - t) * k, (a1 - a0) * k, (b - t) * k); c.clipPath(kl, stroke=0, fill=0)
        c.translate(x - a0 * k, y - (ph - t) * k); c.scale(k, k); c.doForm(f"SL{pg}"); c.restoreState()

    def ayrac(self):
        """soru kutusunu kapat + sorular arası boşluk"""
        self.box_kapat()
        self.y -= 22

    def glue_lines(self, segs, size, width):
        """kelime içi biçim değişimi (**M**utualizm) boşluksuz: (kelime, font, renk, öncesinde boşluk?)"""
        toks = []; endws = endnl = False
        for t, f, col in segs:
            first = True
            for m in re.finditer(r"\s*\S+", t):
                w = m.group(); sp_ = w[:1].isspace() or (first and endws)
                br = "\n" in w[:len(w) - len(w.lstrip())] or (first and endnl)
                toks.append([w.strip(), f, col, sp_ if toks else False, br]); first = False
            endws = t[-1:].isspace(); endnl = t.rstrip(" \t")[-1:] == "\n" or (endnl and not t.strip())
        sp = pdfmetrics.stringWidth(" ", "LS", size); out, cur, cw = [], [], 0
        for i, (w, f, col, g, br) in enumerate(toks):
            if br and cur: out.append(cur); cur, cw = [], 0
            ww = tw(w, f, size) + (sp if (g and cur) else 0); tam = ww; j = i + 1      # tam: kelimenin bitişik parçalarıyla toplam eni
            while j < len(toks) and not toks[j][3] and not toks[j][4]: tam += tw(toks[j][0], toks[j][1], size); j += 1
            if cur and g and cw + tam > width: out.append(cur); cur, cw = [], 0; ww = tw(w, f, size)
            cur.append((w, f, col, g and len(cur) > 0)); cw += ww
        if cur: out.append(cur)
        return out

    def kodla(self, text, width=None, x=None):
        """KODLA kutusu: açık mor zemin, kesikli mor çerçeve, ampul + 'KODLA · başlık', gövdede kodlu harfler kalın"""
        t, b = (text.split("|", 1) + [""])[:2] if "|" in text else ("Akılda kalsın", text)
        Wd = width or CW; x0 = x
        hseg = [(f"KODLA · {t}", "LSB", MOR)]
        if " · " in b: b = "• " + b.replace(" · ", "\n• ")
        b = re.sub(r"• (?=(?:\*\*)?\d{1,2}\. )", "", b)   # numaralı maddeye ayrıca nokta koyma
        b = liste(b)
        bseg = [(u, "LSB" if i % 2 else "LS", INK) for i, u in enumerate(re.split(r"\*\*", b)) if u]
        HL = self.glue_lines(hseg, 8.4, Wd - 26); BL = self.glue_lines(bseg, 8.0, Wd - 14)
        hh = len(HL) * 10.8 + len(BL) * 10.4 + 14
        self.need(hh + 4); c = self.c; y0 = self.y
        x = self.x() if x0 is None else x0  # sütun/sayfa değiştiyse yeni sütun
        c.setFillColorRGB(*MORZ); c.setStrokeColorRGB(*MOR); c.setLineWidth(0.9); c.setDash(3, 2)
        c.roundRect(x, y0 - hh, Wd, hh, 4, stroke=1, fill=1); c.setDash()
        # ampul
        bx, by = x + 11, y0 - 10.5
        c.setFillColorRGB(*MOR); c.circle(bx, by + 1, 3.6, stroke=0, fill=1); c.rect(bx - 1.8, by - 5.2, 3.6, 2.6, stroke=0, fill=1)
        c.setFillColorRGB(1, 1, 1); c.circle(bx - 1, by + 2, 1.0, stroke=0, fill=1)
        self.y -= 4; sp = pdfmetrics.stringWidth(" ", "LS", 8.2)
        for k, ln in enumerate(HL):
            cx2 = x + 19
            for w, f, col, g in ln: c.setFillColorRGB(*col); cx2 = draw(c, cx2 + (sp if g else 0), self.y - 8.4, w, f, 8.4)
            self.y -= 10.8
        for ln in BL:
            cx2 = x + 7
            for w, f, col, g in ln: c.setFillColorRGB(*col); cx2 = draw(c, cx2 + (sp if g else 0), self.y - 8.0, w, f, 8.0)
            self.y -= 10.4
        self.y = y0 - hh

    def kod_kutu(self, t):
        """soru altındaki kodlama: açık mor zemin, solda mor şerit, 'KODLA' + metin aynı satırda"""
        seg = [("KODLA:", "LSB", MOR), (" ", "LS", MOR)] + [(u, "LSB" if i % 2 else "LS", MOR if i % 2 else INK) for i, u in enumerate(t.split("**")) if u]
        L = self.glue_lines(seg, 8.6, CW - 17); hh = len(L) * 11 + 8; self.need(hh); c = self.c; x = self.x(); y = self.y
        c.setFillColorRGB(*MORZ); c.rect(x, y - hh, CW, hh, stroke=0, fill=1); c.setFillColorRGB(*MOR); c.rect(x, y - hh, 3, hh, stroke=0, fill=1)
        sp = pdfmetrics.stringWidth(" ", "LS", 8.6); yy = y - 12
        for ln in L:
            cx = x + 10
            for w, f, col, g in ln: c.setFillColorRGB(*col); cx = draw(c, cx + (sp if g else 0), yy, w, f, 8.6)
            yy -= 11
        self.y -= hh + 2

    def kartlar(self, qs):
        """Son gece kodlama kartları: destenin tüm KODLA kutuları (tekrarsız), iki sütun"""
        seen, cards = set(), []
        for q in qs:
            a = q.get("akilda")
            if a and a not in seen: seen.add(a); cards.append(a)
        if not cards: return
        self.new_page(); c = self.c
        c.setFillColorRGB(*MOR); draw(c, M, self.y - 16, "Son gece kodlama kartları", "LSB", 17)
        c.setStrokeColorRGB(*MOR); c.setLineWidth(0.8); c.line(M, self.y - 24, W - M, self.y - 24)
        self.y = self.top = self.y - 36
        for a in cards: self.kodla(a); self.y -= 10

    def key_table(self, items, title):
        """cevap anahtarı: kırmızı başlık + 10 sütun tablo"""
        self.new_page(); c = self.c
        c.setFillColorRGB(*RED); c.rect(M, self.y - 16, W - 2 * M, 16, stroke=0, fill=1)
        t = f"CEVAP ANAHTARI ({title} — soru * cevap)"; c.setFillColorRGB(1, 1, 1)
        draw(c, (W - tw(t, "LSB", 8)) / 2, self.y - 11.5, t, "LSB", 8); self.y -= 16
        cols = 10; cw = (W - 2 * M) / cols; rh = 12
        for i, (n, q) in enumerate(items):
            r, k = divmod(i, cols)
            if k == 0 and r and self.y - rh < BOT: self.new_page()
            if k == 0: self.y -= rh
            x = M + k * cw
            c.setStrokeColorRGB(0.75, 0.75, 0.75); c.setLineWidth(0.4); c.rect(x, self.y, cw, rh)
            c.setFillColorRGB(*BLK); draw(c, x + 4, self.y + 3.5, f"{n}.", "LS", 7.5)
            c.setFillColorRGB(*RED); draw(c, x + 4 + tw(f"{n}. ", "LS", 7.5), self.y + 3.5, q["a"], "LSB", 7.5)
        self.y -= 18

    def explained(self, items):
        c = self.c; self.col = 0; self.need(20)
        c.setFillColorRGB(*RED); c.rect(M, self.y - 14, W - 2 * M, 14, stroke=0, fill=1)
        t = "SS'SİZ SORULAR – AÇIKLAMALI CEVAPLAR"; c.setFillColorRGB(1, 1, 1)
        draw(c, (W - tw(t, "LSB", 8)) / 2, self.y - 10, t, "LSB", 8); self.y -= 22
        global CW
        old = CW; CW = W - 2 * M  # tam genişlik liste
        for n, q in items:
            a = q["a"]; corr = q["o"]["ABCDE".index(a)]
            just = self.just(q)
            segs = [(f"{a}) {corr}", "LSB", RED), ("— " + just, "LSI", INK), (f"(Slayt {q.get('p')})", "LS", GRAY)]
            self.para(segs, 7.8, 10, indent=18, lead=(f"{n}.", "LSB", BLK, 0)); self.y -= 2
        CW = old

def build(deck, ornek=None):
    ders, title = proto.DECKS[deck]
    kal = proto.BOOKS[deck][3] if deck in proto.BOOKS else [f"{deck}_part*.json", f"{deck}_bank*.json"]   # grup dosyalı desteler (mbA/B/C/N/S) de kapsansın
    qs = [q for q in proto.load(kal) if q["deck"] == deck]
    sira = list(dict.fromkeys(q.get("bolum") for q in qs))  # konu başlıkları kaynak sırasında: aynı başlık kitapta ikiye bölünmesin
    full = sorted(qs, key=lambda q: (sira.index(q.get("bolum")), int(q.get("p", 0)), q.get("tag") not in ("fakulte", "tus")))  # her sorunun altında çözüm; çıkmış önce
    prac = []
    nf, npr = len(full), len(prac)
    T = proto.U(title).replace(" VE ", " ve ")
    name = f"{ders} - {title} - fosforlu alti cizili - {nf} soru (ss li).pdf"
    out = os.path.join(slss.ROOT, "out", name)
    n0 = len(slss.words(deck)); DPI = 260 if n0 <= 60 else (210 if n0 <= 90 else 170)
    k = K(out, ders, T); c = k.c
    c.setTitle(f"{ders} - {title}"); c.setSubject(f"{nf} soru")
    # 1) slaytlar: destenin kendi aralığı, kopyalar bir kez; içerik vektor.gom ile doldurulur
    rng = [ornek] if ornek else proto.slaytlar(deck)
    if ornek: full = [q for q in full if int(q.get("p", 0)) == ornek]; prac = [q for q in prac if int(q.get("p", 0)) == ornek]
    W_ = slss.words(deck)
    for p in range(1, len(W_) + 1): c.beginForm(f"SL{p}", 0, 0, W_[p - 1][0], W_[p - 1][1]); c.endForm()
    for i, p in enumerate(rng):
        pw, ph = W_[p - 1][:2]; c.setPageSize((pw, ph)); c.doForm(f"SL{p}")
        if i == 0: c.bookmarkPage("slayt"); c.addOutlineEntry("Slaytlar", "slayt", 0, 0)
        c.showPage()
    # 2) başlık + SS'li sorular
    k.page = 0; k.new_page(); c.bookmarkPage("soru"); c.addOutlineEntry("Sorular", "soru", 0, 0)
    t = f"{proto.U(title)} – {len(full) + len(prac)} SORU"; pt_ = min(15, 15 * (W - 2 * M) / tw(t, "LSB", 15)); c.setFillColorRGB(*RED)
    draw(c, (W - tw(t, "LSB", pt_)) / 2, k.y - 14, t, "LSB", pt_)
    k.y = k.top = k.y - 34
    if not any(q.get("bolum") for q in full): k.band(f"{proto.U(title)}", f"(1–{len(full)})")
    i = 0; bol = None
    kar = karikatur.spec(deck)
    for j, q in enumerate(full):
        i += 1
        if q.get("bolum") and q["bolum"] != bol: bol = q["bolum"]; k.bolum(bol)
        k.stem(i, q); k.answer(q)
        k.ss(q)
        p_ = str(q.get("p")); son = j + 1 == len(full) or str(full[j + 1].get("p")) != p_
        if son and p_ in kar:  # slayt grubunun sonunda karikatür sayfası
            k.new_page(); k.c.drawImage(ImageReader(kapak.ciz(deck, p_, kar[p_])), 0, 0, W, H)
            if j + 1 < len(full): k.new_page()
    # 3) SS'siz sorular + anahtar + açıklamalar
    items = []
    if prac:
        k.top = TOP
        k.band("SS'SİZ SORULAR", f"({len(full) + 1}–{len(full) + len(prac)})")
        for q in prac:
            i += 1; k.stem(i, q); k.y -= 6; items.append((i, q))
        k.key_table(items, proto.U(title)); k.explained(items)
    k.c.showPage(); L = getattr(k, "seritler", [])
    for n, v in enumerate(L): c.beginForm(f"SC{n}", 0, 0, v[3] - v[1], v[4] - v[2]); c.endForm()
    k.c.save(); f = os.path.join(slss.ROOT, "idx", "serit"); os.makedirs(f, exist_ok=True); json.dump(L, open(os.path.join(f, deck + ".json"), "w"))      # okunur.py --urun bu listeyle denetler
    n_, agir = vektor.gom(out, deck, serit=L)
    if agir: print("resim olarak giren ağır slaytlar:", agir)
    print(f"{out}: {nf} SS'li + {npr} SS'siz, {os.path.getsize(out) / 1e6:.1f} MB")
    return out

if __name__ == "__main__":
    a = sys.argv[1:]; o = int(a[a.index("--ornek") + 1]) if "--ornek" in a else None
    build(a[0], o)
