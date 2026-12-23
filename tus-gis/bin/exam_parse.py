# -*- coding: utf-8 -*-
"""Okul sınavı taramasından (sarı fosforlu doğru şık) soru çıkar: OCR (tesseract tsv) + sarı piksel oranı."""
import os, re, sys, json, subprocess, glob
import numpy as np
from PIL import Image
os.environ["OMP_THREAD_LIMIT"] = "1"
src, outjson = sys.argv[1], sys.argv[2]
work = outjson + "_w"; os.makedirs(work, exist_ok=True)
subprocess.run(["pdftoppm", "-r", "300", "-png", src, work + "/p"], check=True, capture_output=True)
OPT = re.compile(r"^([a-eA-E])[\)\.\]]\s*(.*)")
QST = re.compile(r"^(\d{1,3})\s*[\)\.]\s*(.*)")
res = []; section = ""
for pf in sorted(glob.glob(work + "/p-*.png")):
    im = Image.open(pf).convert("RGB"); W, H = im.size; arr = np.array(im)
    yellow = (arr[:, :, 0] > 225) & (arr[:, :, 1] > 225) & (arr[:, :, 2] < 130)
    for ci, (x0, x1) in enumerate([(0, W // 2), (W // 2, W)]):
        crop = im.crop((x0, 0, x1, H)); cp = f"{pf}.c{ci}.png"; crop.save(cp)
        tsv = subprocess.run(["tesseract", cp, "stdout", "-l", "tur", "--psm", "4", "tsv"], capture_output=True, text=True).stdout.splitlines()[1:]
        lines = {}
        for r in tsv:
            f = r.split("\t")
            if len(f) < 12 or not f[11].strip(): continue
            k = (f[2], f[3], f[4]); lines.setdefault(k, []).append((int(f[6]), int(f[7]), int(f[8]), int(f[9]), f[11]))
        L = []
        for k, ws in lines.items():
            ws.sort(); txt = " ".join(w[4] for w in ws)
            l, t = min(w[0] for w in ws) + x0, min(w[1] for w in ws); rr = max(w[0] + w[2] for w in ws) + x0; b = max(w[1] + w[3] for w in ws)
            frac = yellow[t:b, l:rr].mean() if rr > l and b > t else 0
            L.append((t, txt, frac))
        L.sort()
        cur = None
        for t, txt, frac in L:
            if re.fullmatch(r"(ANATOM[İI]|H[İI]STOLOJ[İI]|F[İI]ZYOLOJ[İI]|B[İI]YOK[İI]MYA|EMBR[İI]YOLOJ[İI]|M[İI]KROB[İI]YOLOJ[İI]|PATOLOJ[İI]|FARMAKOLOJ[İI]|PANEL)\s*", txt.strip().upper().replace("İ", "İ")):
                section = txt.strip().upper(); continue
            m = QST.match(txt)
            if m and not OPT.match(txt) and (cur is None or int(m.group(1)) != cur["n"]):
                cur = dict(n=int(m.group(1)), stem=m.group(2), o=[], yl=[], sec=section, page=os.path.basename(pf)); res.append(cur); continue
            if cur is None: continue
            o = OPT.match(txt)
            if o and "abcde".index(o.group(1).lower()) == len(cur["o"]):
                cur["o"].append(o.group(2)); cur["yl"].append(frac); continue
            if cur["o"]: cur["o"][-1] += " " + txt; cur["yl"][-1] = max(cur["yl"][-1], frac)
            else: cur["stem"] += " " + txt
out = []
for q in res:
    if len(q["o"]) == 5:
        a = int(np.argmax(q["yl"])); conf = max(q["yl"])
        out.append(dict(n=q["n"], sec=q["sec"], stem=re.sub(r"\s+", " ", q["stem"]).strip(), o=[re.sub(r"\s+", " ", x).strip() for x in q["o"]], a="ABCDE"[a], conf=round(conf, 2), page=q["page"]))
json.dump(out, open(outjson, "w"), ensure_ascii=False, indent=1)
print(len(res), "bulunan,", len(out), "tam soru")
