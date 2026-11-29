# -*- coding: utf-8 -*-
import os, sys, subprocess, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
import tus, td
from io import BytesIO
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from pypdf import PdfReader, PdfWriter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = sys.argv[1]; outp = sys.argv[2]
SRC = [("ANATOMİ PRATİK ATLASI (LAB)", "GİS Komitesi · model fotoğrafları, yapılar etiketli · Ağız, farinks, özofagus, karın, mide, bağırsak, karaciğer, pankreas", os.path.join(ROOT, "qb2/an_komite4_pratik.pdf")),
       ("HİSTOLOJİ PRATİK NOTLARI (LAB)", "GİS Histoloji laboratuvarı · preparat görüntüleri ve el notları", os.path.join(ROOT, "qb2/hi_gis_lab_furkan.pdf"))]
buf = BytesIO(); c = canvas.Canvas(buf, pagesize=(td.W, td.H)); tmp = os.path.join(ROOT, "qb2/lab_pages"); os.makedirs(tmp, exist_ok=True)
for title, sub, pdf in SRC:
    c.setFillColorRGB(*td.TABBG); c.rect(0, td.H * 0.52, td.W, 150, stroke=0, fill=1); c.setFillColorRGB(1, 1, 1)
    f = 26 if len(title) > 22 else 34
    tus.draw(c, (td.W - tus.tw(title, "LSB", f)) / 2, td.H * 0.52 + 80, title, "LSB", f)
    for k, line in enumerate(tus.wrap(sub, "LS", 11, td.W - 120)): tus.draw(c, (td.W - tus.tw(line, "LS", 11)) / 2, td.H * 0.52 + 48 - k * 15, line, "LS", 11)
    c.showPage()
    n = int(subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout.split("Pages:")[1].split()[0])
    subprocess.run(["pdftoppm", "-r", "150", "-jpeg", "-jpegopt", "quality=82", pdf, os.path.join(tmp, os.path.basename(pdf)[:-4])], check=True, capture_output=True)
    for pf in sorted(glob.glob(os.path.join(tmp, os.path.basename(pdf)[:-4] + "-*.jpg"))):
        im = Image.open(pf); s = min(td.W / im.width, td.H / im.height); w, h = im.width * s, im.height * s
        c.drawImage(ImageReader(pf), (td.W - w) / 2, (td.H - h) / 2, w, h); c.showPage()
c.save()
ap = PdfReader(BytesIO(buf.getvalue())); b = PdfReader(base); wr = PdfWriter()
for p in b.pages: wr.add_page(p)
for p in ap.pages: wr.add_page(p)
wr.add_metadata({"/Title": "GİS Komitesi – Tüm TUS Soruları (v4, pratik atlası ekli)"}); wr.write(outp)
print(outp, os.path.getsize(outp) / 1e6, "MB", len(wr.pages), "sayfa")
