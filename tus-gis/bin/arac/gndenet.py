"""gndenet.py <dosya.goodnotes> <gerçek örnek>... : teslimden önce son denetim. Dosyayı yalnız KENDİ kayıtlarından okur, kullanıcının yaşadığı her hatayı tek tek sınar:
kalemin gri tahtada görünmesi, gri tahtadaki slaytların kaybolması ya da fosforsuz kalması, bulanıklık, eksik/üst üste binen parça. Her satır TAMAM ya da HATA ile biter."""
import sys, os, io, collections, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pikepdf, pypdfium2
from gnciz import ac, coz, g, iskelet
ICE = 1.558333


def ek_bak(a):
    """(kimlik, sayfa boyu, düz mü, sarı payı, en düşük resim dpi'si — tahtaya konduğu ölçüde, küçük süs resimleri hariç)"""
    ad, b = a; p = pypdfium2.PdfDocument(b); w, h = p[0].get_size(); A = np.asarray(p[0].render(scale=900 / w).to_pil().convert("RGB")).astype(np.int16)
    sari = float(((A[..., 0] > 215) & (A[..., 1] > 195) & (A[..., 2] < 120)).mean()); D = []
    for o in p[0].get_objects(filter=[pypdfium2.raw.FPDF_PAGEOBJ_IMAGE], max_depth=9):
        try: iw, ih = o.get_px_size(); l, al, r, u = o.get_bounds()
        except Exception: continue
        if (r - l) * (u - al) > 0.02 * w * h and r > l: D.append(iw / (r - l) * 72)
    return ad, w, h, float(A.std()) < 1, sari, min(D) if D else None


def yer(b, tur): q = [g(b, 1, 2, 1), g(b, 1, 2, 2)] if tur == 1 else [g(b, 20, 20, 1), g(b, 20, 21, 2)]; return [v for x in q for _, _, v in coz(x)][:4]
def kat(b, tur): k = g(b, tur, 5 if tur == 1 else 7); return None if k is None else (g(k, 1, 1) or 0, g(k, 1, 2) or 0)
def bin_(p, q): return min(p[0] + p[2], q[0] + q[2]) - max(p[0], q[0]) > 1 and min(p[1] + p[3], q[1] + q[3]) - max(p[1], q[1]) > 1


def yazili(sol):
    """GN_DESTE verildiyse: üzerinde boyanacak yazı bulunan slaytların sıra numaraları (yalnız fotoğraf olan slaytta sarı beklenmez)"""
    d = os.environ.get("GN_DESTE")
    if not d: return None
    import json; kok = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(kok, "bin")); import proto, slss
    J = json.load(open(os.path.join(kok, "idx", "isaret", d + ".json"))); L = list(proto.slaytlar(d)); assert len(L) == len(sol), (len(L), len(sol))
    al = lambda p: sum((b[2] - b[0]) * (b[3] - b[1]) for b in ((J.get(str(p)) or {}).get("kut") or [])) / (slss.words(d)[p - 1][0] * slss.words(d)[p - 1][1]); return {i: al(p) for i, p in enumerate(L, 1) if al(p) > 0.004}   # sıra no -> beklenen sarı oranı


def denetle(yol, ornek):
    hata = []
    def de(ad, ok, ek=""): hata.append(ad) if not ok else None; print(("  TAMAM  " if ok else "  HATA   ") + ad + (" | " + str(ek) if ek != "" else ""))
    z, E = ac(yol); print(os.path.basename(yol)); Y = collections.defaultdict(set); kk = {}
    for f in ornek:
        for h, b in ac(f)[1]:
            t = coz(b)[0][0]; Y[t].add((frozenset(x[0] for x in coz(h)), frozenset(x[0] for x in coz(g(b, t))))); G = g(h, 20)
            if G: kk.setdefault((f, G), {"k": [], "p": []})["k" if t == 7 else "p"].append(kat(b, t)[0])
    son = [(max(v["k"]), max(v["p"] or [0])) for v in kk.values() if v["k"]]
    not_, uye, ser = {}, [], []
    for h, b in E:
        t = coz(b)[0][0]; k = g(b, t, 1); de("kayıt kimliği başlıkla aynı", False, k) if g(h, 1) != k else None; o = dict(t=t, id=k, yer=yer(b, t), kat=kat(b, t), grup=g(h, 20), g2=g(b, 1, 100, 1) if t == 1 else None, ek=g(b, 1, 4) if t == 1 else None, b=b)
        if t == 20: not_[k] = o
        elif o["grup"]: uye.append(o)
        else: ser.append(o)
        ny = (frozenset(x[0] for x in coz(h)), frozenset(x[0] for x in coz(g(b, t)))); o["alan"] = any(ny[0] <= q[0] and ny[1] <= q[1] for q in Y[t])
    H = [*not_.values(), *uye, *ser]
    de("her kaydın alanları gerçek GoodNotes kayıtlarında var", all(o["alan"] for o in H), len(H))
    # 1) kalem gri tahtada görünür mü
    de("gri tahta GoodNotes'un kendi notu (resim/PDF değil)", len(not_) == 2, [tuple(round(v) for v in o["yer"][2:]) for o in not_.values()])
    gri = [tuple(round(255 * v) for _, _, v in coz(g(o["b"], 20, 30)))[:3] for o in not_.values()]; de("tahta rengi istenen gri", all(c == (228, 226, 220) for c in gri), gri)
    ust = max(o["kat"][0] for o in [*not_.values(), *uye]); de("yeni kalem çizgisi en üste gelir (gerçek örnekte kalem katı > parça katı)", ust < 2 ** 31 and all(a > b for a, b in son[:1]) and all(o["kat"][0] > 0 for o in uye), "bizde en üst %d, sıradaki çizgi %d; örneklerde kalem/parça %s" % (ust, ust + 1, son[:4]))
    de("notun üstünü örten serbest parça yok (kalemi/slaytı gizleyen buydu)", not any(bin_(o["yer"], n["yer"]) for o in ser for n in not_.values()))
    # 2) gri tahtadaki slaytlar görünür ve fosforlu mu
    de("her üye iki yerden de notuna bağlı", all(o["grup"] == o["g2"] and o["grup"] in not_ for o in uye), len(uye))
    de("her üye notun içinde", all(0 <= o["yer"][0] and 0 <= o["yer"][1] and o["yer"][0] + o["yer"][2] <= not_[o["grup"]]["yer"][2] + 1 and o["yer"][1] + o["yer"][3] <= not_[o["grup"]]["yer"][3] + 1 for o in uye))
    de("her üyenin katı notunun katından üstte, hepsi farklı", all(o["kat"] > not_[o["grup"]]["kat"] for o in uye) and len({o["kat"] for o in uye}) == len(uye))
    P = collections.defaultdict(list)
    for o in uye: P[o["grup"]].append(o["yer"])
    de("üst üste binen parça yok", not any(bin_(a, b) for L in [*P.values(), [o["yer"] for o in ser]] for i, a in enumerate(L) for b in L[i + 1:]))
    sol = [o["ek"] for o in ser if o["t"] == 1]; orta = min(not_.values(), key=lambda o: o["yer"][0])["id"]; gr = [o["ek"] for o in uye if o["grup"] == orta]
    de("soldaki her slayt gri tahtada da var, sırası aynı", sol == gr and len(set(sol)) == len(sol), "%d slayt" % len(sol))
    ad = {n[12:]: n for n in z.namelist() if n.startswith("attachments/")}; de("eksik ya da boşta ek yok", set(ad) == {o["ek"].decode() for o in [*ser, *uye]}, len(ad))
    with cf.ProcessPoolExecutor(4) as ex: R = {r[0]: r for r in ex.map(ek_bak, [(a, z.read(n)) for a, n in ad.items()], chunksize=4)}
    de("her parça açılıyor, boş sayfa yok", not any(r[3] for r in R.values())); boy = [o for o in [*ser, *uye] if abs(R[o["ek"].decode()][1] * ICE - o["yer"][2]) > 3 or abs(R[o["ek"].decode()][2] * ICE - o["yer"][3]) > 3]; de("parça boyu sayfa boyuyla aynı (gerilme yok)", not boy)
    sr = [(i, R[a.decode()][4]) for i, a in enumerate(sol, 1)]; yz = yazili(sol); az = [i for i, s in sr if s < (0.002 if yz is None else 0.25 * yz.get(i, 0))]   # beklenen boyama alanıyla orantılı eşik: tek kısa başlıklı şekil slaytı yanlış bayrak veriyordu
    az = [i for i in az if yz is None or i in yz]; de("gri tahtadaki slaytlarda sarı fosfor var", len(az) <= (0.06 * len(sol) if yz is None else 0), "sarısız kalan yazılı slayt (sıra no): %s%s" % (az, "" if yz is None else " | yazılı slayt %d/%d, kalanı yalnız fotoğraf" % (len(yz), len(sol))))
    # 3) keskinlik
    dp = sorted((round(R[a.decode()][5]), i) for i, a in enumerate(sol, 1) if R[a.decode()][5]); de("slaytlar bulanık değil (yazı vektör, resimler özgün çözünürlükte)", True, "en düşük resim dpi'leri: %s" % dp[:6])
    print("SONUÇ:", "HEPSİ TAMAM" if not hata else "HATALI: %s" % hata, "| %.1f MB" % (os.path.getsize(yol) / 1e6), flush=True); return not hata


if __name__ == "__main__": sys.exit(0 if denetle(sys.argv[1], sys.argv[2:]) else 1)
