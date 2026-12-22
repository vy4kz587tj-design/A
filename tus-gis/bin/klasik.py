# -*- coding: utf-8 -*-
"""Klasik düzen (kullanıcı referansı: "ANATOMİ - Pancreas ve Dalak ... 240 soru (ss li, okla)"):
önce fosforlu slaytlar; sonra iki sütun: kök/şık, slayt cümlesi, çeldirici gerekçeleri, cevap rozeti ve cevabın slayttaki yeri
(lacivert kutu + ok). Slaytlar VEKTÖR gömülür (vektor.py): yazı her yakınlaştırmada keskin, slayt PDF'te bir kez yer alır.
Slaydın ilk sorusunda slaytın tamamı, sonrakilerde cevabın çevresi; KODLA kutusu grubun sonunda bir kez.
Kullanım: python3 -I bin/klasik.py <deste> [--ornek SAYFA]"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from tus import draw, tw
import slss, proto, karikatur, kapak, vektor

W, H = 551.6, 777.6                      # yayınevi soru kitabı boyutu
M = 38; GAP = 22; CW = (W - 2 * M - GAP) / 2; TOP = H - 72; BOT = 52
RED = (0.78, 0.07, 0.09); INK = (0.08, 0.08, 0.08); BLK = (0, 0, 0); GRAY = (0.45, 0.45, 0.45)
NAVY = (0.11, 0.22, 0.45)
LACI = (0.11, 0.22, 0.45)
MOR = (0.42, 0.18, 0.62); MORZ = (0.955, 0.935, 1.0)  # KODLA kutusu (sarı slayttan ayrılsın)

NUM = re.compile(r"[ \t]*[,;]?[ \t]+(?=(?:\*\*)?(?:\d{1,2}[.)]|\d\.\d)(?:\*\*)?\s+(?:\*\*)?[A-ZÇĞİÖŞÜ])")
def liste(t):
    """numaralı maddeleri (1. … 2. …) alt alta yaz"""
    return NUM.sub("\n", t) if len(NUM.findall(t)) >= 2 else t


class K:
    def __init__(self, path, ders, title):
        self.c = canvas.Canvas(path, pagesize=(W, H)); self.ders = ders; self.title = title
        self.page = 0; self.col = 0; self.y = TOP; self.top = TOP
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
            if self.col == 0: self.col = 1; self.y = self.top
            else: self.new_page()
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
        w = re.sub(r"\*\*", "", q.get("why", "")).strip(); h = (q.get("hl") or "").strip()
        return w if len(w) >= len(h) else h

    def answer(self, q):
        a = q["a"]
        just = liste(self.just(q))
        if just: self.para([(just, "LSI", INK)], 8.6, 11.2, indent=6, keep=True)
        for L, why in (q.get("x") or {}).items():
            if L not in "ABCDE" or L == a: continue
            o = q["o"]["ABCDE".index(L)]
            self.para([(f"{L}) {o}:", "LSB", INK), (why, "LS", INK)], 8.1, 10.5, indent=12, lead=("•", "LSB", NAVY, 3))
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
        if et:
            c.setFillColorRGB(*GRAY); draw(c, self.x(), y + 4.4, et, "LS", 6.8)
        self.y -= rh + 8

    @staticmethod
    def kesit(deck, pg, fr, ok, pw, ph, oran=0.40):
        """cevabın çevresini gösteren yatay şerit (üst, alt); satır ortasından kesmez"""
        ys = [fr[1], fr[3]] + ([ok[0][1], ok[1][1]] if isinstance(ok, tuple) else [])
        pay = 0.035 * ph; a, b = max(0, min(ys) - pay), min(ph, max(ys) + pay)
        eks = max(0, oran * ph - (b - a)); a -= eks / 2; b += eks / 2
        if a < 0: b -= a; a = 0
        if b > ph: a = max(0, a - (b - ph)); b = ph
        for _ in range(4):   # kesilen satırı bütünüyle içeri al
            ws = slss.words(deck)[pg - 1][2]; a0, b0 = a, b
            for w in ws:
                if w["top"] < a < w["bottom"] and w["bottom"] - w["top"] < 0.12 * ph: a0 = min(a0, w["top"] - 2)
                if w["top"] < b < w["bottom"] and w["bottom"] - w["top"] < 0.12 * ph: b0 = max(b0, w["bottom"] + 3)
            if (a0, b0) == (a, b): break
            a, b = max(0, a0), min(ph, b0)
        return (0, ph) if b - a > 0.85 * ph else (a, b)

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

    def ss(self, q, tam=True, kod=True):
        """cevabın slayttaki yeri; tam=False → yalnız cevabın çevresi. kod=False → KODLA kutusu grubun son sorusunda"""
        pg, fr, ok, pw, ph = slss.yer(q["deck"], int(q["p"]), q.get("hl", ""), q["o"]["ABCDE".index(q["a"])], q["stem"])
        ol = 17 if ok == "oluk" else 0      # ok için resmin solunda boş şerit
        k = (CW - ol) / pw; bh = 14; a, b = 0, ph; kalan = self.y - BOT - bh - 4
        if fr and (not tam or kalan < ph * k):
            for oran in (0.42, 0.32, 0.24):   # tam slayt sığmıyor ama kesit sığıyor → sütunu boş bırakma
                ka, kb = self.kesit(q["deck"], pg, fr, ok, pw, ph, oran)
                if kalan >= (kb - ka) * k: a, b = ka, kb; break
            else:
                if not tam: a, b = self.kesit(q["deck"], pg, fr, ok, pw, ph)
        h = (b - a) * k; self.need(h + bh + 4)
        c = self.c; x = self.x(); y = self.y; w = CW
        c.saveState(); kl = c.beginPath(); kl.rect(x + ol, y - h, w - ol, h); c.clipPath(kl, stroke=0, fill=0)
        c.translate(x + ol, y - h - (ph - b) * k); c.scale(k, k); c.doForm(f"SL{pg}"); c.restoreState()
        if fr:
            X = lambda v: x + ol + v * k; Y = lambda v: y - (v - a) * k
            if ol: yo = (fr[1] + fr[3]) / 2; ok = (((1.5 - ol) / k, yo), (fr[0] - 1, yo))
            c.setStrokeColorRGB(*NAVY); c.setLineWidth(1.35)
            c.roundRect(X(fr[0]), Y(fr[3]), (fr[2] - fr[0]) * k, (fr[3] - fr[1]) * k, 1.6)
            if ok: self.ok_ciz((X(ok[0][0]), Y(ok[0][1])), (X(ok[1][0]), Y(ok[1][1])), 2.3)
        t = f"Slayt {pg}"; tw_ = tw(t, "LSB", 7.2) + 24
        c.setFillColorRGB(1, 1, 1); c.rect(x, y - h - bh, w, bh, stroke=0, fill=1)
        c.setFillColorRGB(*NAVY); c.roundRect(x + 6, y - h - bh + 2, tw_, bh - 3, 5.5, stroke=0, fill=1)
        c.setFillColorRGB(1, 1, 1); draw(c, x + 18, y - h - bh + 5.8, t, "LSB", 7.2)
        c.setStrokeColorRGB(*NAVY); c.setLineWidth(1); c.line(x, y - h, x + w, y - h); c.rect(x, y - h - bh, w, h + bh)
        self.y -= h + bh + 8
        if kod and q.get("akilda"): self.kodla(q["akilda"])
        self.ayrac()

    def ayrac(self):
        """sorular arası boşluk + ince kesikli çizgi"""
        self.y -= 10
        if self.y - 40 > BOT:
            c = self.c; c.setStrokeColorRGB(.72, .72, .72); c.setLineWidth(.6); c.setDash(2, 2)
            c.line(self.x() + 18, self.y, self.x() + CW - 18, self.y); c.setDash()
        self.y -= 18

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
        for w, f, col, g, br in toks:
            if br and cur: out.append(cur); cur, cw = [], 0
            ww = tw(w, f, size) + (sp if (g and cur) else 0)
            if cur and g and cw + ww > width: out.append(cur); cur, cw = [], 0; ww = tw(w, f, size)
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
    qs = [q for q in proto.load([f"{deck}_part*.json", f"{deck}_bank*.json"]) if q["deck"] == deck]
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
        i += 1; onc = full[j - 1] if j else {}; son_ = full[j + 1] if j + 1 < len(full) else {}
        if q.get("bolum") and q["bolum"] != bol: bol = q["bolum"]; k.bolum(bol)
        k.stem(i, q); k.answer(q)
        k.ss(q, tam=str(onc.get("p")) != str(q["p"]), kod=q.get("akilda") != son_.get("akilda"))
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
    k.c.showPage(); k.c.save()
    n_, agir = vektor.gom(out, deck)
    if agir: print("resim olarak giren ağır slaytlar:", agir)
    print(f"{out}: {nf} SS'li + {npr} SS'siz, {os.path.getsize(out) / 1e6:.1f} MB")
    return out

if __name__ == "__main__":
    a = sys.argv[1:]; o = int(a[a.index("--ornek") + 1]) if "--ornek" in a else None
    build(a[0], o)
