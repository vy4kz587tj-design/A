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
W, H = 468.0, 667.0
M, GAP = 22, 14
CW = (W - 2 * M - GAP) / 2
TOP = H - 40; BOT = 34
LW, LH, LM = 960.0, 540.0, 30.0

RED = (0.78, 0.06, 0.18); BORDO = (0.66, 0.09, 0.17); CRIMSON = (0.78, 0.06, 0.18); NAVY = (0.10, 0.16, 0.42)
INK = (0.08, 0.08, 0.08); GRAY = (0.42, 0.42, 0.42); PINK = (0.98, 0.86, 0.87)
TRAP = (0.70, 0.36, 0.02); QBG = (0.93, 0.94, 0.97); GREEN = (0.10, 0.50, 0.22)

DECKS = {
 "k1_an_thorax": ("ANATOMİ", "Thorax Duvarı ve Anatomisi"),
 "k1_an_kalp": ("ANATOMİ", "Kalbin Dış Yüzü, Boşlukları ve Kapakları"),
 "k1_an_kalp2": ("ANATOMİ", "Kalbin İzdüşümü, Duvarı, Pericardium ve İletim Sistemi"),
 "k1_an_kalp3": ("ANATOMİ", "Koroner Dolaşım, Kalp Venleri ve Büyük Damarlar"),
 "k1_an_fetal": ("ANATOMİ", "Fetal Dolaşım ve Konjenital Kalp Anomalileri"),
 "k1_an_arter1": ("ANATOMİ", "Arterler 1 (Aorta, Baş ve Boyun)"),
 "k1_an_arter2": ("ANATOMİ", "Arterler 2 (Üst Ekstremite, Göğüs ve Karın)"),
 "k1_an_arter3": ("ANATOMİ", "Arterler 3 (Pelvis ve Alt Ekstremite)"),
 "k1_an_ven": ("ANATOMİ", "Venler"),
 "k1_an_lenf": ("ANATOMİ", "Lenfatik Dolaşım"),
 "an_agiz": ("ANATOMİ", "Ağız ve Tükürük Bezleri Anatomisi"),
 "an_dil": ("ANATOMİ", "Dil ve Diş Anatomisi"),
 "an_pharynx": ("ANATOMİ", "Pharynx ve Oesophagus Anatomisi"),
 "an_karin": ("ANATOMİ", "Karın Kasları ve İnguinal Kanal"),
 "an_mide": ("ANATOMİ", "Mide Anatomisi"),
 "an_karaciger": ("ANATOMİ", "Karaciğer ve Safra Kesesi Anatomisi"),
 "an_bagirsak": ("ANATOMİ", "Bağırsaklar Anatomisi"),
 "bk_karb": ("BİYOKİMYA", "Karbonhidrat Metabolizması"),
 "bk_hemostaz": ("BİYOKİMYA", "Hemostaz"),
 "k1_mb_konak1": ("MİKROBİYOLOJİ", "Konak-Parazit İlişkileri I"),
 "k1_mb_konak2": ("MİKROBİYOLOJİ", "Konak-Parazit İlişkileri II"),
 "k1_mb_mikrobiyota1": ("MİKROBİYOLOJİ", "Mikrobiyota I"),
 "k1_mb_mikrobiyota2": ("MİKROBİYOLOJİ", "Mikrobiyota II"),
 "k1_mb_coryne": ("MİKROBİYOLOJİ", "Aerop Sporsuz Gram Pozitif Çomaklar"),
 "k1_mb_bacillus": ("MİKROBİYOLOJİ", "Aerop Sporlu Gram Pozitif Çomak"),
 "k1_mb_staf": ("MİKROBİYOLOJİ", "Stafilokoklar"),
 "k1_mb_strep": ("MİKROBİYOLOJİ", "Streptokoklar"),
 "k1_mb_lab": ("MİKROBİYOLOJİ", "Laboratuvar Araç ve Gereçleri"),
 "hi_tukpank": ("HİSTOLOJİ", "Tükürük Bezleri ve Pankreas Histolojisi"),
 "hi_sindirim": ("HİSTOLOJİ", "Ağız ve Bağlantılı Yapılar Histolojisi"),
 "hi_ozmide": ("HİSTOLOJİ", "Özefagus ve Mide Histolojisi"),
 "hi_kcsafra": ("HİSTOLOJİ", "Karaciğer ve Safra Kesesi Histolojisi"),
 "hi_gelisim": ("HİSTOLOJİ", "Sindirim Sisteminin Gelişimi"),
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
 "k1_hi_kalpdamar": ("HİSTOLOJİ", "Kalp ve Damar Histolojisi"),
 "k1_hi_dolasim": ("HİSTOLOJİ", "Dolaşım Sisteminin Histolojisi"),
 "k1_hi_kan": ("HİSTOLOJİ", "Kan Dokusu ve Hematopoez"),
 "k1_hi_hemato": ("HİSTOLOJİ", "Hematopoez"),
 "k1_em_kalpgel": ("EMBRİYOLOJİ", "Kalbin Gelişimi"),
 "k1_em_damargel": ("EMBRİYOLOJİ", "Damarların Gelişimi"),
 "k1_fz_kalpkas": ("FİZYOLOJİ", "Kalp Kası Fizyolojisi"),
 "k1_fz_kalpkas2": ("FİZYOLOJİ", "Kalp Kasının Fizyolojik Özellikleri"),
 "k1_fz_giris": ("FİZYOLOJİ", "Dolaşım Fizyolojisine Giriş"),
 "k1_fz_arterbasinc": ("FİZYOLOJİ", "Arteriyel Basınç"),
 "k1_fz_kapak": ("FİZYOLOJİ", "Kalp Kapakları ve Kalp Sesleri"),
 "k1_fz_sesler": ("FİZYOLOJİ", "Kalp Sesleri"),
 "k1_fz_debi": ("FİZYOLOJİ", "Kalp Debisi ve Etkileyen Faktörler"),
 "k1_fz_mikro": ("FİZYOLOJİ", "Mikrodolaşım ve Lenfatik Sistem"),
 "k1_fz_lokal": ("FİZYOLOJİ", "Kan Akımının Lokal Kontrolü"),
 "k1_fz_basincreg": ("FİZYOLOJİ", "Kan Basıncının Kısa Süreli Regülasyonu"),
 "k1_fz_siklus": ("FİZYOLOJİ", "Kalp Siklusu"),
 "k1_fz_duzen": ("FİZYOLOJİ", "Kalp Faaliyetinin Düzenlenmesi"),
 "k1_fz_ekg": ("FİZYOLOJİ", "EKG"),
 "k1_fz_ekgyorum": ("FİZYOLOJİ", "EKG Yorumlaması"),
 "k1_fz_uzunbasinc": ("FİZYOLOJİ", "Kan Basıncının Uzun Süreli Regülasyonu"),
 "k1_fz_koroner": ("FİZYOLOJİ", "Koroner Dolaşım"),
 "k1_fz_serebral": ("FİZYOLOJİ", "Serebral Dolaşım"),
 "k1_fz_ozeldolasim": ("FİZYOLOJİ", "Özel Dolaşım Bölgeleri"),
 "k1_fz_kangrup": ("FİZYOLOJİ", "Kan Grupları"),
 "k1_fz_pihtilasma": ("FİZYOLOJİ", "Trombositler ve Pıhtılaşma"),
 "k1_fz_kanbilesim": ("FİZYOLOJİ", "Kanın Bileşimi ve Görevleri"),
 "k1_fz_iltihap": ("FİZYOLOJİ", "İltihap"),
 "k1_bf_biyoelektrik": ("BİYOFİZİK", "Kalpte Biyoelektrik Olaylar ve EKG"),
 "k1_bf_kalpelektrik": ("BİYOFİZİK", "Kalpteki Biyoelektrik Olaylar"),
 "k1_bf_dolasimdin": ("BİYOFİZİK", "Dolaşım Dinamiği"),
}
MB_ORDER = ["mb_ozet", "mb_enterik", "mb_salmonella", "mb_lab", "mb_anaerob_gn", "mb_kivrik", "mb_kucuk",
            "mb_nonferm", "mb_neisseria", "mb_anaerop", "mb_sporlu", "mb_chlamydia", "mb_rickettsia", "mb_borrelia"]
# kitap kodu -> (dosya adı, başlık, desteler, json glob'ları)
BOOKS = {k: (f"{k}", DECKS[k][1], [k], [f"{k}_part*.json", f"{k}_bank*.json"]) for k in DECKS if not k.startswith("mb_")}
BOOKS["mb"] = ("mikrobiyoloji", "GİS Mikrobiyolojisi (Hayati Hoca)", MB_ORDER, ["mb1_part*.json", "mb2_part*.json", "mb3_part*.json", "mb4_part*.json", "mb4a_part*.json", "mb4b_part*.json", "mb4c_part*.json", "mbA_part*.json", "mbB_part*.json", "mbC_part*.json"])

for _k, _g in (("mb_ozet", "mbA"), ("mb_enterik", "mbB"), ("mb_salmonella", "mbC"), ("mb_neisseria", "mbN"), ("mb_sporlu", "mbS")):
    BOOKS[_k] = (_k, DECKS[_k][1], [_k], [f"{_g}_part*.json", f"{_k}_part*.json", f"{_k}_bank*.json"])

for _k in DECKS:
    if _k.startswith("mb_") and _k not in BOOKS:
        BOOKS[_k] = (_k, DECKS[_k][1], [_k], [f"{_k}_part*.json", f"{_k}_bank*.json"])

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
            c.setFillColorRGB(*INK); x = draw(c, M, H - 24, self.head, "LSB", 7.2)
            c.setFillColorRGB(*RED); draw(c, x, H - 24, getattr(self, "head2", ""), "LSB", 7.2)
            c.setStrokeColorRGB(*INK); c.setLineWidth(0.6); c.line(M, H - 30, W - M, H - 30)
            n = str(self.page); nw = tw(n, "LSB", 7.5); tx = (W - nw) / 2
            c.setFillColorRGB(*INK); draw(c, tx, 15, n, "LSB", 7.5); c.setLineWidth(0.5)
            c.line(M, 18, tx - 10, 18); c.line(tx + nw + 10, 18, W - M, 18)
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
                c.setFillColorRGB(*col[:3]); x1 = draw(c, cx, self.y - 8, w, fn, size)
                if len(col) > 3:  # Meditus: olumsuz kelime altı çizili
                    c.setStrokeColorRGB(*col[:3]); c.setLineWidth(0.6); c.line(cx, self.y - 9.6, x1, self.y - 9.6)
                cx = x1 + gap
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
            _npg = len(slss.words(deck)); _dpi = 100 if _npg > 85 else (125 if _npg > 60 else 170)
            path, pw, ph = slss.slide_full(deck, p, _dpi)
            c.setPageSize((pw, ph)); c.drawImage(ImageReader(path), 0, 0, pw, ph)
            c.showPage()
        c.setPageSize((W, H)); self.off = n

    # ---------------------------------------------------- yatay sayfa (kart / anahtar)
    def lpage(self, band, sub):
        c = self.c
        if self.page: c.showPage()
        self.page += 1; self.lp = getattr(self, "lp", 0) + 1; c.setPageSize((LW, LH))
        c.setFillColorRGB(0.09, 0.13, 0.27); c.rect(0, LH - 40, LW, 40, stroke=0, fill=1)
        c.setFillColorRGB(1, 1, 1); x = draw(c, LM, LH - 26, band, "LSB", 15)
        c.setFillColorRGB(0.45, 0.82, 0.88); draw(c, x + 8, LH - 26, sub, "LSB", 7.5)
        c.setFillColorRGB(*GRAY); draw(c, LW - LM - 30, 12, f"Sayfa {self.lp}", "LS", 6)
    CTAG = {"tus": "TUS", "fakulte": "Komite", "banka": "Banka", "kitap": "Kitap", "slayt": "Slayt"}
    def cards_section(self, title, items, start=1):
        c = self.c; out = []; TEAL = (0.10, 0.48, 0.48); cw = (LW - 2 * LM - 24) / 2; self.lp = 0
        def page():
            self.lpage(f"SORULAR – {title}", f"{len(items)} soru")
            c.setFillColorRGB(*INK); draw(c, LM, LH - 54, "Her soruda tek doğru cevap vardır. Önce kendin çöz; cevaplar ve açıklamalar en sondaki CEVAP ANAHTARI'nda.", "LS", 7)
            return [LH - 64, LH - 64]
        y = page(); col = 0
        for i, q in enumerate(items):
            n = start + i; tg = self.CTAG.get(q.get("tag", "slayt"), "Slayt"); pw = tw(tg, "LSB", 6.5) + 9
            stem = wrap(f"{n}. {q['stem']}", "LSB", 8.6, cw - 16 - pw - 4)
            opts = [wrap(f"{o}", "LS", 8.2, cw - 30) for o in q["o"][:5]]
            h = 9 + 11 * len(stem) + 3 + sum(10.6 * len(o) for o in opts) + 8
            if y[col] - h < 24:
                col += 1
                if col > 1: y = page(); col = 0
            x = LM + col * (cw + 24); top = y[col]
            c.setStrokeColorRGB(0.80, 0.82, 0.86); c.setLineWidth(0.7); c.setFillColorRGB(1, 1, 1)
            c.roundRect(x, top - h, cw, h, 4, stroke=1, fill=1)
            c.setFillColorRGB(*TEAL); c.roundRect(x + 7, top - 16, pw, 10, 2, stroke=0, fill=1)
            c.setFillColorRGB(1, 1, 1); draw(c, x + 11.5, top - 13.6, tg, "LSB", 6.5)
            yy = top - 14.2; c.setFillColorRGB(*INK)
            for k, ln in enumerate(stem):
                draw(c, x + 7 + (pw + 4 if k == 0 else 0), yy, ln, "LSB", 8.6); yy -= 11
            yy -= 2
            for k2, o in enumerate(opts):
                for k, ln in enumerate(o):
                    if k == 0: draw(c, x + 8, yy, "ABCDE"[k2] + ")", "LSB", 8.2)
                    draw(c, x + 21, yy, ln, "LS", 8.2); yy -= 10.6
            y[col] = top - h - 8; out.append((n, q))
        return out

    def answer_key(self, items, title=""):
        c = self.c; self.lp = 0
        self.lpage(f"CEVAP ANAHTARI – {title}", "açıklamalı"); y = LH - 52
        cols = 10; cw = (LW - 2 * LM) / cols; ch = 18
        for r0 in range(0, len(items), cols):
            if y - ch < 30: self.lpage(f"CEVAP ANAHTARI – {title}", "açıklamalı"); y = LH - 52
            for k, (n, q) in enumerate(items[r0:r0 + cols]):
                x = LM + k * cw; c.setStrokeColorRGB(0.10, 0.48, 0.48); c.setLineWidth(0.8)
                c.roundRect(x + 2, y - ch + 2, cw - 4, ch - 3, 4); t = f"{n}-{q['a']}"
                c.setFillColorRGB(*INK); draw(c, x + (cw - tw(t, "LSB", 7.6)) / 2, y - ch + 7.5, t, "LSB", 7.6)
            y -= ch
        y -= 8; colw = (LW - 2 * LM - 24) / 2; col = 0; ys = [y, y]
        for n, q in items:
            t = re.sub(r"\*\*", "", q.get("why", "")).strip()
            ref = f" [slayt {q.get('p','')}]"
            lab = f"{n}-{q['a']}"; lw = tw(lab, "LSB", 7) + 8
            lines = wrap(t + ref, "LSB", 7.2, colw - lw - 6)[:3]; h = 4 + 9.6 * len(lines) + 4
            if ys[col] - h < 26:
                col += 1
                if col > 1:
                    self.lpage(f"CEVAP ANAHTARI – {title}", "açıklamalı"); ys = [LH - 52, LH - 52]; col = 0
            x = LM + col * (colw + 24); yt = ys[col]
            c.setFillColorRGB(0.80, 0.10, 0.12); c.roundRect(x, yt - 12, lw, 11, 2.5, stroke=0, fill=1)
            c.setFillColorRGB(1, 1, 1); draw(c, x + 4, yt - 9.3, lab, "LSB", 7)
            c.setFillColorRGB(*INK)
            for k, ln in enumerate(lines): draw(c, x + lw + 6, yt - 9.3 - 9.6 * k, ln, "LSB", 7.2)
            ys[col] = yt - h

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
    NEG = re.compile(r"(yanlıştır|yanlış|değildir|değil|bulunmaz|yoktur|olamaz|beklenmez|görülmez|yer almaz|içermez|söylenemez|kullanılmaz|etkilemez|gerekmez|yapmaz|olmaz)", re.I)
    def stem_segs(self, stem):
        out = []
        for k, part in enumerate(self.NEG.split(stem)):
            if not part: continue
            if k % 2: out.append((part, "LSB", BORDO + ("U",)))
            else: out.append((part, "LSB", BORDO))
        # kelime bölünmesin: bitişik parçaları birleştir (para kelime kelime böler)
        segs = []
        for t, fn, col in out:
            if segs and not t[:1].isspace() and not segs[-1][0][-1:].isspace() and len(col) == 3 and len(segs[-1][2]) == 3:
                segs[-1] = (segs[-1][0] + t, fn, col)
            else: segs.append((t, fn, col))
        return segs

    def question(self, n, q, full=True):
        c = self.c
        num = f"{n}."; ind = 16
        stem = self.stem_segs(q["stem"])
        if q.get("src") and q.get("tag") != "slayt": stem.append((f" ({q['src']})", "LS", GRAY))
        h0 = self.para_h(stem, 8.4, 10.8, indent=ind)
        self.need(h0 + 14 + 5 * 11 + (40 if full else 0))
        y0 = self.y
        c.setFillColorRGB(*BORDO); draw(c, self.x(), self.y - 8, num, "LSB", 8.4)
        self.para(stem, 8.4, 10.8, indent=ind, justify=True)
        self.y -= 3
        # şıklar: Meditus Anatomi — alt alta, harf kalın bordo, metin bordo
        for i, o in enumerate(q["o"][:5]):
            L = "ABCDE"[i]
            self.para([(o, "LS", BORDO)], 8.2, 10.4, indent=ind + 14, justify=False, lead=(f"{L})", "LSB", BORDO, 13))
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
        self.need(16); c.setFillColorRGB(*INK); draw(c, self.x(), self.y - 9, f"Doğru cevap: {a}", "LSBI", 8.6); self.y -= 15
        self.para(self.rich(why.replace("**", ""), base="LSBI", bold="LSBI"), 8.2, 10.6)
        self.y -= 3
        for L, why in (q.get("x") or {}).items():
            if L not in "ABCDE" or L == a: continue
            li = "ABCDE".index(L)
            if li >= len(q["o"]): continue
            self.para([(q["o"][li] + ";", "LSB", INK), (" " + why, "LS", INK)], 7.6, 9.6, indent=18,
                      lead=("•", "LSB", INK, 9))
        if q.get("trap"):
            self.y -= 2
            t = re.sub(r"^\s*Tuzak:\s*", "", q["trap"])
            self.para([("Dikkat: ", "LSB", BORDO), (t, "LS", INK)], 7.6, 9.8, indent=0, justify=False)
        # SS
        self.y -= 6
        self.slide(q)
        # akılda kalsın
        if q.get("akilda"):
            self.akilda(q["akilda"])
        self.y -= 18

    def slide(self, q):
        try:
            path, pg, sc = slss.shot(q["deck"], int(q["p"]), q.get("hl", ""))
        except Exception as e:
            print("SS hata:", q.get("deck"), q.get("p"), e); return
        iw = CW - 8; ir = ImageReader(path); w0, h0 = ir.getSize()
        ih = iw * h0 / w0
        if ih > 150: ih = 150; iw2 = ih * w0 / h0
        else: iw2 = iw
        cap = 16
        self.need(ih + cap + 4)
        x = self.x() + 8 + (iw - iw2) / 2; c = self.c
        c.drawImage(ir, x, self.y - ih, iw2, ih)
        c.setStrokeColorRGB(*BORDO); c.setLineWidth(0.7); c.roundRect(x, self.y - ih - 11, iw2, ih + 11, 4)
        self.y -= ih
        # Meditus şekil başlığı: koyu bant, beyaz kalın yazı
        c.setFillColorRGB(*BORDO); c.roundRect(x, self.y - 11, iw2, 11, 3, stroke=0, fill=1)
        t = f"Slayt {pg} (PDF sayfa {pg}) — cevap lacivert okla gösterildi"
        c.setFillColorRGB(1, 1, 1); draw(c, x + (iw2 - tw(t, "LSB", 6.2)) / 2, self.y - 8, t, "LSB", 6.2)
        self.y -= 16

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

    def save(self): self.c.showPage(); self.c.save()

# ------------------------------------------------------------------------------------------
# aynı PDF'i paylaşan ya da içinde deste iki kez geçen dersler: (ilk, son) slayt
ARALIK = {"k1_an_kalp": (1, 58), "k1_an_kalp2": (59, 95), "k1_an_kalp3": (96, 152)}

def slaytlar(deck):
    """kitaba basılacak slayt numaraları: destenin aralığı, kopyalar (kopya.py) hariç"""
    import kopya
    a, b = ARALIK.get(deck, (1, len(slss.words(deck)))); kp = kopya.kopyalar(deck)
    return [p for p in range(a, b + 1) if not (p in kp and a <= kp[p] <= b)]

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
    b.head = f"{U(ders)} - " + ("KURUL 1" if decks[0].startswith("k1_") else "SİNDİRİM SİSTEMİ") + " - "; b.head2 = U(title)
    b.new_page(); b.top_now = TOP; n = 0
    for d in decks:
        for q in full[d]:
            n += 1; b.question(n, q, full=True)
    # bölüm 2 — deneme (kart formatı, cevap anahtarı sonda)
    items = []
    for d in decks:
        if prac[d]: items += b.cards_section(DECKS[d][1], prac[d], start=len(items) + 1)
    if items: b.answer_key(items, title)
    b.save()
    print(f"{out}: {nf} full + {npr} deneme, {b.page} sayfa, {os.path.getsize(out)/1e6:.1f} MB")
    return out

if __name__ == "__main__":
    for code in sys.argv[1:]: build(code)
