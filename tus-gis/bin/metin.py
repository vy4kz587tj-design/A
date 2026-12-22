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
    """tek sayfa OCR; OMP_THREAD_LIMIT=1 olmadan tesseract çok iş parçacığında dakikalarca takılıyordu"""
    with tempfile.TemporaryDirectory() as d:
        base = os.path.join(d, "p")
        subprocess.run(["pdftoppm", "-r", "200", "-f", str(i), "-l", str(i), "-gray", "-singlefile", pdf, base],
                       check=True, capture_output=True)
        try:
            return subprocess.run(["tesseract", base + ".pgm", "-", "-l", "tur+eng"], capture_output=True, text=True,
                                  timeout=90, env=dict(os.environ, OMP_THREAD_LIMIT="1")).stdout
        except subprocess.TimeoutExpired:
            print(f"OCR zaman aşımı: sayfa {i}", file=sys.stderr); return ""


def pdf_pages(pdf):
    c, need = ocr_pages(pdf)
    from concurrent.futures import ThreadPoolExecutor
    ham = subprocess.run(["pdftotext", pdf, "-"], capture_output=True, text=True).stdout.split("\f")
    ham += [""] * (c.page_count - len(ham))
    sec = [i for i in range(1, c.page_count + 1) if i in need or len(ham[i - 1].strip()) < 20]
    with ThreadPoolExecutor(4) as ex: oku = dict(zip(sec, ex.map(lambda i: ocr(pdf, i), sec)))
    out = {i: (oku.get(i) or ham[i - 1]).strip() for i in range(1, c.page_count + 1)}
    return out, len(sec)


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
