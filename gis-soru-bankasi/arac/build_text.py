# -*- coding: utf-8 -*-
# Kitap kaynaklı sorular için (görselsiz) PDF üretici.
# Soru biçimi: (soru, (A..E), "dogru", kaynak_etiketi, flag, aciklama)
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rcanvas

LB = "/usr/share/fonts/truetype/liberation/"
for n, f in [("DJ","Regular"),("DJB","Bold"),("DJI","Italic"),("DJBI","BoldItalic")]:
    pdfmetrics.registerFont(TTFont(n, LB+"LiberationSans-%s.ttf" % f))
RED=(0.78,0.07,0.09); GRY=(0.45,0.45,0.45); BLK=(0.05,0.05,0.05); NAVY=(0.08,0.25,0.62)


def build_text(questions, out_pdf, header, title_lines, note=None):
    W, H = A4; c = rcanvas.Canvas(out_pdf, pagesize=A4); pno=[0]

    def newpage(h=True):
        c.showPage(); pno[0] += 1
        if h:
            c.setFont("DJ", 7.5); c.setFillColorRGB(*GRY)
            c.drawRightString(W-13*mm, H-9*mm, header); c.setFillColorRGB(0,0,0)

    c.setFont("DJB", 19); y = H/2+30*mm
    for t in title_lines:
        c.drawCentredString(W/2, y, t); y -= 10*mm
    c.setFont("DJ", 11)
    c.drawCentredString(W/2, y-6*mm, "%d soru  •  kaynak kitap sayfası her sorunun altında" % len(questions))
    if note:
        c.setFont("DJI", 9.2); c.setFillColorRGB(*GRY)
        yy = y-18*mm
        for ln in note:
            c.drawCentredString(W/2, yy, ln); yy -= 5.6*mm
        c.setFillColorRGB(0,0,0)
    newpage()

    LM, TOP, BOT, GAP = 12*mm, H-15*mm, 13*mm, 6*mm
    COLW = (W-2*LM-GAP)/2; colx=[LM, LM+COLW+GAP]; col=0; y=TOP

    def wrap(runs, size, width):
        out=[]; cur=[]; cw=0.0
        for txt, f in runs:
            for w_ in txt.split(" "):
                if not w_: continue
                ww = pdfmetrics.stringWidth(w_+" ", f, size)
                if cw+ww > width and cur: out.append(cur); cur=[]; cw=0.0
                cur.append((w_+" ", f)); cw += ww
        if cur: out.append(cur)
        return out

    for idx, q in enumerate(questions, start=1):
        qt, opts, cor, src, flag, exp = q
        tag = "[Çıkmış soru – %s, %s]" % (flag[0], flag[1]) if isinstance(flag, tuple) else "[Kitap]"
        B=[]; NW = pdfmetrics.stringWidth("%d.  " % idx, "DJB", 9.2)
        B.append(("hang", wrap([(qt,"DJB")], 9.2, COLW-NW), 9.2, RED, NW, "%d." % idx, 0))
        OW = pdfmetrics.stringWidth("A) ", "DJB", 8.6)
        for i, o in enumerate(opts):
            B.append(("hang", wrap([(o,"DJ")], 8.6, COLW-4.5*mm-OW), 8.6, RED, OW, "%s)" % "ABCDE"[i], 4.5*mm))
        B += [("gap",3), ("ans",cor,tag), ("gap",2),
              ("rich", wrap([(exp,"DJBI")], 8.2, COLW), 8.2, BLK), ("gap",2)]
        ci = "ABCDE".index(cor)
        for i, o in enumerate(opts):
            if i == ci: continue
            ot = o if len(o) <= 72 else o[:72].rsplit(" ",1)[0]+"..."
            B.append(("rich", wrap([(ot,"DJB"),("; doğru cevap değildir.","DJ")], 8.0, COLW), 8.0, BLK))
        h = sum(it[1] if it[0]=="gap" else (9.0*1.35 if it[0]=="ans" else len(it[1])*it[2]*1.3) for it in B)
        h += 2*mm + 6.6*mm + 5*mm
        if y-h < BOT:
            col += 1
            if col > 1: col = 0; newpage()
            y = TOP
        x = colx[col]
        for it in B:
            if it[0] == "gap": y -= it[1]; continue
            if it[0] == "ans":
                c.setFillColorRGB(*BLK); c.setFont("DJBI", 9.0); t = "Doğru cevap: %s" % it[1]
                c.drawString(x, y-9.0, t); c.setFillColorRGB(*GRY); c.setFont("DJ", 7.4)
                c.drawString(x+pdfmetrics.stringWidth(t,"DJBI",9.0)+3*mm, y-8.8, it[2]); y -= 9.0*1.35; continue
            if it[0] == "hang":
                _, ls, size, colr, nw, lbl, left = it
                c.setFillColorRGB(*colr); c.setFont("DJB", size); c.drawString(x+left, y-size, lbl)
                for run in ls:
                    cx = x+left+nw
                    for txt, f in run:
                        c.setFont(f, size); c.drawString(cx, y-size, txt); cx += pdfmetrics.stringWidth(txt, f, size)
                    y -= size*1.3
                continue
            _, ls, size, colr = it; c.setFillColorRGB(*colr)
            for run in ls:
                cx = x
                for txt, f in run:
                    c.setFont(f, size); c.drawString(cx, y-size, txt); cx += pdfmetrics.stringWidth(txt, f, size)
                y -= size*1.3
        y -= 2*mm; bh = 6.6*mm
        c.setFillColorRGB(*NAVY); c.roundRect(x, y-bh, COLW, bh, 2.2*mm, stroke=0, fill=1)
        c.setFillColorRGB(1,1,1); c.setFont("DJB", 7.4)
        c.drawCentredString(x+COLW/2, y-bh+2.3*mm, src)
        c.setFillColorRGB(0,0,0); y -= bh+5*mm

    newpage(); c.setFont("DJB", 13); c.drawCentredString(W/2, H-28*mm, "CEVAP ANAHTARI")
    colw = (W-36*mm)/6; y = H-42*mm; c.setFont("DJ", 9.2); i = 0
    while i < len(questions):
        if y < 20*mm: newpage(); c.setFont("DJ", 9.2); y = H-24*mm
        for cc in range(6):
            if i >= len(questions): break
            c.drawString(18*mm+cc*colw, y, "%d. %s" % (i+1, questions[i][2])); i += 1
        y -= 5.6*mm
    c.showPage(); c.save(); return out_pdf


def shuffle_text(Q, seed=20261129):
    import random
    rnd = random.Random(seed); out=[]
    for q in Q:
        qt, opts, cor, src, flag, exp = q
        ci = "ABCDE".index(cor); pairs = list(enumerate(opts)); rnd.shuffle(pairs)
        new_opts = tuple(o for _, o in pairs)
        new_cor = "ABCDE"[[i for i,(oi,_) in enumerate(pairs) if oi == ci][0]]
        out.append((qt, new_opts, new_cor, src, flag, exp))
    return out
