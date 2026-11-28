# -*- coding: utf-8 -*-
# Lab (atlas) soruları için PDF üretici.
# Soru biçimi: (soru, (A..E), "dogru", atlas_sayfa, flag, (x,y,w,h), mod, aciklama)
#   mod "mask": etiket kırmızı kutu ile kapatılır (öğrenci yapıyı yerinden tanır)
#   mod "show": ilgili satır kırmızı kutu + okla gösterilir (kanıt)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rcanvas
import bookstyle as BS

LB = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("DJ",   LB+"LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("DJB",  LB+"LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DJI",  LB+"LiberationSans-Italic.ttf"))
pdfmetrics.registerFont(TTFont("DJBI", LB+"LiberationSans-BoldItalic.ttf"))
pdfmetrics.registerFont(TTFont("DJV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
DPI = 200
RED=BS.RED; GRY=BS.GRY; BLK=BS.BLK
ARR=(214,0,0)
ARR = (214, 0, 0)


def build_lab(imgdir, questions, out_pdf, header, title_lines, pages=None):
    files = {}
    for f in sorted(os.listdir(imgdir)):
        if f.endswith(".png"):
            files[int("".join(ch for ch in f if ch.isdigit()))] = os.path.join(imgdir, f)
    wd = "r_lab"; os.makedirs(wd, exist_ok=True)
    used = sorted(set(q[3] for q in questions)) if pages is None else list(pages)

    # atlas sayfaları (jpeg'e çevir, boyut için)
    big = {}
    for pg in used:
        im = Image.open(files[pg]).convert("RGB")
        p = os.path.join(wd, "atlas-%03d.jpg" % pg)
        im.save(p, "JPEG", quality=82, optimize=True); big[pg] = p

    # her soru için kırpıntı
    crops = {}
    for idx, q in enumerate(questions, start=1):
        pg, box, mode = q[3], q[5], q[6]
        im = Image.open(files[pg]).convert("RGB")
        x, y, w, h = box
        cx, cy = x + w / 2.0, y + h / 2.0
        cw, ch = max(1000, w + 560), max(520, h + 420)
        x0 = int(max(0, min(im.width - cw, cx - cw / 2))); y0 = int(max(0, min(im.height - ch, cy - ch / 2)))
        x1 = int(min(im.width, x0 + cw)); y1 = int(min(im.height, y0 + ch))
        cr = im.crop((x0, y0, x1, y1)); d = ImageDraw.Draw(cr)
        bx0, by0, bx1, by1 = x - x0 - 6, y - y0 - 5, x + w - x0 + 6, y + h - y0 + 5
        if mode == "mask":
            d.rectangle([bx0, by0, bx1, by1], fill=ARR, outline=(255, 255, 255), width=3)
        else:
            d.rectangle([bx0, by0, bx1, by1], outline=ARR, width=5)
        # ok: kutunun soluna ya da sağına, hangi tarafta yer varsa
        ay = int((by0 + by1) / 2); hh = 11
        if bx0 > 120:
            tip = bx0 - 8; tail = tip - 86
            d.line([tail, ay, tip, ay], fill=ARR, width=7)
            d.polygon([(tip, ay), (tip - 2 * hh, ay - hh), (tip - 2 * hh, ay + hh)], fill=ARR)
        else:
            tip = bx1 + 8; tail = tip + 86
            d.line([tip, ay, tail, ay], fill=ARR, width=7)
            d.polygon([(tip, ay), (tip + 2 * hh, ay - hh), (tip + 2 * hh, ay + hh)], fill=ARR)
        p = os.path.join(wd, "lcrop-%04d.jpg" % idx)
        cr.save(p, "JPEG", quality=86, optimize=True); crops[idx] = p

    W, H = BS.PAGE; c = rcanvas.Canvas(out_pdf, pagesize=BS.PAGE); pno = [0]

    BOOK = os.environ.get("BOOKNAME", "GİS KURULU SORU BANKASI")
    CHAP = (title_lines[0] if title_lines else header)

    def newpage(h=True):
        if h: BS.page_foot(c, W, pno[0]+1)
        c.showPage(); pno[0] += 1
        if h: BS.running_head(c, W, H, BOOK, CHAP)

    show_atlas = bool(used)
    BS.ribbon(c, W, H, title_lines, y_top=H-46*mm)
    y = H - 80*mm
    c.setFont("DJ", 8.5)
    c.drawCentredString(W / 2, y - 6 * mm, "%d lab sorusu  •  atlas kesitleri  •  cevaplar kırmızı okla" % len(questions))
    c.drawCentredString(W / 2, y - 14 * mm, "Kırmızı dolu kutu: kapatılan etiket  •  Cevap anahtarı sonda")
    newpage(False)
    if show_atlas:
        c.setFont("DJB", 13); c.drawCentredString(W / 2, H / 2, "ATLAS SAYFALARI"); newpage(False)

    apo = {}
    for pg in used:
        iw, ih = Image.open(big[pg]).size; PW = iw * 72.0 / DPI; PH = ih * 72.0 / DPI
        c.setPageSize((PW, PH)); c.drawImage(big[pg], 0, 0, PW, PH)
        lbl = "Bu PDF'te sayfa %d  •  atlas sayfa %d" % (pno[0] + 1, pg)
        c.setFont("DJB", 7.6); tw = pdfmetrics.stringWidth(lbl, "DJB", 7.6)
        c.setFillColorRGB(*RED); c.roundRect((PW - tw - 8 * mm) / 2, 2.4 * mm, tw + 8 * mm, 5.4 * mm, 1.8 * mm, stroke=0, fill=1)
        c.setFillColorRGB(1, 1, 1); c.drawCentredString(PW / 2, 4.2 * mm, lbl); c.setFillColorRGB(0, 0, 0)
        apo[pg] = pno[0] + 1; c.showPage(); pno[0] += 1

    c.setPageSize((W, H)); c.setFont("DJB", 13); c.drawCentredString(W / 2, H / 2, "LAB SORULARI"); newpage()
    LM = BS.MARGIN_L; TOP = H - BS.MARGIN_T - 11; BOT = BS.MARGIN_B; GAP = BS.COLGAP
    COLW = BS.COLW; colx = [LM, LM + COLW + GAP]; col = 0; y = TOP

    def wrap(runs, size, width):
        out = []; cur = []; cw = 0.0
        for txt, f in runs:
            for w_ in txt.split(" "):
                if not w_: continue
                ww = pdfmetrics.stringWidth(w_ + " ", f, size)
                if cw + ww > width and cur: out.append(cur); cur = []; cw = 0.0
                cur.append((w_ + " ", f)); cw += ww
        if cur: out.append(cur)
        return out

    BLOCKS = []
    for idx, q in enumerate(questions, start=1):
        qt, opts, cor, pg, flag, box, mode, exp = q
        tag = "[Çıkmış soru – %s, %s]" % (flag[0], flag[1]) if isinstance(flag, tuple) else "[Lab]"
        B = []; NW = pdfmetrics.stringWidth("%d.  " % idx, "DJB", BS.S_Q)
        B.append(("hang", wrap([(qt, "DJB")], BS.S_Q, COLW - NW), BS.S_Q, RED, NW, "%d." % idx, 0, RED, True, False))
        OW = pdfmetrics.stringWidth("A) ", "DJB", BS.S_OPT)
        ci0 = "ABCDE".index(cor)
        for i, o in enumerate(opts):
            B.append(("hang", wrap([(o, "DJB" if i == ci0 else "DJ")], BS.S_OPT, COLW - 3.4 * mm - OW), BS.S_OPT, RED, OW, "%s)" % "ABCDE"[i], 3.4 * mm, RED, False, i == ci0))
        B += [("gap", 5), ("ans", cor, tag), ("gap", 4),
              ("rich", wrap([(exp,"DJBI")], BS.S_EXP, COLW), BS.S_EXP, BLK), ("gap", 4),
              ("head", "DİĞER ŞIKLAR", BS.S_HEAD)]
        ci = "ABCDE".index(cor)
        for i, o in enumerate(opts):
            if i == ci: continue
            ot = o if len(o) <= 72 else o[:72].rsplit(" ", 1)[0] + "..."
            B.append(("rich", wrap([(ot, "DJB"), ("; doğru cevap değildir.", "DJ")], 8.0, COLW), 8.0, BLK))
        h = sum(it[1] if it[0] == "gap" else (BS.S_ANS*BS.LEAD if it[0] == "ans" else (it[2]*1.6 if it[0] == "head" else len(it[1]) * it[2] * BS.LEAD)) for it in B)
        iw, ihh = Image.open(crops[idx]).size; ihp = min(COLW * ihh / iw, (56 if show_atlas else 56) * mm)
        h += 2 * mm + ihp + 2 * mm + 4.4 * mm
        BLOCKS.append({"B": B, "h": h, "ihp": ihp, "img": crops[idx], "pg": pg})
    COLH = TOP - BOT; GMIN = 5 * mm; GMAX = 40 * mm
    COLS = []; cur = []; used = 0.0
    for b in BLOCKS:
        add = b["h"] + (GMIN if cur else 0)
        if cur and used + add > COLH:
            COLS.append(cur); cur = []; used = 0.0; add = b["h"]
        cur.append(b); used += add
    if cur: COLS.append(cur)
    col = -1
    for items in COLS:
        col += 1
        if col > 1: col = 0; newpage()
        hsum = sum(b["h"] for b in items); n = len(items)
        gap = GMIN if n < 2 else min(GMAX, max(GMIN, (COLH - hsum) / (n - 1)))
        y = TOP; x = colx[col]
        for bi, blk in enumerate(items):
            B = blk["B"]; ihp = blk["ihp"]; pg = blk["pg"]
            for it in B:
                if it[0] == "gap": y -= it[1]; continue
                if it[0] == "ans":
                    c.setFillColorRGB(*BLK); c.setFont("DJBI", BS.S_ANS); t = "Doğru cevap: %s" % it[1]
                    c.drawString(x, y - BS.S_ANS, t); c.setFillColorRGB(*GRY); c.setFont("DJ", BS.S_TAG)
                    c.drawString(x + pdfmetrics.stringWidth(t, "DJBI", BS.S_ANS) + 2 * mm, y - BS.S_ANS, it[2])
                    y -= BS.S_ANS * BS.LEAD; continue
                if it[0] == "hang":
                    hl = False
                    if len(it) >= 10: _, ls, size, colr, nw, lbl, left, tcol, uline, hl = it[:10]
                    elif len(it) == 9: _, ls, size, colr, nw, lbl, left, tcol, uline = it
                    else:
                        _, ls, size, colr, nw, lbl, left = it[:7]; tcol = colr; uline = False
                    if hl:
                        yy = y
                        for run in ls:
                            wl = sum(pdfmetrics.stringWidth(t, f, size) for t, f in run)
                            c.setFillColorRGB(*BS.HILITE)
                            c.rect(x+left+nw-1.4, yy-size-1.7, min(wl+2.8, COLW-left-nw+2.8), size*1.24, stroke=0, fill=1)
                            yy -= size*BS.LEAD
                    c.setFillColorRGB(*colr); c.setFont("DJB", size); c.drawString(x + left, y - size, lbl)
                    c.setFillColorRGB(*tcol)
                    availw = COLW - left - nw; lastw = 0.0
                    for li, run in enumerate(ls):
                        if li == len(ls)-1: lastw = sum(pdfmetrics.stringWidth(t, f, size) for t, f in run)
                        cx = x + left + nw
                        extra = BS.justify_gap(run, size, availw, li == len(ls) - 1)
                        for wi, (txt, f) in enumerate(run):
                            c.setFont(f, size); c.drawString(cx, y - size, txt)
                            wsp = pdfmetrics.stringWidth(txt, f, size)
                            if uline and BS.should_underline(txt):
                                ww = pdfmetrics.stringWidth(txt.rstrip(), f, size)
                                c.setStrokeColorRGB(*tcol); c.setLineWidth(0.6)
                                c.line(cx, y - size - 1.3, cx + ww, y - size - 1.3)
                            cx += wsp + (extra if wi < len(run) - 1 else 0)
                        y -= size * BS.LEAD
                    if hl:
                        c.setFillColorRGB(*BS.CHECK); c.setFont("DJV", size*0.92)
                        c.drawString(x+left+nw+min(lastw+2.5, availw-7), y+size*BS.LEAD-size, "\u2713")
                        c.setFillColorRGB(0, 0, 0)
                    continue
                if it[0] == "head":
                    BS.red_label(c, x, y - it[2], it[1], it[2]); y -= it[2]*1.6; continue
                ls, size, colr = it[1], it[2], it[3]
                bullet = (len(it) > 4 and it[4] == "b")
                c.setFillColorRGB(*colr)
                ind = 3.0 * mm if bullet else 0
                for li, run in enumerate(ls):
                    cx = x + ind
                    if bullet and li == 0:
                        c.setFillColorRGB(*BS.RED); c.setFont("DJB", size); c.drawString(x, y - size, "•")
                        c.setFillColorRGB(*colr)
                    extra = BS.justify_gap(run, size, COLW - ind, li == len(ls) - 1)
                    for wi, (txt, f) in enumerate(run):
                        c.setFont(f, size); c.drawString(cx, y - size, txt)
                        cx += pdfmetrics.stringWidth(txt, f, size) + (extra if wi < len(run) - 1 else 0)
                    y -= size * BS.LEAD
                c.setFillColorRGB(0, 0, 0)
            y -= 2 * mm; c.drawImage(blk["img"], x, y - ihp, COLW, ihp)
            c.setStrokeColorRGB(*BS.RED); c.setLineWidth(0.7); c.rect(x, y - ihp, COLW, ihp, stroke=1, fill=0)
            y -= ihp
            y -= 2 * mm; bh = 4.4 * mm; c.setFillColorRGB(*RED); c.roundRect(x, y - bh, COLW, bh, 1.6 * mm, stroke=0, fill=1)
            c.setFillColorRGB(1, 1, 1); c.setFont("DJB", BS.S_BAND)
            c.drawCentredString(x + COLW / 2, y - bh + 1.4 * mm,
                                ("Bu PDF'te sayfa %d (atlas s.%d)" % (apo[pg], pg)) if pg in apo else ("Atlas s.%d" % pg))
            c.setFillColorRGB(0, 0, 0); y -= bh
            if bi < len(items) - 1: y -= gap

    newpage(); BS.ribbon(c, W, H, ["CEVAP ANAHTARI"], y_top=H-20*mm, h=11*mm)
    colw = (W-36*mm)/6; y = H-42*mm; c.setFont("DJ", 8.0); i = 0
    while i < len(questions):
        if y < 20*mm: newpage(); c.setFont("DJ", 8.0); y = H-30*mm
        for cc in range(6):
            if i >= len(questions): break
            qq = questions[i]
            c.drawString(14*mm+cc*colw, y, "%d. %s%s" % (i+1, qq[2], "*" if isinstance(qq[4], tuple) else ""))
            i += 1
        y -= 4.6*mm
    c.setFont("DJ", 6.4); c.setFillColorRGB(*GRY)
    c.drawString(14*mm, 16*mm, "* ile işaretliler gerçek çıkmış sorulardır.")
    BS.page_foot(c, W, pno[0]+1)
    c.showPage(); c.save(); return out_pdf


def shuffle_lab(Q, seed=20261123):
    import random
    rnd = random.Random(seed); out = []
    for q in Q:
        qt, opts, cor, pg, flag, box, mode, exp = q
        ci = "ABCDE".index(cor); pairs = list(enumerate(opts)); rnd.shuffle(pairs)
        new_opts = tuple(o for _, o in pairs)
        new_cor = "ABCDE"[[i for i, (oi, _) in enumerate(pairs) if oi == ci][0]]
        out.append((qt, new_opts, new_cor, pg, flag, box, mode, exp))
    return out


if __name__ == "__main__":
    import importlib
    sys.path.insert(0, ".")
    MODN = os.environ.get("LABMOD", "sorular_lab")
    M = importlib.import_module(MODN)
    _pages = None if os.environ.get("SLIDES", "1") == "1" else []
    build_lab("../labimg", shuffle_lab(M.Q), os.environ.get("PFX", "v2_") + os.environ.get("LABOUT", "lab") + ".pdf",
              os.environ.get("LABHDR", "GİS – ANATOMİ LAB (ATLAS) SORULARI"),
              [os.environ.get("LABT1", "ANATOMİ LAB"), os.environ.get("LABT2", "ATLAS SORULARI")], pages=_pages)
    print("OK lab", len(M.Q), "soru")
