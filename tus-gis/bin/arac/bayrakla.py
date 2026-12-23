"""Bölgedeki şekil etiketlerini aynı yerde bırakıp bayrağını değiştirir (soluk gri yazı → 2.5: harfler siyah basılır):
from bayrakla import bayrakla;  bayrakla(deste, sayfa, bayrak, [[x0, üst, x1, alt]...])   (pt; bölge verilmezse bütün şekil)"""
import sys; sys.path[:0] = ["/home/user/a/tus-gis/bin/arac", "/home/user/a/tus-gis/bin"]
import slss; from etiketduz import duz
def bayrakla(d, p, f, bol=None, pay=0.4):
    pw, ph, _ = slss.words(d)[p - 1]; bol = bol or [[0, 0, pw, ph]]
    ic = lambda w: any(b[0] <= (w["x0"] + w["x1"]) / 2 <= b[2] and b[1] <= (w["top"] + w["bottom"]) / 2 <= b[3] for b in bol); W = [w for w in slss.resim_yazi(d).get(p, []) if ic(w)]; E = []
    for x0, y0, x1, y1 in slss._segments(W, 1.0):
        S = sorted((w for w in W if x0 <= (w["x0"] + w["x1"]) / 2 <= x1 and y0 <= (w["top"] + w["bottom"]) / 2 <= y1), key=lambda w: w["x0"])
        if S: E.append([" ".join(w["text"] for w in S), round(x0 - pay, 1), round(y0 - pay, 1), round(x1 + pay, 1), round(y1 + pay, 1), f])
    duz(d, p, ekle=E, sil=bol); return E
if __name__ == "__main__":
    a = sys.argv; print(bayrakla(a[1], int(a[2]), float(a[3]), [[float(v) for v in b.split(",")] for b in a[4:]] or None))
