import numpy as np, subprocess, sys, json, os
from PIL import Image
from scipy import ndimage as ndi
def _pass(im, a, g, ok, tmp):
    mask = (g < 85) | ((g < 105) & (a.max(2) - a.min(2) < 25))
    mask = ndi.binary_closing(mask, structure=np.ones((5, 21))); mask = ndi.binary_opening(mask, structure=np.ones((ok, ok)))
    lab, n = ndi.label(mask); out = []
    for i, s in enumerate(ndi.find_objects(lab), 1):
        h = s[0].stop - s[0].start; w = s[1].stop - s[1].start; ar = (lab[s] == i).sum()
        if 50 < w < 900 and 24 < h < 180 and ar > 0.55 * w * h and w > 1.2 * h:
            c = im.crop((s[1].start, s[0].start, s[1].stop, s[0].stop)).convert("L")
            c = c.point(lambda v: 255 if v > 150 else 0).resize((w * 3, h * 3)); c = Image.eval(c, lambda v: 255 - v); c.save(tmp)
            t = " ".join(subprocess.run(["tesseract", tmp, "stdout", "-l", "tur", "--psm", "6"], capture_output=True, text=True).stdout.split())
            if len(t) >= 4 and sum(ch.isalpha() for ch in t) >= 0.7 * len(t.replace(" ", "")): out.append(dict(x=s[1].start, y=s[0].start, w=w, h=h, t=t))
    return out
def labels(path, tmp="/tmp/lab_c.png"):
    im = Image.open(path).convert("RGB"); a = np.array(im).astype(int); g = a.mean(2)
    best = []
    for ok in (19, 13, 9):
        r = _pass(im, a, g, ok, tmp)
        if len(r) > len(best): best = r
        if len(r) >= 3: break
    return best
if __name__ == "__main__":
    print(json.dumps(labels(sys.argv[1]), ensure_ascii=False))
