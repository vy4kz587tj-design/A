#!/usr/bin/env python3
"""Meditus-tarzı soru bankası PDF renderer — referans format.
2 bölüm:
  Bölüm 1: SS'li sorular (soru + şıklar + doğru cevap + açıklama + SS kutusu)
  Bölüm 2: Cevap anahtarlı sorular (sadece soru + şıklar, cevap sonda grid+açıklama)
"""
import json, os, sys, textwrap, re, unicodedata, math
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, Color
from reportlab.lib.utils import simpleSplit

W, H = A4  # 595.28, 841.89

# ── Fonts ──
FONT_DIRS = ["/usr/share/fonts/truetype/liberation", "/usr/share/fonts"]
def find_font(name, patterns):
    for d in FONT_DIRS:
        for p in patterns:
            fp = os.path.join(d, p)
            if os.path.isfile(fp): return fp
    return None

_reg = set()
def reg(name, patterns):
    if name in _reg: return
    fp = find_font(name, patterns)
    if fp:
        pdfmetrics.registerFont(TTFont(name, fp))
        _reg.add(name)

reg("LSR", ["LiberationSans-Regular.ttf", "liberation/LiberationSans-Regular.ttf"])
reg("LSB", ["LiberationSans-Bold.ttf", "liberation/LiberationSans-Bold.ttf"])
reg("LSI", ["LiberationSans-Italic.ttf", "liberation/LiberationSans-Italic.ttf"])
reg("LSBI", ["LiberationSans-BoldItalic.ttf", "liberation/LiberationSans-BoldItalic.ttf"])

# ── Colors — referans Meditus formatı ──
WHITE = HexColor("#FFFFFF")
INK = HexColor("#212121")
GRAY = HexColor("#757575")
LIGHT_GRAY = HexColor("#E0E0E0")
VERY_LIGHT = HexColor("#F5F5F5")

# Banner / header
BANNER_BG = HexColor("#D32F2F")       # kırmızı üst banner (referanstaki gibi)
BANNER_FG = HexColor("#FFFFFF")
BANNER_ACC = HexColor("#FFCDD2")      # açık kırmızı topic adı

# Soru kartı
CARD_BG = HexColor("#FFFFFF")
CARD_BORDER = HexColor("#E0E0E0")
CARD_SHADOW = HexColor("#F0F0F0")

# Doğru cevap
GREEN_BG = HexColor("#C8E6C9")        # yeşil highlight (referanstaki gibi)
GREEN_DARK = HexColor("#2E7D32")
GREEN_CHECK = HexColor("#4CAF50")

# Badge renkleri
BADGE_KOMITE = HexColor("#26A69A")    # teal (referanstaki Komite badge)
BADGE_TUS = HexColor("#D32F2F")       # kırmızı (referanstaki TUS badge)

# Sarı fosfor / underlines
YELLOW_HL = HexColor("#FFFF00")
RED_UL = HexColor("#D32F2F")
BLUE_UL = HexColor("#1565C0")
GREEN_UL = HexColor("#2E7D32")
YELLOW_UL = HexColor("#F9A825")

# SS kutusu
SS_BG = HexColor("#FFF9C4")
SS_BORDER = HexColor("#F9A825")
SS_RED = HexColor("#D32F2F")

# Açıklama
EXPL_BG = HexColor("#FAFAFA")
EXPL_BORDER = HexColor("#BDBDBD")

# Cevap anahtarı
KEY_BADGE = HexColor("#D32F2F")       # kırmızı badge (1-A gibi)
KEY_BG = HexColor("#ECEFF1")          # açıklama kutusu bg
KEY_HEADER_BG = HexColor("#37474F")   # koyu header

# ── Layout ──
ML, MR, MT, MB = 36, 36, 50, 40
PW = W - ML - MR  # printable width
COL_GAP = 14
COL_W = (PW - COL_GAP) / 2  # 2-sütun genişliği

def sw(text, font, size):
    return pdfmetrics.stringWidth(text, font, size)

def wrap(text, font, size, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if sw(test, font, size) <= max_w:
            cur = test
        else:
            if cur: lines.append(cur)
            cur = w
            while sw(cur, font, size) > max_w and len(cur) > 2:
                for i in range(len(cur)-1, 0, -1):
                    if sw(cur[:i], font, size) <= max_w:
                        lines.append(cur[:i])
                        cur = cur[i:]
                        break
                else:
                    break
    if cur: lines.append(cur)
    return lines or [""]

# ════════════════════════════════════════════════════════
# MeditusPDF — Ana renderer sınıfı
# ════════════════════════════════════════════════════════
class MeditusPDF:
    def __init__(self, title, subtitle="", ders="MİKROBİYOLOJİ", konu=""):
        self.buf = BytesIO()
        self.c = canvas.Canvas(self.buf, pagesize=A4)
        self.c.setTitle(title)
        self.c.setAuthor("GİS Komitesi Sınav Hazırlık")
        self.title = title
        self.subtitle = subtitle
        self.ders = ders
        self.konu = konu
        self.page = 0
        self.y = H - MT
        self.qnum_ss = 0     # SS'li soru sayacı
        self.qnum_key = 0    # cevap anahtarlı soru sayacı

    # ── Sayfa yönetimi ──
    def new_page(self, banner=True):
        if self.page > 0:
            self.c.showPage()
        self.page += 1
        self.y = H - MT
        c = self.c
        c.setFillColor(WHITE)
        c.rect(0, 0, W, H, stroke=0, fill=1)
        if banner:
            self._draw_banner()
        self._draw_footer()

    def _draw_banner(self):
        c = self.c
        bh = 22
        c.setFillColor(BANNER_BG)
        c.rect(0, H - bh, W, bh, stroke=0, fill=1)
        c.setFillColor(BANNER_FG)
        c.setFont("LSB", 7.5)
        label = f"{self.ders} - SİNDİRİM SİSTEMİ"
        c.drawString(ML, H - bh + 7, label)
        if self.konu:
            kw = sw(label, "LSB", 7.5)
            c.setFillColor(BANNER_ACC)
            c.setFont("LSB", 7.5)
            c.drawString(ML + kw + 6, H - bh + 7, f" - {self.konu.upper()}")
        self.y = H - bh - 10

    def _draw_footer(self):
        c = self.c
        c.setStrokeColor(LIGHT_GRAY)
        c.setLineWidth(0.5)
        c.line(ML, MB - 5, W - MR, MB - 5)
        c.setFont("LSR", 6.5)
        c.setFillColor(GRAY)
        c.drawCentredString(W / 2, MB - 16, f"Arel Üniversitesi · Dönem II · 3. Ders Kurulu (GİS)")
        c.drawRightString(W - MR, H - 18, f"{self.page}")

    def check_space(self, need):
        if self.y - need < MB + 5:
            self.new_page()
            return True
        return False

    # ════════════════════════════════════════════════════
    # BÖLÜM 1: SS'li Sorular (referans sayfa 63-69 formatı)
    # ════════════════════════════════════════════════════
    def draw_ss_question(self, q, show_answer=True):
        """Tek sütun, soru + şıklar + açıklama + SS kutusu."""
        self.qnum_ss += 1
        c = self.c
        stem = q["stem"]
        opts = q["o"]
        ans = q.get("a", "A")
        expl = q.get("expl", "")
        source = q.get("source", "Slayt")
        topic = q.get("topic", "")

        stem_lines = wrap(stem, "LSB", 9.5, PW - 20)
        expl_lines = wrap(expl, "LSR", 8, PW - 60) if expl else []
        opt_lines_all = []
        for o in opts:
            ol = wrap(o, "LSR", 8.5, PW - 50)
            opt_lines_all.append(ol)

        # Height estimate
        est = len(stem_lines) * 13 + sum(len(ol)*12 for ol in opt_lines_all) + 30
        if show_answer:
            est += 18  # doğru cevap satırı
            est += len(expl_lines) * 11 + 30  # açıklama kutusu
        est += 20  # padding
        self.check_space(min(est, 500))

        # ─── Soru numarası + kaynak ───
        y0 = self.y
        # number
        c.setFont("LSB", 10)
        c.setFillColor(INK)
        num_text = f"{self.qnum_ss}."
        c.drawString(ML, self.y - 11, num_text)
        nw = sw(num_text, "LSB", 10) + 4

        # stem — sarı fosfor on negative keywords
        sx = ML + nw
        for i, line in enumerate(stem_lines):
            self.check_space(15)
            self._draw_stem_line(sx if i == 0 else ML + 4, self.y - 11, line)
            self.y -= 13
        self.y -= 4

        # ─── Şıklar ───
        letters = "ABCDE"
        ai = letters.index(ans) if ans in letters else 0
        for i, opt_ls in enumerate(opt_lines_all):
            letter = letters[i] if i < 5 else "?"
            is_correct = (i == ai) and show_answer
            self.check_space(len(opt_ls) * 12 + 4)

            for j, ol in enumerate(opt_ls):
                ox = ML + 8
                if j == 0:
                    # letter
                    lbl = f"{letter})"
                    if is_correct:
                        # yeşil highlight bar
                        bar_w = PW - 10
                        c.setFillColor(GREEN_BG)
                        c.rect(ML + 4, self.y - 14, bar_w, 14, stroke=0, fill=1)
                        c.setFillColor(GREEN_DARK)
                        c.setFont("LSB", 8.5)
                    else:
                        c.setFillColor(INK)
                        c.setFont("LSR", 8.5)
                    c.drawString(ox, self.y - 11, lbl)
                    c.drawString(ox + 18, self.y - 11, ol)
                    if is_correct:
                        # checkmark
                        c.setFillColor(GREEN_CHECK)
                        c.setFont("LSB", 9)
                        c.drawString(ML + PW - 20, self.y - 11, "✓")
                else:
                    c.setFillColor(INK)
                    c.setFont("LSR", 8.5)
                    c.drawString(ox + 18, self.y - 11, ol)
                self.y -= 12
        self.y -= 2

        # ─── Doğru cevap satırı ───
        if show_answer and expl:
            self.check_space(16)
            c.setFont("LSB", 8.5)
            c.setFillColor(GREEN_DARK)
            c.drawString(ML + 4, self.y - 11, f"Doğru cevap: {ans}")
            self.y -= 14

            # Açıklama kutusu
            expl_lines = wrap(expl, "LSR", 8, PW - 24)
            box_h = len(expl_lines) * 11 + 12
            self.check_space(box_h + 4)

            # açıklama text
            c.setFillColor(INK)
            c.setFont("LSR", 8)
            for el in expl_lines:
                self._draw_expl_line(ML + 8, self.y - 10, el)
                self.y -= 11
            self.y -= 4

            # SS referansı (kaynak)
            if source:
                c.setFillColor(GRAY)
                c.setFont("LSI", 6.5)
                ref = f"Bu PDF'te {source} kırmızı okla gösterildi"
                c.drawString(ML + 8, self.y - 8, ref)
                self.y -= 12

        # ─── Ayırıcı çizgi ───
        c.setStrokeColor(LIGHT_GRAY)
        c.setLineWidth(0.4)
        c.line(ML, self.y, W - MR, self.y)
        self.y -= 8

    def _draw_stem_line(self, x, y, text):
        """Soru kökünde sarı fosfor highlight negatif kelimelerde."""
        c = self.c
        neg_patterns = ["değildir", "yanlıştır", "yanlış", "değil", "olmaz",
                        "bulunmaz", "görülmez", "beklenmez", "kullanılmaz",
                        "dışında", "hariç", "YANLIŞTIR", "DEĞİLDİR", "DOĞRUDUR"]
        words = text.split()
        cx = x
        for word in words:
            ww = sw(word + " ", "LSB", 9.5)
            w_clean = word.lower().rstrip("?.,;:!")
            is_neg = any(p in w_clean for p in ["değil", "yanlış", "olmaz",
                         "bulunmaz", "görülmez", "beklenmez", "kullanılmaz",
                         "dışında", "hariç"])
            is_pos = any(p in w_clean for p in ["doğru", "hangisi"])
            if is_neg:
                c.setFillColor(YELLOW_HL)
                c.rect(cx - 1, y - 3, ww - 2, 13, stroke=0, fill=1)
                c.setFillColor(BANNER_BG)
                c.setFont("LSB", 9.5)
            elif is_pos:
                c.setFillColor(INK)
                c.setFont("LSB", 9.5)
            else:
                c.setFillColor(INK)
                c.setFont("LSB", 9.5)
            c.drawString(cx, y, word)
            cx += ww

    def _draw_expl_line(self, x, y, text):
        """Açıklama satırında renkli altı çizgi (bakteri, besiyeri, test, toksin)."""
        c = self.c
        c.setFillColor(INK)
        c.setFont("LSR", 8)
        c.drawString(x, y, text)
        # renkli underline'lar
        terms = {
            # bakteri → kırmızı altı çizgi
            "E. coli": RED_UL, "Salmonella": RED_UL, "Shigella": RED_UL,
            "Pseudomonas": RED_UL, "Klebsiella": RED_UL, "Proteus": RED_UL,
            "Brucella": RED_UL, "Legionella": RED_UL, "Chlamydia": RED_UL,
            "Mycoplasma": RED_UL, "Rickettsia": RED_UL, "Clostridium": RED_UL,
            "Neisseria": RED_UL, "Campylobacter": RED_UL, "Helicobacter": RED_UL,
            "Bordetella": RED_UL, "Vibrio": RED_UL, "Haemophilus": RED_UL,
            "Moraxella": RED_UL, "Francisella": RED_UL, "Gardnerella": RED_UL,
            "Pasteurella": RED_UL, "Nocardia": RED_UL, "Yersinia": RED_UL,
            "Borrelia": RED_UL, "Leptospira": RED_UL, "Acinetobacter": RED_UL,
            "Serratia": RED_UL, "Enterobacter": RED_UL, "Bacteroides": RED_UL,
            "Coxiella": RED_UL, "Orientia": RED_UL, "Staphylococcus": RED_UL,
            "Streptococcus": RED_UL, "Enterococcus": RED_UL,
            # besiyeri → mavi
            "BCYE": BLUE_UL, "Thayer-Martin": BLUE_UL, "Bordet-Gengou": BLUE_UL,
            "MacConkey": BLUE_UL, "EMB": BLUE_UL, "TCBS": BLUE_UL,
            "SS agar": BLUE_UL, "Francis": BLUE_UL, "TSİ": BLUE_UL,
            "XLD": BLUE_UL, "selenit": BLUE_UL, "Löwenstein": BLUE_UL,
            "CLED": BLUE_UL, "kanlı agar": BLUE_UL,
            # test → yeşil
            "Widal": GREEN_UL, "Wright": GREEN_UL, "Rose Bengal": GREEN_UL,
            "Sereny": GREEN_UL, "İMVİC": GREEN_UL, "oksidaz": GREEN_UL,
            "üreaz": GREEN_UL, "katalaz": GREEN_UL, "koagülaz": GREEN_UL,
            "ELISA": GREEN_UL, "PCR": GREEN_UL, "CLO test": GREEN_UL,
            "Weil-Felix": GREEN_UL, "Gruber": GREEN_UL, "indol": GREEN_UL,
            # toksin → sarı altı çizgi
            "toksin": YELLOW_UL, "ekzotoksin": YELLOW_UL, "endotoksin": YELLOW_UL,
            "LPS": YELLOW_UL, "tetanospazmin": YELLOW_UL, "botulin": YELLOW_UL,
            "verositoksin": YELLOW_UL, "Shiga": YELLOW_UL,
        }
        for term, color in terms.items():
            idx = text.find(term)
            while idx >= 0:
                pre_w = sw(text[:idx], "LSR", 8)
                tw = sw(term, "LSR", 8)
                c.setStrokeColor(color)
                c.setLineWidth(1.5)
                c.line(x + pre_w, y - 2, x + pre_w + tw, y - 2)
                idx = text.find(term, idx + len(term))

    # ════════════════════════════════════════════════════
    # BÖLÜM 2: Cevap Anahtarlı Sorular (referans sayfa 316 formatı)
    # 2 sütun, 6 soru/sayfa, badge + şıklar, doğru yeşil
    # ════════════════════════════════════════════════════
    def draw_key_questions_page(self, questions, start_num, total_count):
        """2 sütunlu sayfa, 6 soru/sayfa."""
        c = self.c
        # Üst başlık
        self.check_space(30)
        c.setFont("LSB", 18)
        c.setFillColor(INK)
        title_text = f"SORULAR – {self.konu}"
        c.drawString(ML, self.y - 16, title_text)
        # soru sayısı badge
        badge_text = f"{total_count} soru"
        bw = sw(badge_text, "LSB", 10) + 12
        bx = ML + sw(title_text, "LSB", 18) + 12
        c.setFillColor(BADGE_KOMITE)
        c.roundRect(bx, self.y - 20, bw, 18, 4, stroke=0, fill=1)
        c.setFillColor(WHITE)
        c.setFont("LSB", 10)
        c.drawCentredString(bx + bw / 2, self.y - 16, badge_text)
        self.y -= 30

        # bilgi satırı
        c.setFont("LSR", 7.5)
        c.setFillColor(GRAY)
        c.drawString(ML, self.y - 8, "Her soruda tek doğru cevap vardır. TUS etiketli sorular vaka tarzındadır. Doğru şık yeşil ile işaretlidir; açıklamalar cevap anahtarında.")
        self.y -= 18

    def draw_key_question_card(self, q, num, col, row, page_y_start):
        """Tek soru kartı çiz (2 sütunlu grid'de)."""
        c = self.c
        # Pozisyon hesapla
        x = ML + col * (COL_W + COL_GAP)
        # her satır ~125pt yükseklik
        row_h = 130
        y_top = page_y_start - row * row_h

        if y_top - row_h < MB:
            return False  # sayfa doldu

        # Kart çerçevesi
        c.setStrokeColor(CARD_BORDER)
        c.setLineWidth(0.5)
        c.roundRect(x, y_top - row_h, COL_W, row_h - 4, 4, stroke=1, fill=0)

        # Badge (Komite / TUS)
        source = q.get("source", "Slayt")
        is_tus = "TUS" in source.upper() or "çıkmış" in source.lower()
        badge_color = BADGE_TUS if is_tus else BADGE_KOMITE
        badge_text = "TUS" if is_tus else "Komite"
        c.setFillColor(badge_color)
        bw = sw(badge_text, "LSB", 6.5) + 8
        c.roundRect(x + 6, y_top - 16, bw, 13, 3, stroke=0, fill=1)
        c.setFillColor(WHITE)
        c.setFont("LSB", 6.5)
        c.drawString(x + 10, y_top - 13, badge_text)

        # Soru numarası + stem
        stem = q["stem"]
        stem_lines = wrap(stem, "LSB", 8, COL_W - 16)
        c.setFillColor(INK)
        c.setFont("LSB", 8)
        sy = y_top - 16
        first_line = f"{num}. {stem_lines[0]}" if stem_lines else f"{num}."
        first_lines = wrap(first_line, "LSB", 8, COL_W - bw - 14)
        for fl in first_lines:
            c.drawString(x + bw + 10, sy - 12, fl)
            sy -= 11
        for sl in stem_lines[1:]:
            c.drawString(x + 8, sy - 12, sl)
            sy -= 11
        sy -= 3

        # Şıklar
        letters = "ABCDE"
        ans = q.get("a", "A")
        ai = letters.index(ans) if ans in letters else 0
        for i, opt in enumerate(q["o"][:5]):
            letter = letters[i]
            is_correct = (i == ai)
            opt_text = f"{letter}) {opt}"
            opt_lines = wrap(opt_text, "LSR", 7.5, COL_W - 18)

            if is_correct:
                # yeşil bar
                for ol in opt_lines:
                    c.setFillColor(GREEN_BG)
                    olw = sw(ol, "LSB", 7.5)
                    c.rect(x + 6, sy - 13, min(olw + 6, COL_W - 12), 12, stroke=0, fill=1)
                    c.setFillColor(GREEN_DARK)
                    c.setFont("LSB", 7.5)
                    c.drawString(x + 8, sy - 11, ol)
                    # checkmark
                    c.drawString(x + min(olw + 10, COL_W - 18), sy - 11, "✓")
                    sy -= 11
            else:
                c.setFillColor(INK)
                c.setFont("LSR", 7.5)
                for ol in opt_lines:
                    c.drawString(x + 8, sy - 11, ol)
                    sy -= 11
        return True

    # ════════════════════════════════════════════════════
    # CEVAP ANAHTARI — referans sayfa 328-330 formatı
    # ════════════════════════════════════════════════════
    def draw_answer_key(self, questions, section_title="CEVAP ANAHTARI"):
        """Grid + açıklamalı cevap anahtarı."""
        c = self.c
        self.new_page()

        # Başlık
        c.setFont("LSB", 20)
        c.setFillColor(KEY_HEADER_BG)
        c.rect(ML - 5, self.y - 30, PW + 10, 32, stroke=0, fill=1)
        c.setFillColor(WHITE)
        c.drawString(ML + 4, self.y - 24, f"{section_title} – {self.konu}")
        # alt başlık
        c.setFont("LSR", 9)
        c.setFillColor(BADGE_KOMITE)
        c.drawRightString(W - MR, self.y - 24, "açıklamalı")
        self.y -= 42

        # Grid — 10 sütun
        grid_cols = 10
        cell_w = PW / grid_cols
        cell_h = 20
        letters = "ABCDE"

        rows_needed = math.ceil(len(questions) / grid_cols)
        grid_h = rows_needed * cell_h + 10
        self.check_space(grid_h)

        for idx, q in enumerate(questions):
            col = idx % grid_cols
            row = idx // grid_cols
            x = ML + col * cell_w
            y = self.y - row * cell_h

            if y - cell_h < MB:
                self.y = y
                self.new_page()
                y = self.y
                # yeniden header
                c = self.c
                c.setFont("LSB", 14)
                c.setFillColor(KEY_HEADER_BG)
                c.rect(ML - 5, self.y - 24, PW + 10, 26, stroke=0, fill=1)
                c.setFillColor(WHITE)
                c.drawString(ML + 4, self.y - 20, f"{section_title} – {self.konu} (devam)")
                self.y -= 36

            ans = q.get("a", "A")
            num = idx + 1
            label = f"{num}-{ans}"

            # kırmızı badge
            c.setFillColor(KEY_BADGE)
            bw = max(sw(label, "LSB", 7.5) + 8, cell_w - 4)
            c.roundRect(x + 1, y - cell_h + 2, bw, cell_h - 4, 3, stroke=0, fill=1)
            c.setFillColor(WHITE)
            c.setFont("LSB", 7.5)
            c.drawCentredString(x + bw / 2 + 1, y - cell_h + 7, label)

        self.y -= (rows_needed * cell_h + 15)

        # Açıklamalar
        for idx, q in enumerate(questions):
            num = idx + 1
            ans = q.get("a", "A")
            expl = q.get("expl", "")
            source = q.get("source", "")

            label = f"{num}-{ans}"
            # tek satırlık açıklama
            expl_short = expl[:200] + "..." if len(expl) > 200 else expl
            full = f"{source}: {expl_short}" if source else expl_short
            lines = wrap(full, "LSR", 7.5, PW - 50)
            need = len(lines) * 10 + 8
            self.check_space(need)

            c = self.c
            # badge
            c.setFillColor(KEY_BADGE)
            bw = sw(label, "LSB", 7.5) + 8
            c.roundRect(ML, self.y - 13, bw, 14, 3, stroke=0, fill=1)
            c.setFillColor(WHITE)
            c.setFont("LSB", 7.5)
            c.drawCentredString(ML + bw / 2, self.y - 10, label)

            # text
            c.setFillColor(INK)
            c.setFont("LSR", 7.5)
            tx = ML + bw + 6
            for line in lines:
                c.drawString(tx, self.y - 10, line)
                self.y -= 10
            self.y -= 4

    # ════════════════════════════════════════════════════
    # KAPAK SAYFASI
    # ════════════════════════════════════════════════════
    def draw_cover(self, total_ss, total_key):
        c = self.c
        # beyaz sayfa (banner'sız)
        c.setFillColor(WHITE)
        c.rect(0, 0, W, H, stroke=0, fill=1)

        # Üst kırmızı bant
        c.setFillColor(BANNER_BG)
        c.rect(0, H - 180, W, 180, stroke=0, fill=1)
        c.setFillColor(WHITE)
        c.setFont("LSB", 32)
        c.drawCentredString(W / 2, H - 70, self.ders.upper())
        c.setFont("LSB", 18)
        c.drawCentredString(W / 2, H - 100, self.konu.upper() if self.konu else "SORU BANKASI")
        c.setFont("LSR", 12)
        c.drawCentredString(W / 2, H - 130, "Arel Üniversitesi · Dönem II · 3. Ders Kurulu (GİS)")
        c.setFont("LSI", 10)
        c.drawCentredString(W / 2, H - 155, "Slaytlardan Hazırlanmış Soru Bankası")

        # orta bilgi kutusu
        yy = H - 220
        c.setFillColor(VERY_LIGHT)
        c.roundRect(ML + 40, yy - 100, PW - 80, 100, 8, stroke=0, fill=1)
        c.setFillColor(INK)
        c.setFont("LSB", 12)
        c.drawCentredString(W / 2, yy - 25, "İÇERİK")
        c.setFont("LSR", 10)
        c.setFillColor(GREEN_DARK)
        c.drawCentredString(W / 2, yy - 48, f"✦ {total_ss} soru — SS'li, açıklamalı")
        c.setFillColor(BLUE_UL)
        c.drawCentredString(W / 2, yy - 68, f"✦ {total_key} soru — Cevap anahtarı sonda")
        c.setFillColor(GRAY)
        c.setFont("LSI", 9)
        c.drawCentredString(W / 2, yy - 88, f"Toplam {total_ss + total_key} soru")

        # alt bilgi
        c.setFillColor(GRAY)
        c.setFont("LSI", 8)
        c.drawCentredString(W / 2, MB + 20, "Sınav hazırlık materyali · Ticari amaçla kullanılamaz")
        c.drawCentredString(W / 2, MB + 8, "GİS Komitesi · 2024-2025")

    # ════════════════════════════════════════════════════
    # AKILDA TUT TABLOSU
    # ════════════════════════════════════════════════════
    def draw_remember_table(self, title, rows):
        """Akılda tut tablosu — [[kolon1, kolon2, ...], ...]"""
        if not rows: return
        c = self.c
        ncols = len(rows[0]) if rows else 2
        col_w = (PW - 10) / ncols
        row_h = 18
        header_h = 24
        total_h = header_h + len(rows) * row_h + 10
        self.check_space(total_h)

        # Başlık
        c.setFillColor(BANNER_BG)
        c.roundRect(ML, self.y - header_h, PW, header_h, 4, stroke=0, fill=1)
        c.setFillColor(WHITE)
        c.setFont("LSB", 10)
        c.drawCentredString(W / 2, self.y - header_h + 8, f"🧠 AKILTA TUT — {title}")
        self.y -= header_h + 2

        for ri, row in enumerate(rows):
            if ri == 0:
                # header row
                c.setFillColor(KEY_HEADER_BG)
                c.rect(ML + 2, self.y - row_h, PW - 4, row_h, stroke=0, fill=1)
                c.setFillColor(WHITE)
                c.setFont("LSB", 7.5)
            else:
                bg = WHITE if ri % 2 == 0 else VERY_LIGHT
                c.setFillColor(bg)
                c.rect(ML + 2, self.y - row_h, PW - 4, row_h, stroke=0, fill=1)
                c.setFillColor(INK)
                c.setFont("LSR", 7.5)
            for ci, cell in enumerate(row):
                cx = ML + 6 + ci * col_w
                c.drawString(cx, self.y - row_h + 6, str(cell)[:40])
            self.y -= row_h
        self.y -= 8

    # ── Kaydet ──
    def save(self, path):
        self.c.save()
        data = self.buf.getvalue()
        with open(path, 'wb') as f:
            f.write(data)
        sz = len(data) / (1024 * 1024)
        print(f"PDF: {path} ({sz:.1f} MB, {self.page} sayfa)")


# ════════════════════════════════════════════════════════
# MAIN — Mikrobiyoloji soru bankası render
# ════════════════════════════════════════════════════════
def main():
    base = os.path.dirname(os.path.abspath(__file__))
    qb_path = os.path.join(base, '..', 'qb', 'mb_slides.json')
    with open(qb_path, 'r', encoding='utf-8') as f:
        questions = json.load(f)

    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(base, '..', 'MB_Meditus_v2.pdf')
    total = len(questions)
    ss_count = min(200, total)
    key_count = min(100, total - ss_count) if total > ss_count else 0
    if key_count <= 0 and total > 200:
        key_count = total - 200
    elif total <= 200:
        ss_count = total
        key_count = 0

    ss_qs = questions[:ss_count]
    key_qs = questions[ss_count:ss_count + key_count] if key_count > 0 else []

    print(f"Toplam: {total} soru → SS'li: {ss_count}, Cevap anahtarlı: {key_count}")

    pdf = MeditusPDF(
        title="Mikrobiyoloji Soru Bankası",
        subtitle="Hayati Hoca Slaytları",
        ders="MİKROBİYOLOJİ",
        konu="Gram Negatif Bakteriler & GİS Mikrobiyolojisi"
    )

    # ── KAPAK ──
    pdf.page += 1
    pdf.draw_cover(ss_count, key_count)

    # ── BÖLÜM 1: SS'li sorular ──
    pdf.new_page()
    # Bölüm başlığı
    c = pdf.c
    c.setFont("LSB", 14)
    c.setFillColor(INK)
    c.drawString(ML, pdf.y - 14, "BÖLÜM 1 — SS'Lİ SORULAR")
    c.setFont("LSR", 8)
    c.setFillColor(GRAY)
    c.drawString(ML, pdf.y - 28, f"Her sorunun altında açıklama ve slayt referansı bulunmaktadır. ({ss_count} soru)")
    pdf.y -= 40

    # Akılda tut tabloları — Mikrobiyoloji
    remember_tables = [
        ("Oksidaz Testi ile Ayrım", [
            ["Oksidaz(–)", "Oksidaz(+)"],
            ["Enterobacteriaceae", "Pseudomonas"],
            ["E. coli, Klebsiella", "Vibrio, Campylobacter"],
            ["Salmonella, Shigella", "Helicobacter, Neisseria"],
            ["Proteus, Yersinia", "Legionella, Brucella"],
        ]),
        ("İMVİC Testi (İndol-MR-VP-Sitrat)", [
            ["Bakteri", "İndol", "MR", "VP", "Sitrat"],
            ["E. coli", "+", "+", "–", "–"],
            ["Klebsiella", "–", "–", "+", "+"],
            ["Enterobacter", "–", "–", "+", "+"],
            ["Citrobacter", "+/–", "+", "–", "+"],
        ]),
        ("Laktoz Fermentasyonu", [
            ["Laktoz(+)", "Laktoz(–)"],
            ["E. coli", "Salmonella"],
            ["Klebsiella", "Shigella"],
            ["Enterobacter", "Proteus"],
            ["Citrobacter", "Yersinia"],
        ]),
        ("Özel Besiyerleri", [
            ["Besiyeri", "Bakteri", "Özellik"],
            ["BCYE", "Legionella", "Sistein + demir"],
            ["Thayer-Martin", "Neisseria", "Çikolata + antibiyotik"],
            ["TCBS", "Vibrio", "Yeşil/sarı koloni"],
            ["Bordet-Gengou", "Bordetella", "Civa damlası"],
            ["MacConkey", "Enterobacteriaceae", "Laktoz ayrımı"],
            ["Francis", "Francisella", "Sistein + glikoz"],
        ]),
        ("H₂S Üreten Bakteriler", [
            ["Bakteri", "H₂S", "Laktoz", "Hareketlilik"],
            ["Salmonella", "+", "–", "+"],
            ["Proteus", "+", "–", "+(swarming)"],
            ["Citrobacter", "+/–", "+/–", "+"],
            ["Edwardsiella", "+", "–", "+"],
        ]),
    ]

    for title, rows in remember_tables:
        pdf.draw_remember_table(title, rows)

    # SS'li sorular
    cur_topic = ""
    for q in ss_qs:
        topic = q.get("topic", "Genel")
        if topic != cur_topic:
            cur_topic = topic
            pdf.check_space(28)
            c = pdf.c
            c.setFillColor(BANNER_BG)
            c.roundRect(ML, pdf.y - 22, PW, 22, 3, stroke=0, fill=1)
            c.setFillColor(WHITE)
            c.setFont("LSB", 9)
            c.drawString(ML + 8, pdf.y - 17, f"📋 {topic.upper()}")
            pdf.y -= 28
        pdf.draw_ss_question(q, show_answer=True)

    # ── BÖLÜM 2: Cevap anahtarlı sorular ──
    if key_qs:
        pdf.new_page()
        c = pdf.c

        # Bölüm 2 başlığı
        c.setFont("LSB", 14)
        c.setFillColor(INK)
        c.drawString(ML, pdf.y - 14, "BÖLÜM 2 — KENDİNİ TEST ET")
        c.setFont("LSR", 8)
        c.setFillColor(GRAY)
        c.drawString(ML, pdf.y - 28, f"Cevap anahtarı en sonda. Önce kendin çöz! ({key_count} soru)")
        pdf.y -= 40

        # Sorular — 2 sütunlu grid
        pdf.draw_key_questions_page(key_qs, 1, key_count)

        q_per_page = 6  # 3 satır x 2 sütun
        for idx, q in enumerate(key_qs):
            col = idx % 2
            row = (idx % q_per_page) // 2
            if idx > 0 and idx % q_per_page == 0:
                pdf.new_page()
                pdf.draw_key_questions_page(key_qs, idx + 1, key_count)
            pdf.draw_key_question_card(q, idx + 1, col, row, pdf.y)

        # Cevap anahtarı
        pdf.draw_answer_key(key_qs, section_title="CEVAP ANAHTARI")

    pdf.save(out_path)


if __name__ == "__main__":
    main()
