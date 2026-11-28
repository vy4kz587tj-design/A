# -*- coding: utf-8 -*-
# Kitap kaynaklı sorular için (görselsiz) PDF üretici.
# Soru biçimi: (soru, (A..E), "dogru", kaynak_etiketi, flag, aciklama)
import os, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rcanvas
import bookstyle as BS

LB = "/usr/share/fonts/truetype/liberation/"
for n, f in [("DJ","Regular"),("DJB","Bold"),("DJI","Italic"),("DJBI","BoldItalic")]:
    pdfmetrics.registerFont(TTFont(n, LB+"LiberationSans-%s.ttf" % f))
pdfmetrics.registerFont(TTFont("DJV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
RED=BS.RED; GRY=BS.GRY; BLK=BS.BLK; NAVY=(0.08,0.25,0.62)
ARR=(214,0,0)


def build_text(questions, out_pdf, header, title_lines, note=None):
    W, H = BS.PAGE; c = rcanvas.Canvas(out_pdf, pagesize=BS.PAGE); pno=[0]

    BOOK = os.environ.get("BOOKNAME", "GİS KURULU SORU BANKASI")
    CHAP = (title_lines[0] if title_lines else header)

    def newpage(h=True):
        if h: BS.page_foot(c, W, pno[0]+1)
        c.showPage(); pno[0] += 1
        if h: BS.running_head(c, W, H, BOOK, CHAP)

    BS.ribbon(c, W, H, title_lines, y_top=H-70)
    y = H-150
    c.setFont("DJ", 8.5)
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

    BLOCKS = []
    for idx, q in enumerate(questions, start=1):
        qt, opts, cor, src, flag, exp = q
        tag = "[Çıkmış soru – %s, %s]" % (flag[0], flag[1]) if isinstance(flag, tuple) else "[Kitap]"
        B=[]; NW = pdfmetrics.stringWidth("%d.  " % idx, "DJB", BS.S_Q)
        B.append(("hang", wrap([(qt,"DJB")],BS.S_Q,COLW-NW),BS.S_Q, RED, NW, "%d." % idx, 0, RED, True, False))
        OW = pdfmetrics.stringWidth("A) ", "DJB", BS.S_OPT)
        ci0 = "ABCDE".index(cor)
        for i, o in enumerate(opts):
                B.append(("hang", wrap([(o,"DJB" if i==ci0 else "DJ")],BS.S_OPT,COLW-3.4*mm-OW),BS.S_OPT, RED, OW, "%s)" % "ABCDE"[i], 3.4*mm, RED, False, i==ci0))
        B += [("gap",5), ("ans",cor,tag), ("gap",2),
              ("rich", wrap([(exp,"DJBI")], BS.S_EXP, COLW), BS.S_EXP, BLK), ("gap",3), ("head","DİĞER ŞIKLAR",BS.S_HEAD)]
        ci = "ABCDE".index(cor)
        for i, o in enumerate(opts):
            if i == ci: continue
            ot = o if len(o) <= 72 else o[:72].rsplit(" ",1)[0]+"..."
            B.append(("rich", wrap([(ot,"DJB"),(" – doğru cevap değildir.","DJ")], BS.S_DIS, COLW-3.0*mm), BS.S_DIS, BLK, "b"))
        h = sum(it[1] if it[0]=="gap" else (BS.S_ANS*BS.LEAD if it[0]=="ans" else (it[2]*1.6 if it[0]=="head" else len(it[1])*it[2]*BS.LEAD)) for it in B)
        h += 2*mm + 4.4*mm
        BLOCKS.append({"B": B, "h": h, "src": src})
    COLH = TOP-BOT; GMIN = 5*mm; GMAX = 40*mm
    COLS = []; cur = []; used = 0.0
    for b in BLOCKS:
        add = b["h"]+(GMIN if cur else 0)
        if cur and used+add > COLH:
            COLS.append(cur); cur = []; used = 0.0; add = b["h"]
        cur.append(b); used += add
    if cur: COLS.append(cur)
    col = -1
    for items in COLS:
        col += 1
        if col > 1: col = 0; newpage()
        hsum = sum(b["h"] for b in items); n = len(items)
        gap = GMIN if n < 2 else min(GMAX, max(GMIN, (COLH-hsum)/(n-1)))
        y = TOP; x = colx[col]
        for bi, blk in enumerate(items):
            B = blk["B"]; src = blk["src"]
            for it in B:
                if it[0] == "gap": y -= it[1]; continue
                if it[0] == "ans":
                    c.setFillColorRGB(*BLK); c.setFont("DJBI", BS.S_ANS); t = "Doğru cevap: %s" % it[1]
                    c.drawString(x, y-BS.S_ANS, t); c.setFillColorRGB(*GRY); c.setFont("DJ", BS.S_TAG)
                    c.drawString(x+pdfmetrics.stringWidth(t,"DJBI",BS.S_ANS)+2*mm, y-BS.S_ANS, it[2]); y -= BS.S_ANS*BS.LEAD; continue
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
                    c.setFillColorRGB(*colr); c.setFont("DJB", size); c.drawString(x+left, y-size, lbl)
                    c.setFillColorRGB(*tcol)
                    availw = COLW-left-nw; lastw = 0.0
                    for li, run in enumerate(ls):
                        if li == len(ls)-1: lastw = sum(pdfmetrics.stringWidth(t, f, size) for t, f in run)
                        cx = x+left+nw
                        extra = BS.justify_gap(run, size, availw, li == len(ls)-1)
                        for wi, (txt, f) in enumerate(run):
                            c.setFont(f, size); c.drawString(cx, y-size, txt)
                            wsp = pdfmetrics.stringWidth(txt, f, size)
                            if uline and BS.should_underline(txt):
                                ww = pdfmetrics.stringWidth(txt.rstrip(), f, size)
                                c.setStrokeColorRGB(*tcol); c.setLineWidth(0.6)
                                c.line(cx, y-size-1.3, cx+ww, y-size-1.3)
                            cx += wsp+(extra if wi < len(run)-1 else 0)
                        y -= size*BS.LEAD
                    if hl:
                        c.setFillColorRGB(*BS.CHECK); c.setFont("DJV", size*0.92)
                        c.drawString(x+left+nw+min(lastw+2.5, availw-7), y+size*BS.LEAD-size, "\u2713")
                        c.setFillColorRGB(0, 0, 0)
                    continue
                if it[0] == "head":
                    BS.red_label(c, x, y-it[2], it[1], it[2]); y -= it[2]*1.6; continue
                ls, size, colr = it[1], it[2], it[3]
                bullet = (len(it) > 4 and it[4] == "b")
                c.setFillColorRGB(*colr)
                ind = 3.0*mm if bullet else 0
                for li, run in enumerate(ls):
                    cx = x+ind
                    if bullet and li == 0:
                        c.setFillColorRGB(*BS.RED); c.setFont("DJB", size); c.drawString(x, y-size, "•")
                        c.setFillColorRGB(*colr)
                    extra = BS.justify_gap(run, size, COLW-ind, li == len(ls)-1)
                    for wi, (txt, f) in enumerate(run):
                        c.setFont(f, size); c.drawString(cx, y-size, txt)
                        cx += pdfmetrics.stringWidth(txt, f, size)+(extra if wi < len(run)-1 else 0)
                    y -= size*BS.LEAD
            y -= 2*mm; bh = 4.4*mm
            c.setFillColorRGB(*BS.RED); c.roundRect(x, y-bh, COLW, bh, 1.6*mm, stroke=0, fill=1)
            c.setFillColorRGB(1,1,1); c.setFont("DJB", BS.S_BAND)
            c.drawCentredString(x+COLW/2, y-bh+1.4*mm, src)
            c.setFillColorRGB(0,0,0); y -= bh
            if bi < len(items)-1: y -= gap

    newpage(); BS.ribbon(c, W, H, ["CEVAP ANAHTARI"], y_top=H-20*mm, h=11*mm)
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
