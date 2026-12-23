# -*- coding: utf-8 -*-
"""Destedeki kopya slaytları bulur (kullanıcı: "aynısından 2 tane varsa birini yap").
Önce yazı (kelime kümesi), yazısı az slaytlarda küçültülmüş görüntü karşılaştırılır. -> {kopya: asıl}
Kullanım: python3 -I bin/kopya.py <deste>..."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slss
KL = os.path.join(slss.ROOT, "idx", "kopya"); os.makedirs(KL, exist_ok=True)

# aynı şeklin üstünde başka açıklama taşıdığı için kopya sayılmaması gereken slaytlar
AYRI = {"k1_fz_sesler": {14}}
# aynı şekli başka boyutta ya da başlıksız taşıyan, ölçümün kaçırdığı kopyalar {deste: {kopya: asıl}}
AYNI = {"k1_fz_siklus": {40: 16}, "k1_em_damargel": {77: 40}, "k1_hi_kan": {18: 16, 89: 74, 80: 93}, "k1_hi_hemato": {24: 22}}

def kopyalar(deck):
    f = os.path.join(KL, deck + ".json")
    if slss.taze(f, deck): return {**{int(k): v for k, v in json.load(open(f)).items()}, **AYNI.get(deck, {})}
    import pypdfium2
    pdf = pypdfium2.PdfDocument(os.path.join(slss.SLIDES, deck + ".pdf"))
    im, kel, duz = [], [], []
    for i, (pw, ph, ws) in enumerate(slss.words(deck)):
        b = pdf[i].render(scale=96 / pw).to_pil().convert("L").resize((48, 36))
        px = list(b.get_flattened_data()); o = sum(px) / len(px); im.append([v - o for v in px])
        kel.append({w for w in (slss._norm(x["text"]) for x in ws) if len(w) > 2}); g = pdf[i].render(scale=480 / pw).to_pil().convert("RGB")
        ort_ = [sorted(range(256), key=k.histogram().__getitem__)[-1] for k in g.split()]; duz.append(max(max(abs(u - o) for u in k.getextrema()) for k, o in zip(g.split(), ort_)) <= 60)      # yalnız silik çizgi/kare olan kâğıt
    def r(a, b):
        s = sum(x * y for x, y in zip(a, b)); n = (sum(x * x for x in a) * sum(y * y for y in b)) ** .5
        return s / n if n else 1.0
    out = {}
    for j in range(len(im)):
        for i in range(j):
            if i in out: continue
            A, B = kel[i], kel[j]; ort = len(A & B) / max(1, min(len(A), len(B))); g = r(im[i], im[j])
            es = len(A & B) / max(1, len(A | B))
            # görüntüsü bir, yazısı başka olan slayt kopya değil (aynı şeklin üstünde farklı açıklama: S1 ve S2 odakları)
            if (es > 0.9 and len(A | B) >= 15) or (es > 0.8 and len(A | B) >= 5 and g > 0.55) or (es > 0.55 and ort > 0.9 and g > 0.9) or (g > 0.985 and (es > 0.5 or len(A | B) < 5)):
                out[j] = i; break
    out.update({j: j for j, v in enumerate(im) if (max(v) - min(v) < 6 or duz[j]) and not kel[j]})      # bomboş sayfa (not için bırakılmış krem, çizgili ya da kareli sayfa) kitaba girmez
    out = {j + 1: i + 1 for j, i in out.items()}
    for p in AYRI.get(deck, ()): out.pop(p, None)
    json.dump(out, open(f, "w")); return {**out, **AYNI.get(deck, {})}

if __name__ == "__main__":
    for d in sys.argv[1:]: print(d, len(slss.words(d)), "slayt, kopya:", " ".join(f"{k}={v}" for k, v in kopyalar(d).items()))
