# -*- coding: utf-8 -*-
"""Prototip ("GİS ve Metabolizma Komitesi – Tüm Sorular") düzeninde slayt soru kitabı.
Kullanım: python3 -I bin/proto.py <kitap_kodu>   (KITAPLAR sözlüğüne bak)
Bölüm 1: SS'li, açıklamalı sorular (deste deste). Bölüm 2: deneme (cevapsız). Sonda cevap anahtarı."""
import os, sys, json, glob, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from tus import runs, draw, tw, wrap
import slss

ROOT = slss.ROOT
W, H = 595.28, 841.89
M, GAP = 44, 22
CW = (W - 2 * M - GAP) / 2
TOP = H - 50; BOT = 40

RED = (0.78, 0.06, 0.18); CRIMSON = (0.78, 0.06, 0.18); NAVY = (0.10, 0.16, 0.42)
INK = (0.08, 0.08, 0.08); GRAY = (0.42, 0.42, 0.42); PINK = (0.98, 0.86, 0.87)
TRAP = (0.70, 0.36, 0.02); QBG = (0.93, 0.94, 0.97); GREEN = (0.10, 0.50, 0.22)

DECKS = {
 "fz_beslenme": ("FİZYOLOJİ", "Beslenmenin Düzenlenmesi"),
 "fz_salgi": ("FİZYOLOJİ", "Sindirim Kanalının Salgı İşlevleri"),
 "fz_yapi": ("FİZYOLOJİ", "Sindirim Sisteminin Yapısı ve Organizasyonu"),
 "fz_motilite": ("FİZYOLOJİ", "Gastrointestinal Motilitenin Fizyolojisi"),
 "fz_sindirim": ("FİZYOLOJİ", "Gastrointestinal Kanalda Sindirim"),
 "fz_emilim": ("FİZYOLOJİ", "Gastrointestinal Kanalda Emilim"),
 "bk_protein": ("BİYOKİMYA", "Protein Metabolizması"),
 "bk_lipit": ("BİYOKİMYA", "Lipit Metabolizması ve Obezite"),
 "hi_bagirsak": ("HİSTOLOJİ", "İnce ve Kalın Bağırsak Histolojisi"),
 "an_pankreas": ("ANATOMİ", "Pancreas ve Dalak Anatomisi"),
 "an_periton": ("ANATOMİ", "Peritoneum"),
 "an_arter": ("ANATOMİ", "Karın Organları Arterleri ve Portal Dolaşım"),
 "mb_ozet": ("MİKROBİYOLOJİ", "Hayati Hoca – GİS Mikrobiyoloji Özeti"),
 "mb_enterik": ("MİKROBİYOLOJİ", "Enterik Gram Negatif Bakteriler"),
 "mb_salmonella": ("MİKROBİYOLOJİ", "Salmonella ve Shigella"),
 "mb_lab": ("MİKROBİYOLOJİ", "Gram Negatif Bakterilerin Tanısında Lab. Yöntemleri"),
 "mb_kivrik": ("MİKROBİYOLOJİ", "Kıvrık Gram Negatif Çomaklar"),
 "mb_kucuk": ("MİKROBİYOLOJİ", "Aerop Gram Negatif Küçük Basiller"),
 "mb_nonferm": ("MİKROBİYOLOJİ", "Nonfermentatif Gram Negatifler"),
 "mb_neisseria": ("MİKROBİYOLOJİ", "Neisseria ve Moraxella"),
 "mb_anaerob_gn": ("MİKROBİYOLOJİ", "Fakültatif Anaerob Gram Negatif Basiller"),
 "mb_anaerop": ("MİKROBİYOLOJİ", "Anaerop Bakteriler"),
 "mb_sporlu": ("MİKROBİYOLOJİ", "Anaerop Sporlu Basiller"),
 "mb_chlamydia": ("MİKROBİYOLOJİ", "Chlamydia ve Mycoplasma"),
 "mb_rickettsia": ("MİKROBİYOLOJİ", "Rickettsia ve Nocardia"),
 "mb_borrelia": ("MİKROBİYOLOJİ", "Borrelia ve Leptospira"),
}
MB_ORDER = ["mb_ozet", "mb_enterik", "mb_salmonella", "mb_lab", "mb_anaerob_gn", "mb_kivrik", "mb_kucuk",
            "mb_nonferm", "mb_neisseria", "mb_anaerop", "mb_sporlu", "mb_chlamydia", "mb_rickettsia", "mb_borrelia"]
# kitap kodu -> (dosya adı, başlık, desteler, json glob'ları)
BOOKS = {k: (f"{k}", DECKS[k][1], [k], [f"{k}_part*.json"]) for k in DECKS if not k.startswith("mb_")}
BOOKS["mb"] = ("mikrobiyoloji", "GİS Mikrobiyolojisi (Hayati Hoca)", MB_ORDER, ["mb1_part*.json", "mb2_part*.json", "mb3_part*.json", "mb4_part*.json", "mb4a_part*.json", "mb4b_part*.json", "mb4c_part*.json", "mbA_part*.json", "mbB_part*.json", "mbC_part*.json"])

for _k, _g in (("mb_ozet", "mbA"), ("mb_enterik", "mbB"), ("mb_salmonella", "mbC"), ("mb_neisseria", "mbN"), ("mb_sporlu", "mbS")):
    BOOKS[_k] = (_k, DECKS[_k][1], [_k], [f"{_g}_part*.json"])

for _k in DECKS:
    if _k.startswith("mb_") and _k not in BOOKS:
        BOOKS[_k] = (_k, DECKS[_k][1], [_k], ["_yok_.json"] if _k == "mb_nonferm" else [f"{_k}_part*.json"])

MOTTO = ["Bugün anlamadığın bir konu, yarın tekrar baktığında yerine oturacak. Kendine o zamanı tanı.",
         "Her doğru cevap bir tuğla; sınav günü duvar kendiliğinden yükselir.",
         "Yanlışların, bir sonraki doğrunun haritasıdır.",
         "Az ama her gün: tekrar, hafızanın en sadık dostudur.",
         "Slayttaki her altı çizili satır, sınavda bir soru olabilir."]

TAGTXT = {"tus": "(ÖSYM TUS'ta sorulmuş soru)", "fakulte": "(Fakülte komite sınavında sorulmuş)",
          "banka": "(Soru bankasından)", "slayt": "(Komite slaytından)"}

def U(s):  # Türkçe büyük harf
    return s.replace("i", "İ").replace("ı", "I").upper()

class Book:
    def __init__(self, path, head):
        self.c = canvas.Canvas(path, pagesize=(W, H)); self.head = head
        self.page = 0; self.off = 0; self.col = 0; self.y = TOP
    # ---------------------------------------------------- sayfa
    def new_page(self, header=True):
        if self.page: self.c.showPage()
        self.page += 1; self.col = 0; self.y = TOP
        c = self.c
        if header:
            c.setFillColorRGB(*INK); x = draw(c, M, H - 26, f"{self.page + self.off} ", "LSB", 7.5)
            c.setFillColorRGB(*RED); x = draw(c, x, H - 26, "◀ ", "LSB", 7.5)
            draw(c, x, H - 26, self.head, "LSB", 6.8)
            c.setStrokeColorRGB(*INK); c.setLineWidth(0.6); c.line(M, H - 31, W - M, H - 31)
    def x(self): return M + self.col * (CW + GAP)
    def need(self, h):
        if self.y - h < BOT:
            if self.col == 0: self.col = 1; self.y = self.top_now
            else: self.new_page(); self.top_now = TOP
    top_now = TOP
    def full_width_break(self, h, force=False):
        """tam genişlik blok için: yeni sayfa ya da mevcut sayfanın altı (sütun 0 ise)"""
        if force or self.col == 1 or self.y - h < BOT + 120: self.new_page()
        self.top_now = TOP
    # ---------------------------------------------------- metin
    def para(self, segs, size=8.2, ld=10.6, indent=0, justify=True, lead=None, width=None):
        width = (width or CW) - indent
        toks = [(w, fn, col) for t, fn, col in segs for w in t.split()]
        sp = pdfmetrics.stringWidth(" ", "LS", size)
        lines, cur, cw = [], [], 0
        for w, fn, col in toks:
            ww = tw(w, fn, size)
            if cur and cw + sp + ww > width: lines.append(cur); cur, cw = [], 0
            cur.append((w, fn, col)); cw += (sp if len(cur) > 1 else 0) + ww
        if cur: lines.append(cur)
        c = self.c
        for i, ln in enumerate(lines):
            self.need(ld); x = self.x()
            if i == 0 and lead:
                c.setFillColorRGB(*lead[2]); draw(c, x + indent - lead[3], self.y - 8, lead[0], lead[1], size)
            raw = sum(tw(w, fn, size) for w, fn, _ in ln)
            last = i == len(lines) - 1
            gap = sp if (last or len(ln) == 1 or not justify) else (width - raw) / (len(ln) - 1)
            cx = x + indent
            for w, fn, col in ln:
                c.setFillColorRGB(*col); cx = draw(c, cx, self.y - 8, w, fn, size) + gap
            self.y -= ld

    @staticmethod
    def rich(text, base="LS", bold="LSB", color=INK, bcolor=None):
        segs = []
        for i, part in enumerate(re.split(r"\*\*", text or "")):
            if part: segs.append((part, bold if i % 2 else base, (bcolor or color) if i % 2 else color))
        return segs

    def para_h(self, segs, size, ld, indent=0, width=None):
        width = (width or CW) - indent
        toks = [(w, fn) for t, fn, _ in segs for w in t.split()]
        sp = pdfmetrics.stringWidth(" ", "LS", size); n, cw = 1, 0
        for w, fn in toks:
            ww = tw(w, fn, size)
            if cw and cw + sp + ww > width: n += 1; cw = ww
            else: cw += (sp if cw else 0) + ww
        return n * ld

    def slides_section(self, deck):
        """önce tüm ders slaytları: baştan sona sarı fosfor + 4 renk altçizgi (slayt no = PDF sayfa no)"""
        n = len(slss.words(deck)); c = self.c
        for p in range(1, n + 1):
            path, pw, ph = slss.slide_full(deck, p)
            c.setPageSize((pw, ph)); c.drawImage(ImageReader(path), 0, 0, pw, ph)
            c.showPage()
        c.setPageSize((W, H)); self.off = n

    # ---------------------------------------------------- kart bölümü (SORULAR)
    CTAG = {"tus": "TUS", "fakulte": "Komite", "banka": "Banka", "slayt": "Slayt"}
    def cards_section(self, title, items, start=1):
        """items: [q]; iki sütun kart, doğru şık işaretsiz (cevaplar en sonda). -> [(no,q)]"""
        c = self.c; out = []; TEAL = (0.16, 0.45, 0.45)
        def page():
            self.new_page(header=False); c.setFillColorRGB(*NAVY); c.rect(0, H - 62, W, 62, stroke=0, fill=1)
            c.setFillColorRGB(1, 1, 1); x = draw(c, M, H - 40, f"SORULAR – {title}", "LSB", 15)
            c.setFillColorRGB(0.55, 0.85, 0.9); draw(c, x + 8, H - 40, f"{len(items)} soru", "LSB", 8)
            c.setFillColorRGB(*INK); draw(c, M, H - 78, "Her soruda tek doğru cevap vardır. Önce kendin çöz; cevaplar ve açıklamalar kitabın en sonundaki CEVAP ANAHTARI'nda.", "LS", 7.4)
            self.col = 0; self.y = H - 92
        page(); y = [self.y, self.y]; col = 0
        for i, q in enumerate(items):
            n = start + i; tg = self.CTAG.get(q.get("tag", "slayt"), "Slayt"); pw = tw(tg, "LSB", 7) + 10
            stem = wrap(f"{n}. {q['stem']}", "LSB", 8.8, CW - 16 - pw - 4)
            opts = [wrap(f"{'ABCDE'[k]}) {o}", "LS", 8.2, CW - 22) for k, o in enumerate(q["o"][:5])]
            h = 10 + 11.5 * len(stem) + 3 + sum(10.4 * len(o) for o in opts) + 8
            if y[col] - h < BOT:
                if col == 0: col = 1
                else: page(); y = [self.y, self.y]; col = 0
                if y[col] - h < BOT: page(); y = [self.y, self.y]; col = 0
            x = M + col * (CW + GAP); top = y[col]
            c.setStrokeColorRGB(0.78, 0.80, 0.86); c.setLineWidth(0.7); c.setFillColorRGB(1, 1, 1)
            c.roundRect(x, top - h, CW, h, 5, stroke=1, fill=1)
            c.setFillColorRGB(*TEAL); c.roundRect(x + 8, top - 18, pw, 11, 2.5, stroke=0, fill=1)
            c.setFillColorRGB(1, 1, 1); draw(c, x + 13, top - 15.6, tg, "LSB", 7)
            yy = top - 15.6; c.setFillColorRGB(*INK)
            for k, ln in enumerate(stem):
                draw(c, x + 8 + (pw + 4 if k == 0 else 0), yy, ln, "LSB", 8.8); yy -= 11.5
            yy -= 1.5
            for o in opts:
                for k, ln in enumerate(o):
                    draw(c, x + 10 + (0 if k == 0 else 11), yy, ln, "LS", 8.2); yy -= 10.4
            y[col] = top - h - 7; out.append((n, q))
        return out

    # ---------------------------------------------------- bölüm açılışı
    def section(self, title, count, desc, motto, sub=None, force=False):
        self.full_width_break(110, force)
        c = self.c; y = self.y - 4
        c.setFillColorRGB(*RED)
        t = U(title); fs = 17
        while tw(t, "LSB", fs) > W - 2 * M - 10 and fs > 10: fs -= 0.5
        lines = wrap(t, "LSB", fs, (W - 2 * M) * 0.62) if fs <= 12 else [t]
        if tw(t, "LSB", fs) > (W - 2 * M) * 0.62: lines = wrap(t, "LSB", min(fs, 14), (W - 2 * M) * 0.62); fs = min(fs, 14)
        for ln in lines:
            draw(c, M, y - fs, ln, "LSB", fs); y -= fs + 3
        c.setFillColorRGB(*GRAY); draw(c, M, y - 10, f"{count} SORU" + (f" · {sub}" if sub else ""), "LSB", 7.5)
        dx = M + (W - 2 * M) * 0.64; dy = self.y - 12
        c.setFillColorRGB(*INK)
        for ln in wrap(desc, "LS", 7.8, W - M - dx):
            draw(c, dx, dy, ln, "LS", 7.8); dy -= 10
        y = min(y - 16, dy - 4)
        c.setStrokeColorRGB(*RED); c.setLineWidth(1.4); c.line(M, y, W - M, y)
        # motto kutusu
        y -= 12; bh = 26
        c.setFillColorRGB(*QBG); c.rect(M + 30, y - bh, W - 2 * M - 60, bh, stroke=0, fill=1)
        c.setFillColorRGB(*NAVY); c.rect(M + 30, y - bh, 2.6, bh, stroke=0, fill=1)
        draw(c, M + 42, y - bh / 2 - 3, motto, "LSI", 8.2)
        self.y = y - bh - 18; self.top_now = self.y

    # ---------------------------------------------------- soru
    def question(self, n, q, full=True):
        c = self.c
        num = f"{n}."; ind = 26
        stem = [(q["stem"], "LSB", RED)]
        if q.get("src") and q.get("tag") != "slayt": stem.append((f" ({q['src']})", "LS", GRAY))
        h0 = self.para_h(stem, 8.6, 11, indent=ind)
        self.need(h0 + 14 + 5 * 11 + (40 if full else 0))
        y0 = self.y
        c.setFillColorRGB(*RED); draw(c, self.x(), self.y - 8, num, "LSB", 8.6)
        self.para(stem, 8.6, 11, indent=ind, justify=False)
        # etiket
        tg = TAGTXT.get(q.get("tag", "slayt"), TAGTXT["slayt"])
        self.need(14); x = self.x() + 8; wdt = tw(tg, "LSB", 6.8) + 8
        c.setFillColorRGB(*PINK); c.rect(x, self.y - 11, wdt, 11, stroke=0, fill=1)
        c.setFillColorRGB(*INK); draw(c, x + 4, self.y - 8.2, tg, "LSB", 6.8); self.y -= 16
        # şıklar
        for i, o in enumerate(q["o"][:5]):
            L = "ABCDE"[i]
            self.para([(o, "LS", RED)], 8.4, 10.6, indent=18, justify=False, lead=(f"{L})", "LSB", RED, 12))
        self.y -= 4
        if not full:
            self.y -= 4
            c.setStrokeColorRGB(0.78, 0.80, 0.86); c.setLineWidth(0.6)
            c.roundRect(self.x() - 4, self.y, CW + 8, y0 - self.y + 4, 4)
            self.y -= 12; return
        self.explain(q)

    def explain(self, q):
        c = self.c; a = q["a"]; ai = "ABCDE".index(a) if a in "ABCDE" else 0
        corr = q["o"][ai]; why = q.get("why", "")
        pre = [] if slss.fold(re.sub(r"\W", "", why))[:12] == slss.fold(re.sub(r"\W", "", corr))[:12] else [(corr.rstrip(".") + ": ", "LSB", INK)]
        self.para([("▸ ", "LSB", INK)] + pre + self.rich(why), 8.2, 10.6, indent=8)
        self.y -= 3
        for L, why in (q.get("x") or {}).items():
            if L not in "ABCDE" or L == a: continue
            li = "ABCDE".index(L)
            if li >= len(q["o"]): continue
            self.para([(q["o"][li], "LSB", INK), (" – " + why, "LS", INK)], 7.2, 9.2, indent=18,
                      lead=("×", "LSB", INK, 9))
        if q.get("trap"):
            self.y -= 2
            t = re.sub(r"^\s*Tuzak:\s*", "", q["trap"])
            self.para([("⚠ Tuzak: ", "LSB", TRAP), (t, "LS", TRAP)], 7.6, 9.8, indent=8, justify=False)
        # SS
        self.y -= 6
        self.slide(q)
        # akılda kalsın
        if q.get("akilda"):
            self.akilda(q["akilda"])
        self.need(14)
        draw(self.c, self.x() + 8, self.y - 8, f"Doğru cevap: {a}", "LSBI", 8.4); self.y -= 30

    def slide(self, q):
        try:
            path, pg, sc = slss.shot(q["deck"], int(q["p"]), q.get("hl", ""))
        except Exception as e:
            print("SS hata:", q.get("deck"), q.get("p"), e); return
        iw = CW - 8; ir = ImageReader(path); w0, h0 = ir.getSize()
        ih = iw * h0 / w0
        if ih > 190: ih = 190; iw2 = ih * w0 / h0
        else: iw2 = iw
        cap = 13
        self.need(ih + cap + 4)
        x = self.x() + 8 + (iw - iw2) / 2; c = self.c
        c.drawImage(ir, x, self.y - ih, iw2, ih)
        c.setStrokeColorRGB(0.8, 0.8, 0.8); c.setLineWidth(0.4); c.rect(x, self.y - ih, iw2, ih)
        self.y -= ih
        c.setFillColorRGB(*CRIMSON); c.rect(self.x() + 8, self.y - cap, iw, cap, stroke=0, fill=1)
        c.setFillColorRGB(1, 1, 1)
        t = f"{DECKS[q['deck']][1]} – slayt {pg} · bu PDF'te sayfa {pg}"
        while tw(t, "LSB", 7.2) > iw - 6: t = t[:-2]
        c.setFont("LSB", 7.2); x0 = self.x() + 8 + (iw - tw(t, "LSB", 7.2)) / 2
        draw(c, x0, self.y - cap + 4, t, "LSB", 7.2)
        self.y -= cap + 6

    def akilda(self, text):
        segs = [("Akılda kalsın (slayttan): ", "LSB", NAVY)] + self.rich(text)
        h = self.para_h(segs, 7.8, 10, indent=0, width=CW - 30) + 12
        self.need(h + 4)
        c = self.c; x = self.x() + 8; y0 = self.y
        c.setStrokeColorRGB(*NAVY); c.setLineWidth(0.8); c.rect(x, y0 - h, CW - 8, h)
        # hedef simgesi
        cx, cy = x + 9, y0 - 10.5
        for r, col in ((4.2, RED), (2.8, (1, 1, 1)), (1.5, RED)):
            c.setFillColorRGB(*col); c.circle(cx, cy, r, stroke=0, fill=1)
        self.y -= 4
        self.para(segs, 7.8, 10, indent=24 - 8 + 8, width=CW - 6, justify=False)
        self.y = y0 - h - 8

    # ---------------------------------------------------- cevap anahtarı
    def answer_key(self, items):
        """items: [(no, q)]"""
        self.new_page(); self.top_now = TOP; c = self.c
        c.setFillColorRGB(*RED); draw(c, M, self.y - 18, "CEVAP ANAHTARI", "LSB", 17)
        c.setFillColorRGB(*GRAY); draw(c, M, self.y - 30, f"Deneme bölümü · {len(items)} soru · açıklama ve slayt referansıyla", "LS", 7.8)
        y = self.y - 38; c.setStrokeColorRGB(*RED); c.setLineWidth(1.4); c.line(M, y, W - M, y)
        # ızgara
        y -= 10; cols = 10; cw = (W - 2 * M) / cols; ch = 15
        for r0 in range(0, len(items), cols):
            if y - ch < BOT:
                self.new_page(); y = self.y
            for cc, (n, q) in enumerate(items[r0:r0 + cols]):
                x = M + cc * cw
                c.setStrokeColorRGB(*NAVY); c.setLineWidth(0.6); c.roundRect(x + 1.5, y - ch + 2, cw - 3, ch - 3, 3)
                c.setFillColorRGB(*NAVY); t = f"{n}-{q['a']}"
                draw(c, x + (cw - tw(t, "LSB", 7.6)) / 2, y - ch + 6, t, "LSB", 7.6)
            y -= ch
        self.y = y - 14; self.top_now = self.y
        for n, q in items:
            a = q["a"]; ai = "ABCDE".index(a) if a in "ABCDE" else 0
            lab = f"{n}-{a}"; ref = f"[{DECKS[q['deck']][1]}, slayt {q['p']}] "
            segs = [(lab + "  ", "LSB", RED), (q["o"][ai] + ": ", "LSB", INK)] + self.rich(q.get("why", "")) + [(ref, "LSI", GRAY)]
            self.para(segs, 7.4, 9.4, justify=False); self.y -= 4

    def save(self): self.c.showPage(); self.c.save()

# ------------------------------------------------------------------------------------------
def load(globs):
    qs = []
    for g in globs:
        for fn in sorted(glob.glob(os.path.join(ROOT, "qb", "proto", g)), key=lambda s: int(re.findall(r"part(\d+)", s)[0]) if re.findall(r"part(\d+)", s) else 0):
            try: qs += json.load(open(fn, encoding="utf-8"))
            except Exception as e: print("JSON hata", fn, e)
    ok = []
    for q in qs:
        if len(q.get("o", [])) == 5 and q.get("a") in list("ABCDE") and q.get("deck") in DECKS and q.get("stem"):
            ok.append(q)
    # tekrar ayıkla (aynı kök)
    seen, out = set(), []
    for q in ok:
        k = slss.fold(re.sub(r"\W", "", q["stem"]))[:90]
        if k in seen: continue
        seen.add(k); out.append(q)
    return out

def build(code):
    fname, title, decks, globs = BOOKS[code]
    qs = load(globs)
    full = {d: [q for q in qs if q["deck"] == d and q.get("sec") != "practice"] for d in decks}
    prac = {d: [q for q in qs if q["deck"] == d and q.get("sec") == "practice"] for d in decks}
    for d in decks: full[d].sort(key=lambda q: int(q.get("p", 0))); prac[d].sort(key=lambda q: int(q.get("p", 0)))
    nf = sum(map(len, full.values())); npr = sum(map(len, prac.values()))
    ders = DECKS[decks[0]][0]
    head = f"{ders} · {U(title)} · SLAYT SORULARI + ÇIKMIŞLAR"
    out = os.path.join(ROOT, "out", f"SORU_{fname}.pdf")
    b = Book(out, head)
    for d in decks:
        if os.path.exists(os.path.join(slss.SLIDES, d + ".pdf")): b.slides_section(d)
    # kapak
    b.new_page(header=True); c = b.c
    y = H - 170
    c.setFillColorRGB(*RED);
    for ln in wrap(title, "LSB", 26, W - 2 * M - 40):
        draw(c, M + 20, y, ln, "LSB", 26); y -= 32
    c.setFillColorRGB(*INK); draw(c, M + 20, y - 4, f"{ders} · Arel Üniversitesi Tıp · Dönem II · 3. Ders Kurulu (GİS)", "LSB", 10)
    y -= 26
    info = (f"{nf} soru her sorunun altında açıklama, çeldirici analizi ve ilgili ders slaytı (cevap sarı fosfor, "
            f"lacivert ok ve kırmızı alt çizgiyle) · ardından {npr} soruluk deneme bölümü, cevap anahtarı en sonda.")
    for ln in wrap(info, "LS", 9.5, W - 2 * M - 40):
        draw(c, M + 20, y, ln, "LS", 9.5); y -= 13
    y -= 10
    tus_n = sum(1 for q in qs if q.get("tag") == "tus"); fak_n = sum(1 for q in qs if q.get("tag") == "fakulte")
    ban_n = sum(1 for q in qs if q.get("tag") == "banka")
    c.setFillColorRGB(*GRAY)
    for ln in [f"Kaynaklar: ders slaytları · Arel fakülte çıkmışları ({fak_n}) · ÖSYM TUS ({tus_n}) · soru bankaları ({ban_n})",
               "Slaytın dışına çıkan soru alınmamıştır."]:
        draw(c, M + 20, y, ln, "LS", 8.5); y -= 12
    y -= 16
    c.setFillColorRGB(*RED); draw(c, M + 20, y, "İÇİNDEKİLER", "LSB", 11); y -= 16
    for d in decks:
        if not full[d] and not prac[d]: continue
        c.setFillColorRGB(*INK); draw(c, M + 30, y, DECKS[d][1], "LS", 9)
        t = f"{len(full[d])} + {len(prac[d])} soru"; draw(c, W - M - 20 - tw(t, "LS", 9), y, t, "LS", 9); y -= 13
        if y < 80: break
    # bölüm 1
    n = 0
    for k, d in enumerate(decks):
        if not full[d]: continue
        b.section(DECKS[d][1], len(full[d]), "Her sorunun altında doğru şıkkın nedeni, çeldiricilerin analizi, slayt görüntüsü (sarı fosfor + ok) ve 'Akılda kalsın' kutusu. Kişisel çalışma derlemesidir; paylaşmayınız.",
                  MOTTO[k % len(MOTTO)], sub="SS'li · açıklamalı", force=(n == 0))
        for q in full[d]:
            n += 1; b.question(n, q, full=True)
    # bölüm 2 — deneme (kart formatı, cevap anahtarı sonda)
    items = []
    for d in decks:
        if prac[d]: items += b.cards_section(DECKS[d][1], prac[d], start=len(items) + 1)
    if items: b.answer_key(items)
    b.save()
    print(f"{out}: {nf} full + {npr} deneme, {b.page} sayfa, {os.path.getsize(out)/1e6:.1f} MB")
    return out

if __name__ == "__main__":
    for code in sys.argv[1:]: build(code)
