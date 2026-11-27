# -*- coding: utf-8 -*-
# Lab (atlas) soruları için PDF üretici.
# Soru biçimi: (soru, (A..E), "dogru", atlas_sayfa, flag, (x,y,w,h), mod, aciklama)
#   mod "mask": etiket kırmızı kutu ile kapatılır (öğrenci yapıyı yerinden tanır)
#   mod "show": ilgili satır kırmızı kutu + okla gösterilir (kanıt)
import os, sys
from PIL import Image, ImageDraw
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rcanvas

LB = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("DJ",   LB+"LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("DJB",  LB+"LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DJI",  LB+"LiberationSans-Italic.ttf"))
pdfmetrics.registerFont(TTFont("DJBI", LB+"LiberationSans-BoldItalic.ttf"))
DPI = 200
RED = (0.78, 0.07, 0.09); GRY = (0.45, 0.45, 0.45); BLK = (0.05, 0.05, 0.05)
ARR = (214, 0, 0)


def build_lab(imgdir, questions, out_pdf, header, title_lines, pages=None):
    files = {}
    for f in sorted(os.listdir(imgdir)):
        if f.endswith(".png"):
            files[int("".join(ch for ch in f if ch.isdigit()))] = os.path.join(imgdir, f)
    wd = "r_lab"; os.makedirs(wd, exist_ok=True)
    used = sorted(set(q[3] for q in questions)) if pages is None else pages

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

    W, H = A4; c = rcanvas.Canvas(out_pdf, pagesize=A4); pno = [0]

    def newpage(h=True):
        c.showPage(); pno[0] += 1
        if h:
            c.setFont("DJ", 7.5); c.setFillColorRGB(*GRY)
            c.drawRightString(W - 13 * mm, H - 9 * mm, header); c.setFillColorRGB(0, 0, 0)

    c.setFont("DJB", 19); y = H / 2 + 30 * mm
    for t in title_lines:
        c.drawCentredString(W / 2, y, t); y -= 10 * mm
    c.setFont("DJ", 11)
    c.drawCentredString(W / 2, y - 6 * mm, "%d lab sorusu  •  atlas kesitleri  •  cevaplar kırmızı okla" % len(questions))
    c.drawCentredString(W / 2, y - 14 * mm, "Kırmızı dolu kutu: kapatılan etiket  •  Cevap anahtarı sonda")
    newpage(False); c.setFont("DJB", 13); c.drawCentredString(W / 2, H / 2, "ATLAS SAYFALARI"); newpage(False)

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
    LM, TOP, BOT, GAP = 12 * mm, H - 15 * mm, 13 * mm, 6 * mm
    COLW = (W - 2 * LM - GAP) / 2; colx = [LM, LM + COLW + GAP]; col = 0; y = TOP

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

    for idx, q in enumerate(questions, start=1):
        qt, opts, cor, pg, flag, box, mode, exp = q
        tag = "[Çıkmış soru – %s, %s]" % (flag[0], flag[1]) if isinstance(flag, tuple) else "[Lab]"
        B = []; NW = pdfmetrics.stringWidth("%d.  " % idx, "DJB", 9.2)
        B.append(("hang", wrap([(qt, "DJB")], 9.2, COLW - NW), 9.2, RED, NW, "%d." % idx, 0))
        OW = pdfmetrics.stringWidth("A) ", "DJB", 8.6)
        for i, o in enumerate(opts):
            B.append(("hang", wrap([(o, "DJ")], 8.6, COLW - 4.5 * mm - OW), 8.6, RED, OW, "%s)" % "ABCDE"[i], 4.5 * mm))
        B += [("gap", 3), ("ans", cor, tag), ("gap", 2),
              ("rich", wrap([(exp, "DJBI")], 8.2, COLW), 8.2, BLK), ("gap", 2)]
        ci = "ABCDE".index(cor)
        for i, o in enumerate(opts):
            if i == ci: continue
            ot = o if len(o) <= 72 else o[:72].rsplit(" ", 1)[0] + "..."
            B.append(("rich", wrap([(ot, "DJB"), ("; doğru cevap değildir.", "DJ")], 8.0, COLW), 8.0, BLK))
        h = sum(it[1] if it[0] == "gap" else (9.0 * 1.35 if it[0] == "ans" else len(it[1]) * it[2] * 1.3) for it in B)
        iw, ihh = Image.open(crops[idx]).size; ihp = min(COLW * ihh / iw, 56 * mm)
        h += 2 * mm + ihp + 2 * mm + 6.6 * mm + 5 * mm
        if y - h < BOT:
            col += 1
            if col > 1: col = 0; newpage()
            y = TOP
        x = colx[col]
        for it in B:
            if it[0] == "gap": y -= it[1]; continue
            if it[0] == "ans":
                c.setFillColorRGB(*BLK); c.setFont("DJBI", 9.0); t = "Doğru cevap: %s" % it[1]
                c.drawString(x, y - 9.0, t); c.setFillColorRGB(*GRY); c.setFont("DJ", 7.4)
                c.drawString(x + pdfmetrics.stringWidth(t, "DJBI", 9.0) + 3 * mm, y - 8.8, it[2])
                y -= 9.0 * 1.35; continue
            if it[0] == "hang":
                _, ls, size, colr, nw, lbl, left = it
                c.setFillColorRGB(*colr); c.setFont("DJB", size); c.drawString(x + left, y - size, lbl)
                for run in ls:
                    cx = x + left + nw
                    for txt, f in run:
                        c.setFont(f, size); c.drawString(cx, y - size, txt); cx += pdfmetrics.stringWidth(txt, f, size)
                    y -= size * 1.3
                continue
            _, ls, size, colr = it; c.setFillColorRGB(*colr)
            for run in ls:
                cx = x
                for txt, f in run:
                    c.setFont(f, size); c.drawString(cx, y - size, txt); cx += pdfmetrics.stringWidth(txt, f, size)
                y -= size * 1.3
        c.setFillColorRGB(0, 0, 0)
        y -= 2 * mm; c.drawImage(crops[idx], x, y - ihp, COLW, ihp); y -= ihp
        y -= 2 * mm; bh = 6.6 * mm; c.setFillColorRGB(*RED); c.roundRect(x, y - bh, COLW, bh, 2.2 * mm, stroke=0, fill=1)
        c.setFillColorRGB(1, 1, 1); c.setFont("DJB", 7.4)
        c.drawCentredString(x + COLW / 2, y - bh + 2.3 * mm,
                            "Bu PDF'te sayfa %d (atlas s.%d) – yer kırmızı okla gösterildi" % (apo[pg], pg))
        c.setFillColorRGB(0, 0, 0); y -= bh + 5 * mm

    newpage(); c.setFont("DJB", 13); c.drawCentredString(W / 2, H - 28 * mm, "CEVAP ANAHTARI")
    colw = (W - 36 * mm) / 6; y = H - 42 * mm; c.setFont("DJ", 9.2); i = 0
    while i < len(questions):
        if y < 20 * mm: newpage(); c.setFont("DJ", 9.2); y = H - 24 * mm
        for cc in range(6):
            if i >= len(questions): break
            qq = questions[i]
            c.drawString(18 * mm + cc * colw, y, "%d. %s%s" % (i + 1, qq[2], "*" if isinstance(qq[4], tuple) else ""))
            i += 1
        y -= 5.6 * mm
    c.setFont("DJ", 7.6); c.setFillColorRGB(*GRY)
    c.drawString(18 * mm, 14 * mm, "* ile işaretliler gerçek çıkmış sorulardır.")
    c.showPage(); c.save(); return out_pdf


def shuffle_lab(Q, seed=20261127):
    import random
    rnd = random.Random(seed); out = []
    for q in Q:
        qt, opts, cor, pg, flag, box, mode, exp = q
        ci = "ABCDE".index(cor); pairs = list(enumerate(opts))
        rnd.shuffle(pairs)
        new_opts = tuple(o for _, o in pairs)
        new_cor = "ABCDE"[[i for i, (oi, _) in enumerate(pairs) if oi == ci][0]]
        out.append((qt, new_opts, new_cor, pg, flag, box, mode, exp))
    return out


if __name__ == "__main__":
    import importlib
    sys.path.insert(0, ".")
    M = importlib.import_module("sorular_lab")
    build_lab("../labimg", shuffle_lab(M.Q), "v2_lab.pdf",
              "GİS – ANATOMİ LAB (ATLAS) SORULARI",
              ["ANATOMİ LAB – ATLAS SORULARI", "GASTROİNTESTİNAL SİSTEM"])
    print("OK lab", len(M.Q), "soru", flush=True)
