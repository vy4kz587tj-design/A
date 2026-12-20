import json, random, sys, importlib.util, glob, os

L = "ABCDE"
_ALL = []


def F(p, hl, stem, o, why, x=None, trap=None, ak=None, a="A", tag="slayt", src=None, shuf=True, sec="full"):
    q = {"sec": sec, "stem": stem, "o": list(o), "a": a, "tag": tag,
         "src": src or {"slayt": "Komite slaytı"}.get(tag, ""), "why": why, "p": p, "hl": hl}
    if x:
        wrong = [c for c in L if c != a]
        q["x"] = dict(zip(wrong, x)) if isinstance(x, list) else x
    if trap: q["trap"] = trap
    if ak: q["akilda"] = ak
    q["_shuf"] = shuf
    _ALL.append(q)


def P(p, hl, stem, o, why, ak=None, a="A", shuf=True, tag="slayt", src=None):
    F(p, hl, stem, o, why, ak=ak, a=a, tag=tag, src=src, shuf=shuf, sec="practice")


def balance(qs, seed):
    rnd = random.Random(seed)
    sh = [q for q in qs if q["_shuf"]]
    fixed = [q for q in qs if not q["_shuf"]]
    cnt = {c: sum(1 for q in fixed if q["a"] == c) for c in L}
    for q in sh:
        t = min(L, key=lambda c: (cnt[c], rnd.random()))
        ci = L.index(q["a"]); corr = q["o"][ci]
        others = [(L[i], o) for i, o in enumerate(q["o"]) if i != ci]
        rnd.shuffle(others)
        ti = L.index(t); order = others[:ti] + [(q["a"], corr)] + others[ti:]
        q["o"] = [o for _, o in order]
        if "x" in q:
            q["x"] = {L[i]: q["x"][old] for i, (old, _) in enumerate(order) if old != q["a"] and old in q["x"]}
        q["a"] = t; cnt[t] += 1
    for q in qs: q.pop("_shuf", None)
    return qs


if __name__ == "__main__":
    deck, out = sys.argv[1], sys.argv[2]
    for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), deck + "_*.py"))):
        spec = importlib.util.spec_from_file_location("m", f); m = importlib.util.module_from_spec(spec)
        n0 = len(_ALL); m.F, m.P = F, P; spec.loader.exec_module(m)
        for q in _ALL[n0:]:  # KOD: kök parçası -> "Kod başlığı|gövde" (KODLA kutusu)
            for k, v in getattr(m, "KOD", {}).items():
                if k in q["stem"]: q["akilda"] = v; break
    for q in _ALL: q["deck"] = deck
    qs = balance(_ALL, 20261220)
    json.dump(qs, open(out, "w"), ensure_ascii=False, indent=1)
    from collections import Counter
    print(len(qs), "soru", Counter(q["sec"] for q in qs), Counter(q["a"] for q in qs))
