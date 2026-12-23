# -*- coding: utf-8 -*-
"""PDF'teki JPEG resimleri yeniden sıkıştırır (çözünürlük aynı kalır, yalnız JPEG kalitesi düşer).
Kullanım: python3 -I bin/sikis.py <pdf> [kalite] [hedef_MB]
Kalite verilmezse hedef boyuta (varsayılan 58 MB) ulaşana kadar 80, 72, 64, 56, 48 denenir."""
import io, os, sys
import pikepdf
from PIL import Image

SINIR = 60_000_000


def _resimler(pdf):
    gor = set()
    for sayfa in pdf.pages:
        kaynak = sayfa.get("/Resources", {})
        for nesne in (kaynak.get("/XObject", {}) or {}).values():
            try:
                if nesne.get("/Subtype") == "/Image" and nesne.objgen not in gor:
                    gor.add(nesne.objgen); yield nesne
            except Exception:
                continue


def sikistir(yol, kalite, cikti):
    with pikepdf.open(yol) as pdf:
        for im in _resimler(pdf):
            filt = im.get("/Filter")
            adlar = [str(filt)] if not isinstance(filt, pikepdf.Array) else [str(f) for f in filt]
            if "/DCTDecode" not in adlar:
                continue
            try:
                ham = im.read_raw_bytes()
                if "/ASCII85Decode" in adlar:          # reportlab ASCII85 ile gömüyor: %25 şişme
                    import base64
                    t = ham.lstrip(b"<~")
                    ham = base64.a85decode(t[:t.rfind(b"~>")] if b"~>" in t else t, adobe=False)
                g = Image.open(io.BytesIO(ham))
                if g.mode not in ("RGB", "L"):
                    g = g.convert("RGB")
                buf = io.BytesIO(); g.save(buf, "JPEG", quality=kalite, optimize=True, progressive=False)
                yeni = buf.getvalue()
                if len(yeni) < len(ham) * 0.97:
                    im.write(yeni, filter=pikepdf.Name("/DCTDecode"))
            except Exception:
                continue
        pdf.save(cikti, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
    return os.path.getsize(cikti)


def kur(yol, kalite=None, hedef=58_000_000):
    bas = os.path.getsize(yol)
    gecici = yol + ".tmp"
    for k in ([kalite] if kalite else [80, 72, 64, 56, 48]):
        boy = sikistir(yol, k, gecici)
        print(f"  q{k}: {boy/1e6:.1f} MB")
        if boy <= hedef or kalite:
            break
    os.replace(gecici, yol)
    print(f"{yol}: {bas/1e6:.1f} -> {os.path.getsize(yol)/1e6:.1f} MB")
    return yol


if __name__ == "__main__":
    a = sys.argv[1:]
    kur(a[0], int(a[1]) if len(a) > 1 else None, int(float(a[2]) * 1e6) if len(a) > 2 else 58_000_000)
