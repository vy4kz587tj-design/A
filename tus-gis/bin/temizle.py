# -*- coding: utf-8 -*-
"""El yazısı / karalama temizliği: not uygulamaları çizimleri sayfa akışının SONUNA eğri (Bezier) yol olarak ekler.
   PowerPoint çıktısında slaytın kendisi BDC…EMC içindedir: son EMC'den sonrası (metin/resim yoksa) tümüyle kesilir.
   EMC'si olmayan sayfada son metin/resimden sonraki eğri içeren yollar silinir, düz çizgiler (slaytın okları) kalır.
Kullanım: python3 -I bin/temizle.py <kaynak.pdf> <hedef.pdf> [--at 2,3] [--al 5,7,9]   [--kes]   (--at: sayfayı çıkar, --al: yalnız bu sayfalar, --kes: son metin/resimden sonraki her çizimi sil)
"""
import sys
import pikepdf

YOL = {"m", "l", "c", "v", "y", "h", "re"}
BOYA = {"S", "s", "f", "F", "f*", "B", "B*", "b", "b*"}
ICERIK = {"Tj", "TJ", "'", '"', "Do", "INLINE IMAGE", "EI", "sh"}


def temizle(sayfa, kes=False):
    """sayfanın içerik akışından karalamaları çıkarır → silinen yol sayısı"""
    ops = list(pikepdf.parse_content_stream(sayfa)); ad = [str(o) for _, o in ops]
    son = max([i for i, a in enumerate(ad) if a in ICERIK] or [-1])
    emc = max([i for i, a in enumerate(ad) if a == "EMC"] or [-1])
    if kes: emc = max(emc, son)
    if emc >= son >= 0:                      # slayt içeriği bitti; kalan her şey sonradan eklenen çizim
        sil = sum(a in BOYA for a in ad[emc + 1:])
        if sil:
            acik = ad[:emc + 1].count("q") - ad[:emc + 1].count("Q")
            sayfa.Contents = PDF.make_stream(pikepdf.unparse_content_stream(ops[:emc + 1] + [([], pikepdf.Operator("Q"))] * acik))
        return sil
    cik, yol, egri, sil = ops[:son + 1], [], False, 0
    for (arg, op), a in zip(ops[son + 1:], ad[son + 1:]):
        if a in YOL:
            yol.append((arg, op)); egri = egri or a in ("c", "v", "y"); continue
        if yol:
            if egri and a in BOYA:
                sil += 1; yol, egri = [], False; continue
            cik += yol; yol, egri = [], False
        cik.append((arg, op))
    if sil: sayfa.Contents = PDF.make_stream(pikepdf.unparse_content_stream(cik))
    return sil


def sayilar(s):
    out = []
    for x in s.split(","):
        a, _, b = x.partition("-"); out += range(int(a), int(b or a) + 1)
    return out


if __name__ == "__main__":
    src, dst = sys.argv[1:3]; A = sys.argv[3:]
    at = set(sayilar(A[A.index("--at") + 1])) if "--at" in A else set()
    PDF = pikepdf.open(src); al = sayilar(A[A.index("--al") + 1]) if "--al" in A else range(1, len(PDF.pages) + 1)
    al = [n for n in al if n not in at]; say = {n: temizle(PDF.pages[n - 1], "--kes" in A) for n in al}
    yeni = pikepdf.new()
    for n in al: yeni.pages.append(PDF.pages[n - 1])
    yeni.remove_unreferenced_resources(); yeni.save(dst, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
    print(f"{dst}: {len(al)} sayfa, karalaması silinen {sum(1 for v in say.values() if v)}, silinen çizgi {sum(say.values())}")
