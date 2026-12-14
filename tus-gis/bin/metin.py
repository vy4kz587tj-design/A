#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Slayt/banka dosyasını sayfa sayfa metne çevirir → slides/txt/<deste>.txt ('=== SLAYT i ===').
PDF : pdf-inspector metin/taranmış sayfa ayrımı yapar; taranmış sayfalar tesseract (tur+eng, 300 dpi) ile OCR'lanır.
PPTX/DOCX : markitdown.
Kullanım: python3 -I bin/metin.py <dosya> [deste]
          python3 -I bin/metin.py --sinifla <pdf|klasör> ...   (tür + OCR gereken sayfa sayısı)"""
import os, sys, re, glob, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ocr_pages(pdf):
    try:
        import pdf_inspector
    except ImportError:   # paket yoksa: sayfa sayısı pdfinfo'dan, OCR kararı yalnız karakter sayısından (<20)
        from types import SimpleNamespace
        out = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
        return SimpleNamespace(page_count=int(re.search(r"Pages:\s+(\d+)", out).group(1)), pdf_type="?"), set()
    c = pdf_inspector.classify_pdf(pdf)
    return c, {i + 1 for i in c.pages_needing_ocr}


def ocr(pdf, i):
    with tempfile.TemporaryDirectory() as d:
        base = os.path.join(d, "p")
        subprocess.run(["pdftoppm", "-r", "300", "-f", str(i), "-l", str(i), "-png", "-singlefile", pdf, base],
                       check=True, capture_output=True)
        return subprocess.run(["tesseract", base + ".png", "-", "-l", "tur+eng"],
                              capture_output=True, text=True).stdout


def pdf_pages(pdf):
    c, need = ocr_pages(pdf)
    out = {}
    for i in range(1, c.page_count + 1):
        t = subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), pdf, "-"],
                           capture_output=True, text=True).stdout
        if i in need or len(t.strip()) < 20:
            t = ocr(pdf, i) or t
        out[i] = t.strip()
    return out, len(need)


def office_pages(path):
    from markitdown import MarkItDown
    md = MarkItDown().convert(path).text_content
    parts = re.split(r"<!--\s*Slide number:\s*(\d+)\s*-->", md)
    if len(parts) < 3:
        return {1: md.strip()}
    return {int(parts[k]): parts[k + 1].strip() for k in range(1, len(parts) - 1, 2)}


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "--sinifla":
        files = []
        for x in a[1:]:
            files += sorted(glob.glob(os.path.join(x, "**", "*.pdf"), recursive=True)) if os.path.isdir(x) else [x]
        for f in files:
            try:
                c, need = ocr_pages(f)
                print(f"{c.pdf_type:12} {len(need):4}/{c.page_count:<4} OCR  {os.path.basename(f)}")
            except Exception as e:
                print(f"{'HATA':12} {str(e)[:40]}  {os.path.basename(f)}")
        return
    src = a[0]
    deck = a[1] if len(a) > 1 else os.path.splitext(os.path.basename(src))[0]
    if src.lower().endswith(".pdf"):
        pages, n_ocr = pdf_pages(src)
    else:
        pages, n_ocr = office_pages(src), 0
    os.makedirs(os.path.join(ROOT, "slides", "txt"), exist_ok=True)
    out = os.path.join(ROOT, "slides", "txt", f"{deck}.txt")
    with open(out, "w", encoding="utf-8") as f:
        for i in sorted(pages):
            f.write(f"=== SLAYT {i} ===\n{pages[i]}\n")
    print(f"{out}: {len(pages)} sayfa, {n_ocr} OCR")


if __name__ == "__main__":
    main()
