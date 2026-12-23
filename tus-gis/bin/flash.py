# -*- coding: utf-8 -*-
"""Netter Anatomy Flash Cards (Hansen) -> GİS 'okla göster' soruları: qb/flash_q.json + img/flash/*.jpg"""
import os, re, json, sys, hashlib, random
import pdfplumber
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "fc/anat_flash_a.pdf")
# (ön yüz sayfası, kısa Türkçe başlık)
CARDS = [(27, "Dişler"), (29, "Diş"), (71, "Dil"), (73, "Dil"), (75, "Dil"), (83, "Farinks Kasları"), (85, "Farinks Kasları"), (87, "Farinks Kasları"), (89, "Farinks Kasları"),
         (151, "Ağız ve Farinks Venleri"), (159, "Parotis Bezi ve Yüzeyel Yüz"), (171, "Tükürük Bezleri"), (175, "Farinks (Açılmış, Arkadan)"), (235, "Özofagus Kas Yapısı"),
         (241, "Özofagus Sinirleri"), (303, "İnguinal Kanal"), (305, "Mide, Karaciğer ve Dalak Arterleri"), (307, "Kalın Bağırsak Arterleri"), (315, "V. Portae Kolları"),
         (317, "Omentum Majus"), (319, "Bursa Omentalis (Mide Yukarı Kalkık)"), (321, "Bursa Omentalis (Kesit)"), (323, "Safra Kesesi ve Ekstrahepatik Safra Yolları"),
         (325, "Karaciğer Yüzleri"), (327, "Mide/Bağırsak Mukoza ve Kas Yapısı"), (329, "Mide/Bağırsak Mukoza ve Kas Yapısı"), (333, "Karın Duvarı ve Organlar"),
         (335, "Karın Kesiti"), (337, "Karın Kesiti"), (357, "Anorektal Kaslar"), (369, "Rektum ve Anal Kanal Venleri")]
NUM = re.compile(r"^\d{1,2}$")


def parse_back(pg):
    ws = sorted(pg.extract_words(), key=lambda w: (round(w["top"] / 3), w["x0"]))
    txt = []; comment = []; seen = False
    for w in ws:
        if w["text"].startswith("Comment"): seen = True
        (comment if seen else txt).append(w["text"])
    s = " ".join(txt)
    m = re.search(r"(?:^|\s)1\.\s", s)
    if not m: return {}, ""
    s = s[m.start():]
    items = {}
    parts = re.split(r"(?:(?<=\s)|^)(\d{1,2})\.\s", s)
    for i in range(1, len(parts) - 1, 2):
        items[int(parts[i])] = re.sub(r"\s+", " ", parts[i + 1]).strip()
    return items, " ".join(comment)


def arrow(draw, x, y, W, H):
    import math
    L = 0.16 * W
    ang = math.radians(35)
    # ok ucu (x,y) civarındaki numarayı gösterir; gövde sağ-alttan gelir (sayfaya sığacak yöne)
    dx = -1 if x > W * 0.5 else 1
    x0 = x + dx * L * math.cos(ang) * -1
    sx = x - dx * 0 + (L * math.cos(ang)) * (1 if x < W * 0.5 else -1) * 1
    sy = y + L * math.sin(ang) * (1 if y < H * 0.75 else -1)
    tx, ty = x + (6 if x < W * 0.5 else -6), y + (6 if y < H * 0.75 else -6)
    draw.line([(sx, sy), (tx, ty)], fill=(220, 20, 20), width=6)
    a = math.atan2(ty - sy, tx - sx)
    for da in (2.6, -2.6):
        draw.line([(tx, ty), (tx + 26 * math.cos(a + da), ty + 26 * math.sin(a + da))], fill=(220, 20, 20), width=6)


def leader_end(gray, cx, cy, r):
    """etiket kutusundan çıkan ince kılavuz çizgiyi izleyip ucunu (yapıya değen nokta) bulur"""
    import numpy as np
    from scipy import ndimage as ndi
    H, W = gray.shape
    mask = gray < 85
    x0, x1, y0, y1 = int(cx - r * 1.7), int(cx + r * 1.7), int(cy - r * 1.5), int(cy + r * 1.5)
    box = np.zeros_like(mask); box[max(0, y0):y1, max(0, x0):x1] = True
    m = mask & ~box
    lab, n = ndi.label(m, structure=np.ones((3, 3)))
    ring = np.zeros_like(mask); ring[max(0, y0 - 4):y1 + 4, max(0, x0 - 4):x1 + 4] = True; ring &= ~box
    ids = np.unique(lab[ring & m]); ids = ids[ids > 0]
    best = None
    for i in ids:
        ys, xs = np.nonzero(lab == i)
        if len(ys) < 25 or len(ys) > 4000: continue
        d = np.hypot(xs - cx, ys - cy); k = int(np.argmax(d))
        if best is None or d[k] > best[0]: best = (d[k], xs[k], ys[k])
    return (best[1], best[2]) if best else None


def main():
    pdf = pdfplumber.open(PDF); out = []
    allnames = []
    cards = []
    for pno, title in CARDS:
        front, back = pdf.pages[pno - 1], pdf.pages[pno]
        items, comment = parse_back(back)
        pins = [w for w in front.extract_words() if NUM.match(w["text"]) and w["top"] < front.height - 40 and int(w["text"]) in items]
        cards.append((pno, title, front, items, comment, pins)); allnames += list(items.values())
    for pno, title, front, items, comment, pins in cards:
        if len(items) < 3 or not pins: continue
        cnt = {}
        for n, v in items.items(): cnt[v] = cnt.get(v, 0) + 1
        cand = [w for w in pins if cnt[items[int(w["text"])]] == 1 and 2 < len(items[int(w["text"])]) < 70]
        random.Random(pno).shuffle(cand); cand = sorted(cand[:4], key=lambda w: int(w["text"]))
        W = 2.2 * front.width / 1.0  # px at ~158 dpi
        im = front.to_image(resolution=160).original.convert("RGB")
        sc = im.width / float(front.width)
        for w in cand:
            n = int(w["text"]); name = items[n]
            img = im.copy(); d = ImageDraw.Draw(img)
            cx, cy = (w["x0"] + w["x1"]) / 2 * sc, (w["top"] + w["bottom"]) / 2 * sc
            r = 15 * sc / 2.2
            import numpy as np
            end = leader_end(np.asarray(im.convert("L")), cx, cy, r)
            d.rectangle([cx - r * 1.5, cy - r * 1.3, cx + r * 1.5, cy + r * 1.3], fill=(255, 255, 255), outline=(220, 20, 20), width=3)
            try: f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", int(r * 2))
            except Exception: f = None
            d.text((cx - r * 0.45, cy - r * 1.05), "?", fill=(220, 20, 20), font=f)
            if end: arrow(d, end[0], end[1], img.width, img.height)
            else: arrow(d, cx, cy, img.width, img.height)
            fn = f"flash_{pno}_{n}.jpg"; img.save(os.path.join(ROOT, "img/flash", fn), quality=72)
            others = [v for k, v in items.items() if v != name]
            pool = list(dict.fromkeys(others))
            rnd = random.Random(f"{pno}-{n}")
            rnd.shuffle(pool)
            dis = pool[:4]
            if len(dis) < 4:
                extra = [x for x in dict.fromkeys(allnames) if x != name and x not in dis]; rnd.shuffle(extra); dis += extra[:4 - len(dis)]
            opts = dis + [name]; rnd.shuffle(opts); a = "ABCDE"[opts.index(name)]
            pinof = {v: k for k, v in items.items()}
            oe = []
            for o in opts:
                if o == name: oe.append(f"Doğru. Okla gösterilen ({n} numaralı) yapı: {name}.")
                else: oe.append(f"Yanlış. {o} " + (f"kartta {pinof[o]} numaralı yapıdır; okla gösterilen yapı değildir." if o in pinof else "bu kartta okla gösterilen yapı değildir."))
            first = re.split(r"(?<=[.!?])\s", comment.replace("Comment:", "").strip())[0] if comment else ""
            out.append(dict(id=f"flash#{pno}-{n}", card=title, page=pno, q=f"Netter flash card'ında okla gösterilen yapı aşağıdakilerden hangisidir? ({title})", o=opts, a=a,
                            exp=f"{name}. " + first, oe=oe, img=f"img/flash/{fn}"))
    json.dump(out, open(os.path.join(ROOT, "qb/flash_q.json"), "w"), ensure_ascii=False)
    print(len(out), "soru")


if __name__ == "__main__":
    main()
