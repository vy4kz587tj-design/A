# -*- coding: utf-8 -*-
"""Mizah dergisi kapağı (kullanıcı referansı: haftalık karikatür dergisi kapağı) — elle çizim görünümü.
Titrek mürekkep çizgisi (çift geçiş), suluboya lekeli dolgu, tarama gölge; üstte kutulu logo + slogan + künye + barkod,
kalın manşet; sahne manşete gönderme yapan şaka. Logo özgün ('MİKROP'); gerçek kişi/marka çizilmez.
Çıktı: PNG (A4, 200 dpi). spec: qb/karikatur/<deste>.json["<slayt>"]"""
import os, math, random, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(ROOT, "fonts"); OUT = os.path.join(ROOT, "img", "kapak"); os.makedirs(OUT, exist_ok=True)
WP, HP = 1654, 2339  # A4 @200 dpi
INK = (24, 20, 22)
F = lambda n, s: ImageFont.truetype(os.path.join(FD, n), s)

class Sketch:
    def __init__(self, seed=7):
        self.im = Image.new("RGB", (WP, HP), (252, 250, 245)); self.r = random.Random(seed)
        self.d = ImageDraw.Draw(self.im)
    # ---------- temel
    def _path(self, pts, amp, step=14):
        out = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            L = math.hypot(x1 - x0, y1 - y0); n = max(1, int(L / step))
            for i in range(n):
                t = i / n; out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
        out.append(pts[-1]); off = [0.0, 0.0]; res = []
        for (x, y) in out:
            off[0] = 0.7 * off[0] + self.r.uniform(-amp, amp); off[1] = 0.7 * off[1] + self.r.uniform(-amp, amp)
            res.append((x + off[0], y + off[1]))
        return res
    def line(self, pts, w=5, col=INK, amp=1.6, passes=2):
        for k in range(passes):
            p = self._path(pts, amp); ww = max(1, int(w * (1 if k == 0 else 0.55)))
            self.d.line(p, fill=col, width=ww, joint="curve")
            for q in (p[0], p[-1]): self.d.ellipse([q[0] - ww / 2, q[1] - ww / 2, q[0] + ww / 2, q[1] + ww / 2], fill=col)
    def wash(self, pts, col, blot=0.12):
        """suluboya dolgu: düz renk + lekeler + kenarda koyulaşma"""
        m = Image.new("L", (WP, HP), 0); ImageDraw.Draw(m).polygon(pts, fill=255)
        lay = Image.new("RGB", (WP, HP), col); ld = ImageDraw.Draw(lay)
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; bw, bh = max(xs) - min(xs), max(ys) - min(ys)
        for _ in range(int(14 + (bw * bh) ** 0.5 / 14)):
            cx = self.r.uniform(min(xs), max(xs)); cy = self.r.uniform(min(ys), max(ys)); rr = self.r.uniform(0.05, 0.22) * max(bw, bh)
            f = self.r.uniform(1 - blot, 1 + blot); c2 = tuple(max(0, min(255, int(v * f))) for v in col)
            ld.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=c2)
        lay = lay.filter(ImageFilter.GaussianBlur(18))
        edge = m.filter(ImageFilter.GaussianBlur(3)); inner = m.filter(ImageFilter.MinFilter(9))
        rim = ImageChops.subtract(edge, inner).point(lambda v: int(v * 0.35))
        dark = Image.new("RGB", (WP, HP), tuple(int(v * 0.78) for v in col)); lay = Image.composite(dark, lay, rim)
        self.im.paste(lay, (0, 0), m.filter(ImageFilter.GaussianBlur(1.2)))
    def hatch(self, pts, gap=14, ang=-35, w=2, col=(60, 55, 60)):
        m = Image.new("L", (WP, HP), 0); ImageDraw.Draw(m).polygon(pts, fill=255)
        lay = Image.new("RGBA", (WP, HP), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; a = math.radians(ang)
        diag = int(math.hypot(max(xs) - min(xs), max(ys) - min(ys))) + 40; cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        for o in range(-diag, diag, gap):
            x0 = cx + o * math.cos(a + math.pi / 2) - diag * math.cos(a); y0 = cy + o * math.sin(a + math.pi / 2) - diag * math.sin(a)
            x1 = x0 + 2 * diag * math.cos(a); y1 = y0 + 2 * diag * math.sin(a)
            ld.line(self._path([(x0, y0), (x1, y1)], 1.0, 30), fill=col + (255,), width=w)
        al = ImageChops.multiply(lay.split()[3], m); self.im.paste(lay.convert("RGB"), (0, 0), al)
    def shape(self, pts, col=None, w=5, hatch=None):
        if col: self.wash(pts, col)
        if hatch: self.hatch(pts, *hatch)
        self.line(pts + [pts[0]], w)
    @staticmethod
    def ell(cx, cy, rx, ry, n=40, a0=0, a1=360):
        return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + (0 if a1 - a0 >= 360 else 1))]
    def text(self, xy, t, font, col=INK, anchor="la", rot=0):
        if not rot: self.d.text(xy, t, font=font, fill=col, anchor=anchor); return
        bb = self.d.textbbox((0, 0), t, font=font); w, h = bb[2] + 20, bb[3] + 20
        lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((10, 10), t, font=font, fill=col + (255,))
        lay = lay.rotate(rot, expand=True, resample=Image.BICUBIC); self.im.paste(lay, (int(xy[0]), int(xy[1])), lay)

# ---------------------------------------------------------------- kapak parçaları
def masthead(S, sp):
    d = S.d
    # kutu karakter (3B sarı kutu, içinden bakan gözler)
    x, y = 70, 70
    S.shape([(x, y + 60), (x + 170, y + 60), (x + 170, y + 230), (x, y + 230)], (250, 214, 40), 5)
    S.shape([(x, y + 60), (x + 50, y), (x + 220, y), (x + 170, y + 60)], (253, 238, 140), 5)
    S.shape([(x + 170, y + 60), (x + 220, y), (x + 220, y + 170), (x + 170, y + 230)], (214, 168, 20), 5)
    for ex in (x + 40, x + 95):
        S.shape(S.ell(ex + 18, y + 120, 24, 28), (255, 255, 255), 4); d.ellipse([ex + 18, y + 116, ex + 36, y + 138], fill=INK)
    S.line([(x + 20, y + 190), (x + 70, y + 200), (x + 120, y + 186)], 6)
    # harfler: kutulu, eğik, kırmızı-siyah
    harf = [("M", INK, None, -4), ("İ", INK, None, 3), ("K", (255, 255, 255), (214, 26, 30), -6), ("R", INK, None, 4), ("O", (214, 26, 30), None, -3), ("P", INK, None, 5)]
    X = x + 250
    for t, col, box, rot in harf:
        f = F("Bangers.ttf", 190 if box else 170)
        bb = d.textbbox((0, 0), t, font=f); w = bb[2] - bb[0]
        if box:
            S.shape([(X - 12, y + 10), (X + w + 22, y + 0), (X + w + 30, y + 225), (X - 6, y + 232)], box, 6)
        S.text((X, y + (0 if box else 40)), t, f, col, rot=rot)
        X += w + (40 if box else 18)
    S.text((x + 260, y - 34), "KRONİK ENFEKSİYONUNUZ", F("Bangers.ttf", 40), (214, 26, 30))
    S.text((X + 20, y + 170), "mizah · tıp", F("PatrickHand.ttf", 44), (90, 30, 25))
    # künye + barkod
    k = F("PatrickHand.ttf", 30)
    for i, s in enumerate(sp.get("kunye", ["20 Aralık 2026", "Pazar", "Sayı: 4", "Fiyat: 1 hücre"])):
        d.text((1080, 52 + i * 32), s, font=k, fill=(70, 70, 70))
    bx = 1330
    for i in range(46):
        w = S.r.choice((2, 3, 5)); d.rectangle([bx, 60, bx + w, 190], fill=INK); bx += w + S.r.choice((2, 3, 4))
    d.text((1330, 196), "9 771302 040004", font=F("PatrickHand.ttf", 26), fill=INK)
    # manşet
    f = F("PatrickHand.ttf", 66)
    S.text((WP / 2, 350), sp["manset"], f, INK, anchor="mm")
    d.line([(80, 395), (WP - 80, 395)], fill=(200, 200, 200), width=2)

def sehir(S):
    """arka plan: tarama gölgeli bina silueti + deniz (mikrop şehri: hücre kubbeleri)"""
    base = 1210
    S.wash([(0, 420), (WP, 420), (WP, base + 60), (0, base + 60)], (236, 241, 246), 0.03)
    xs = 40
    while xs < WP - 60:
        w = S.r.randint(70, 150); h = S.r.randint(160, 560)
        if S.r.random() < 0.25:  # kubbe (hücre)
            S.shape(S.ell(xs + w / 2, base - 120, w / 2 + 20, 120, 30, 180, 360) + [(xs + w + 20, base), (xs - 20, base)], (206, 208, 214), 3, (12, 40, 1))
            S.line([(xs + w / 2, base - 240), (xs + w / 2, base - 320)], 3)
        else:
            pts = [(xs, base), (xs, base - h), (xs + w, base - h), (xs + w, base)]
            S.shape(pts, (196, 200, 208), 3, (16, -60, 1, (120, 120, 130)))
            for wy in range(base - h + 24, base - 20, 46):
                for wx in range(xs + 14, xs + w - 18, 34): S.d.rectangle([wx, wy, wx + 14, wy + 20], fill=(120, 124, 136))
        xs += w + S.r.randint(-10, 30)
    # deniz + dalga
    S.wash([(0, base), (WP, base), (WP, base + 150), (0, base + 150)], (150, 186, 214), 0.1)
    for yy in range(base + 30, base + 150, 32):
        x0 = S.r.randint(0, 200)
        while x0 < WP: S.line([(x0, yy), (x0 + 50, yy - 8), (x0 + 100, yy)], 2, (70, 90, 110), 1, 1); x0 += S.r.randint(160, 260)
    # zemin (kaldırım)
    S.wash([(0, base + 150), (WP, base + 150), (WP, HP - 260), (0, HP - 260)], (226, 220, 206), 0.08)

def tabela(S, sp, x=860, y=760):
    w, h = 720, 520
    S.shape([(x + 330, y + h - 10), (x + 360, y + h - 10), (x + 360, y + h + 620), (x + 330, y + h + 620)], (150, 150, 150), 5)
    S.shape([(x, y), (x + w, y + 12), (x + w - 6, y + h), (x - 8, y + h - 10)], (40, 96, 170), 7)
    S.line([(x + 22, y + 26), (x + w - 22, y + 36), (x + w - 26, y + h - 24), (x + 18, y + h - 32), (x + 22, y + 26)], 4, (235, 240, 250), 1, 1)
    S.text((x + 50, y + 50), sp["tabela"], F("Bangers.ttf", 150), (245, 248, 252))
    for i, s in enumerate(sp.get("tabela_alt", [])):
        S.text((x + 56, y + 230 + i * 62), s, F("PatrickHand.ttf", 56), (230, 236, 246))
    # sprey yazı (grafiti)
    for i, s in enumerate(sp["grafiti"]):
        S.text((x + 70 + i * 20, y + 175 + i * 125), s, F("CaveatBrush.ttf", 112), (18, 18, 18), rot=7 - i * 4)

def bakteri_sprey(S, sp, cx=560, cy=1480):
    """kamçılı çomak bakteri: maske, V işareti, sprey kutusu, omuz çantası"""
    # bacaklar + ayakkabı
    for ox, ang in ((-60, 8), (50, -6)):
        S.line([(cx + ox, cy + 330), (cx + ox + ang * 3, cy + 560), (cx + ox + ang * 4, cy + 690)], 34, (120, 170, 90), 0.8, 1)
        S.line([(cx + ox, cy + 330), (cx + ox + ang * 3, cy + 560), (cx + ox + ang * 4, cy + 690)], 5)
        S.shape(S.ell(cx + ox + ang * 4 + 22, cy + 708, 52, 24), (226, 150, 170), 5)
    # etek (turuncu)
    S.shape([(cx - 170, cy + 170), (cx + 160, cy + 170), (cx + 200, cy + 420), (cx - 210, cy + 420)], (236, 120, 40), 6, (30, -25, 2, (190, 90, 30)))
    # gövde (kapsül)
    body = S.ell(cx, cy - 20, 175, 300)
    S.shape(body, (128, 184, 96), 7)
    S.hatch(S.ell(cx + 70, cy + 40, 90, 230, 30, -60, 80), 13, -50, 2, (60, 100, 50))
    # pili
    for i in range(22):
        a = 2 * math.pi * i / 22; px, py = cx + 175 * math.cos(a), cy - 20 + 300 * math.sin(a)
        S.line([(px, py), (px + 22 * math.cos(a), py + 22 * math.sin(a))], 3, INK, 0.5, 1)
    # bluz (mor)
    S.shape([(cx - 168, cy - 40), (cx + 168, cy - 40), (cx + 178, cy + 180), (cx - 178, cy + 180)], (190, 120, 200), 6, (20, 30, 2, (120, 60, 140)))
    # V işaretli kol (yukarı, tabelaya)
    S.line([(cx + 120, cy - 60), (cx + 260, cy - 300), (cx + 330, cy - 520)], 40, (128, 184, 96), 0.8, 1)
    S.line([(cx + 120, cy - 60), (cx + 260, cy - 300), (cx + 330, cy - 520)], 6)
    for fx in (-22, 22): S.shape([(cx + 320, cy - 520), (cx + 318 + fx * 2, cy - 640), (cx + 336 + fx * 2, cy - 642), (cx + 346, cy - 522)], (128, 184, 96), 4)
    # sprey kolu (aşağı) + kutu
    S.line([(cx - 130, cy - 40), (cx - 230, cy + 140), (cx - 180, cy + 300)], 40, (128, 184, 96), 0.8, 1)
    S.line([(cx - 130, cy - 40), (cx - 230, cy + 140), (cx - 180, cy + 300)], 6)
    S.shape([(cx - 214, cy + 270), (cx - 150, cy + 270), (cx - 150, cy + 430), (cx - 214, cy + 430)], (220, 225, 232), 5, (10, 90, 1))
    S.shape([(cx - 196, cy + 240), (cx - 168, cy + 240), (cx - 168, cy + 272), (cx - 196, cy + 272)], (40, 40, 40), 4)
    # çanta askısı + çanta
    S.line([(cx - 150, cy - 180), (cx + 90, cy + 160)], 9, (200, 160, 40), 1, 1)
    S.shape([(cx + 70, cy + 150), (cx + 190, cy + 140), (cx + 200, cy + 240), (cx + 76, cy + 250)], (230, 196, 70), 5)
    # yüz: saç, gözler, maske
    S.shape(S.ell(cx - 10, cy - 300, 150, 70, 30, 180, 360) + [(cx + 140, cy - 260), (cx - 160, cy - 260)], (150, 110, 70), 5, (12, 80, 2, (90, 60, 40)))
    for ex in (-60, 40):
        S.shape(S.ell(cx + ex, cy - 220, 34, 26), (255, 255, 255), 4); S.d.ellipse([cx + ex + 6, cy - 232, cx + ex + 28, cy - 210], fill=INK)
        S.line([(cx + ex - 30, cy - 262), (cx + ex + 30, cy - 256)], 6)
    S.shape([(cx - 110, cy - 180), (cx + 100, cy - 180), (cx + 84, cy - 90), (cx - 96, cy - 90)], (240, 244, 250), 5)
    for yy in (-160, -136, -112): S.line([(cx - 96, cy + yy), (cx + 86, cy + yy)], 2, (150, 160, 170), 0.6, 1)
    S.line([(cx - 110, cy - 170), (cx - 168, cy - 200)], 3); S.line([(cx + 100, cy - 170), (cx + 158, cy - 200)], 3)
    # kamçılar (arkadan)
    for ox in (-80, 0, 70):
        S.line([(cx + ox, cy + 280), (cx + ox - 50, cy + 380), (cx + ox + 40, cy + 460), (cx + ox - 30, cy + 560)], 4)

def ekmek(S, sp, x=170, y=2010):
    S.shape([(x, y), (x + 230, y - 30), (x + 290, y + 40), (x + 40, y + 80)], (214, 160, 90), 5, (18, 20, 2, (150, 100, 50)))
    for _ in range(9):
        a, b = S.r.uniform(x + 40, x + 240), S.r.uniform(y - 10, y + 50)
        S.shape(S.ell(a, b, S.r.uniform(12, 24), S.r.uniform(10, 18), 16), (110, 140, 90), 3)
    S.text((x - 20, y + 96), sp.get("yer", ""), F("PatrickHand.ttf", 38), (60, 50, 40))

def imza(S, sp):
    S.text((WP - 330, HP - 330), sp.get("imza", "kurul-bot '26"), F("CaveatBrush.ttf", 52), INK, rot=4)

def alt_bant(S, sp):
    f = F("PatrickHand.ttf", 38); y = HP - 230
    S.d.rectangle([0, y - 20, WP, HP], fill=(252, 250, 245))
    S.d.line([(80, y - 10), (WP - 80, y - 10)], fill=(200, 200, 200), width=2)
    words, cur, lines = sp.get("alt", "").split(), "", []
    for w in words:
        s = (cur + " " + w).strip()
        if S.d.textlength(s, font=f) > WP - 200 and cur: lines.append(cur); cur = w
        else: cur = s
    if cur: lines.append(cur)
    for i, s in enumerate(lines): S.d.text((WP / 2, y + 30 + i * 44), s, font=f, fill=(60, 40, 35), anchor="mm")

def ciz(deck, pg, sp):
    key = f"{deck}_{pg}_v3.png"; out = os.path.join(OUT, key)
    S = Sketch(seed=hash(deck + str(pg)) & 0xffff)
    sehir(S); tabela(S, sp); bakteri_sprey(S, sp); ekmek(S, sp); imza(S, sp); alt_bant(S, sp); masthead(S, sp)
    S.im.save(out, "PNG", optimize=True)
    return out

if __name__ == "__main__":
    import sys
    deck, pg = sys.argv[1], sys.argv[2]
    sp = json.load(open(os.path.join(ROOT, "qb", "karikatur", deck + ".json"), encoding="utf-8"))[pg]
    print(ciz(deck, pg, sp))
