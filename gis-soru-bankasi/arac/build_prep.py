# -*- coding: utf-8 -*-
# Pratik defterlerinden (preparat / maket fotoğrafı) soru PDF'i üretir.
# Soru biçimi: (soru, (A..E), "dogru", sayfa, flag, hedef, mod, aciklama)
#   mod "photo": hedef = sayfadaki görselin büyüklük sırası (0 = en büyük) -> görsel olduğu gibi
#   mod "show" : hedef = (x,y,w,h) piksel kutusu -> kırmızı çerçeve + ok
#   mod "mask" : hedef = (x,y,w,h) -> kırmızı dolu kutu (etiketi kapatır) + ok
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdfplumber
from PIL import Image, ImageDraw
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
DPI = 200
RED=BS.RED; GRY=BS.GRY; BLK=BS.BLK
ARR=(214,0,0)


def build_prep(src_pdf, questions, out_pdf, header, title_lines, wd, atlas_pages=None, jq=62):
    os.makedirs(wd, exist_ok=True)
    pages_needed = sorted(set(q[3] for q in questions) | set(atlas_pages or []))
    for pg in pages_needed:
        p = os.path.join(wd, "p-%03d.png" % pg)
        if not os.path.exists(p):
            os.system('pdftoppm -r %d -png -f %d -l %d "%s" %s/t%d >/dev/null 2>&1' % (DPI, pg, pg, src_pdf, wd, pg))
            for f in os.listdir(wd):
                if f.startswith("t%d-" % pg) and f.endswith(".png"):
                    os.rename(os.path.join(wd, f), p); break
    pdf = pdfplumber.open(src_pdf)
    SC = DPI / 72.0
    imboxes = {}
    for pg in pages_needed:
        page = pdf.pages[pg-1]
        ims = sorted((page.images or []), key=lambda im: -(im["x1"]-im["x0"])*(im["bottom"]-im["top"]))
        imboxes[pg] = [(max(0,im["x0"]*SC), max(0,im["top"]*SC), im["x1"]*SC, im["bottom"]*SC) for im in ims]
    pdf.close()

    crops = {}
    for idx, q in enumerate(questions, start=1):
        pg, target, mode = q[3], q[5], q[6]
        im = Image.open(os.path.join(wd, "p-%03d.png" % pg)).convert("RGB")
        if mode == "photo":
            rank = target if isinstance(target, int) else 0
            bx = imboxes[pg][rank] if rank < len(imboxes[pg]) else (0, 0, im.width, im.height)
            x0, y0, x1, y1 = [int(v) for v in bx]
            x0 = max(0, x0+2); y0 = max(0, y0+2); x1 = min(im.width, x1-2); y1 = min(im.height, y1-2)
            cr = im.crop((x0, y0, x1, y1))
        else:
            x, y, w, h = target
            cw, ch = max(1000, w+560), max(520, h+420)
            cx, cy = x+w/2.0, y+h/2.0
            x0 = int(max(0, min(im.width-cw, cx-cw/2))); y0 = int(max(0, min(im.height-ch, cy-ch/2)))
            x1 = int(min(im.width, x0+cw)); y1 = int(min(im.height, y0+ch))
            cr = im.crop((x0, y0, x1, y1)); d = ImageDraw.Draw(cr)
            bx0, by0, bx1, by1 = x-x0-6, y-y0-5, x+w-x0+6, y+h-y0+5
            if mode == "mask":
                d.rectangle([bx0, by0, bx1, by1], fill=ARR, outline=(255,255,255), width=3)
            else:
                d.rectangle([bx0, by0, bx1, by1], outline=ARR, width=5)
            ay = int((by0+by1)/2); hh = 11
            if bx0 > 120:
                tip = bx0-8; tail = tip-86
                d.line([tail, ay, tip, ay], fill=ARR, width=7)
                d.polygon([(tip,ay),(tip-2*hh,ay-hh),(tip-2*hh,ay+hh)], fill=ARR)
            else:
                tip = bx1+8; tail = tip+86
                d.line([tip, ay, tail, ay], fill=ARR, width=7)
                d.polygon([(tip,ay),(tip+2*hh,ay-hh),(tip+2*hh,ay+hh)], fill=ARR)
        if cr.width > 1500:
            cr = cr.resize((1500, int(cr.height*1500/cr.width)), Image.LANCZOS)
        p = os.path.join(wd, "crop-%04d.jpg" % idx)
        cr.save(p, "JPEG", quality=86, optimize=True); crops[idx] = p

    W, H = BS.PAGE; c = rcanvas.Canvas(out_pdf, pagesize=BS.PAGE); pno = [0]

    BOOK = os.environ.get("BOOKNAME", "GİS KURULU SORU BANKASI")
    CHAP = (title_lines[0] if title_lines else header)

    def newpage(h=True):
        if h: BS.page_foot(c, W, pno[0]+1)
        c.showPage(); pno[0] += 1
        if h: BS.running_head(c, W, H, BOOK, CHAP)

    BS.ribbon(c, W, H, title_lines, y_top=H-70)
    y = H-150
    c.setFont("DJ", 8.5)
    c.drawCentredString(W/2, y-6*mm, "%d pratik sorusu  •  preparat/maket görüntüleri  •  cevaplar altında" % len(questions))
    c.drawCentredString(W/2, y-14*mm, "Kaynak: kurulun kendi pratik defteri  •  Cevap anahtarı sonda")
    newpage(False)

    apo = {}
    if atlas_pages:
        c.setFont("DJB", 13); c.drawCentredString(W/2, H/2, "PRATİK DEFTERİ SAYFALARI"); newpage(False)
        for pg in atlas_pages:
            src = os.path.join(wd, "p-%03d.png" % pg)
            jpg = os.path.join(wd, "page-%03d.jpg" % pg)
            if not os.path.exists(jpg):
                Image.open(src).convert("RGB").save(jpg, "JPEG", quality=jq, optimize=True)
            iw, ih = Image.open(jpg).size; PW = iw*72.0/DPI; PH = ih*72.0/DPI
            c.setPageSize((PW, PH)); c.drawImage(jpg, 0, 0, PW, PH)
            lbl = "Bu PDF'te sayfa %d  •  defter sayfa %d" % (pno[0]+1, pg)
            c.setFont("DJB", 7.6); tw = pdfmetrics.stringWidth(lbl, "DJB", 7.6)
            c.setFillColorRGB(*RED); c.roundRect((PW-tw-8*mm)/2, 2.4*mm, tw+8*mm, 5.4*mm, 1.8*mm, stroke=0, fill=1)
            c.setFillColorRGB(1,1,1); c.drawCentredString(PW/2, 4.2*mm, lbl); c.setFillColorRGB(0,0,0)
            apo[pg] = pno[0]+1; c.showPage(); pno[0] += 1
        c.setPageSize((W, H))

    c.setFont("DJB", 13); c.drawCentredString(W/2, H/2, "PRATİK SORULARI"); newpage()
    LM = BS.MARGIN_L; TOP = H-BS.MARGIN_T-11; BOT = BS.MARGIN_B; GAP = BS.COLGAP
    COLW = BS.COLW; colx = [LM, LM+COLW+GAP]; col = 0; y = TOP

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
        qt, opts, cor, pg, flag, target, mode, exp = q
        tag = "[Çıkmış soru – %s, %s]" % (flag[0], flag[1]) if isinstance(flag, tuple) else "[Pratik]"
        B = []; NW = pdfmetrics.stringWidth("%d.  " % idx, "DJB", BS.S_Q)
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
        iw, ihh = Image.open(crops[idx]).size; ihp = min(COLW*ihh/iw, 56*mm)
        h += 2*mm + ihp + 2*mm + 4.4*mm
        BLOCKS.append({"B": B, "h": h, "ihp": ihp, "img": crops[idx], "pg": pg})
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
            B = blk["B"]; ihp = blk["ihp"]; pg = blk["pg"]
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
                c.setFillColorRGB(0,0,0)
            y -= 2*mm; c.drawImage(blk["img"], x, y-ihp, COLW, ihp)
            c.setStrokeColorRGB(*BS.RED); c.setLineWidth(0.7); c.rect(x, y-ihp, COLW, ihp, stroke=1, fill=0)
            y -= ihp
            y -= 2*mm; bh = 4.4*mm; c.setFillColorRGB(*RED); c.roundRect(x, y-bh, COLW, bh, 1.6*mm, stroke=0, fill=1)
            c.setFillColorRGB(1,1,1); c.setFont("DJB", BS.S_BAND)
            lbl = ("Bu PDF'te sayfa %d (defter s.%d)" % (apo[pg], pg)) if pg in apo else ("Pratik defteri s.%d" % pg)
            c.drawCentredString(x+COLW/2, y-bh+1.4*mm, lbl)
            c.setFillColorRGB(0,0,0); y -= bh
            if bi < len(items)-1: y -= gap

    newpage(); BS.ribbon(c, W, H, ["CEVAP ANAHTARI"], y_top=H-20*mm, h=11*mm)
    colw = (W-36*mm)/6; y = H-42*mm; c.setFont("DJ", 9.2); i = 0
    while i < len(questions):
        if y < 20*mm: newpage(); c.setFont("DJ", 9.2); y = H-24*mm
        for cc in range(6):
            if i >= len(questions): break
            qq = questions[i]
            c.drawString(18*mm+cc*colw, y, "%d. %s%s" % (i+1, qq[2], "*" if isinstance(qq[4], tuple) else ""))
            i += 1
        y -= 5.6*mm
    c.showPage(); c.save(); return out_pdf


def shuffle_prep(Q, seed=20261128):
    import random
    rnd = random.Random(seed); out = []
    for q in Q:
        qt, opts, cor, pg, flag, target, mode, exp = q
        ci = "ABCDE".index(cor); pairs = list(enumerate(opts)); rnd.shuffle(pairs)
        new_opts = tuple(o for _, o in pairs)
        new_cor = "ABCDE"[[i for i,(oi,_) in enumerate(pairs) if oi == ci][0]]
        out.append((qt, new_opts, new_cor, pg, flag, target, mode, exp))
    return out
