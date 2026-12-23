# -*- coding: utf-8 -*-
"""Soru kaynağı qb/soru/<deste>.txt -> qb/proto/<deste>_part1.json + denetim.
Gerekçe, çeldiricinin kendi satırında durur; sıra kayması olamaz. Biçim (bloklar boş satırla ayrılır):
  # Konu başlığı                         sonraki soruların bölümü
  @ KODLA başlığı | madde · madde        sonraki soruların KODLA kutusu ve spot kartı (yeni # ya da @ gelene dek)
  7 | slayttan birebir ifade | tus:2016 Eylül      sayfa | hl | (isteğe bağlı) etiket:kaynak
      hl: "ilk ifade … son ifade" = listenin tamamı çerçevelenir; "-" = şekil slaytının tamamı;
          "-@x0,y0,x1,y1" = slaytın o bölgesi (yüzde; '/' yan yana, '+' alt alta, '*' alt alta aynı ölçek),
          "-@…;x0,y0,x1,y1" ya da "-@…;=ifade" = bölge içinde kırmızı çerçeve
  Soru kökü? (birden çok satır olabilir; ~ ile başlarsa şıklar karıştırılmaz)
  + doğru şık
  - yanlış şık :: neden yanlış / gerçekte nedir      (4 satır)
  = slayt cümlesi / açıklama
  ! dikkat edilecek nokta (isteğe bağlı)
  & KODLA satırı: sorudaki bilgiyi akılda tutan kısa kodlama (**kalın** serbest)
  % slides/ek/dosya.png                  kökün altına basılacak soru şekli (isteğe bağlı; dosya repoda değil)
Kullanım: python3 -I bin/soru.py <deste>...   ("sorunlu 0" olmadan kitap basılmaz)"""
import os, sys, re, json, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slss, proto
KOK = slss.ROOT; H = "ABCDE"
BOS = re.compile(r"^(tersi(dir)?|slayt(ta|a göre)|yanlış(tır)?|doğru değil|bu değil|öyle değil|geçmez|söylenmez|yok(tur)?)\b[^,;:]{0,14}$", re.I)
ILAC = re.compile(r"antibiyoti|penisilin|tedavi|profilaks|sefalosp|vankomis|makrolid|eritromis|tetrasiklin", re.I)
OLUMSUZ = re.compile(r"değildir|yanlıştır|yoktur|beklenmez|olamaz|almaz|bulunmaz|görülmez|içermez|yapmaz|katılmaz|gelmez|açılmaz|sayılmaz|vermez", re.I)


def oku(deck):
    """-> [soru sözlüğü], [hata]"""
    yol = os.path.join(KOK, "qb", "soru", deck + ".txt"); bol = ak = None; out, hata = [], []
    for blok in re.split(r"\n\s*\n", open(yol, encoding="utf-8").read()):
        L = [x.rstrip() for x in blok.strip().split("\n") if x.strip()]
        while L and L[0][0] in "#@":
            if L[0][0] == "#": bol = L[0][1:].strip(); ak = None
            else: ak = L[0][1:].strip()
            L = L[1:]
        if not L: continue
        m = re.match(r"^(\d+)\s*\|\s*([^|]+?)\s*(?:\|\s*(\w+):\s*(.+?))?\s*$", L[0])
        if not m: hata.append(f"başlık satırı okunamadı: {L[0][:60]}"); continue
        q = {"sec": "full", "deck": deck, "p": int(m.group(1)), "hl": m.group(2), "tag": m.group(3) or "slayt", "src": m.group(4) or "Komite slaytı"}
        kok, sik, ger, dog, why, trap, kod = [], [], [], None, [], [], []
        for x in L[1:]:
            if x[:2] == "+ ": dog = len(sik); sik.append(x[2:].strip()); ger.append(None)
            elif x[:2] == "- ":
                s, _, g = x[2:].partition("::"); sik.append(s.strip()); ger.append(g.strip())
            elif x[:2] == "= ": why.append(x[2:].strip())
            elif x[:2] == "! ": trap.append(x[2:].strip())
            elif x[:2] == "& ": kod.append(x[2:].strip())
            elif x[:2] == "% ": q["fig"] = x[2:].strip()
            else: kok.append(x.strip())
        kok = "\n".join(kok); q["_sabit"] = kok.startswith("~"); q["stem"] = kok.lstrip("~ ").strip()
        if dog is None or len(sik) != 5: hata.append(f"s{q['p']} şık sayısı {len(sik)}, doğru {'yok' if dog is None else 'var'}: {q['stem'][:60]}"); continue
        q.update(o=sik, _g=ger, _d=dog, why=" ".join(why))
        if trap: q["trap"] = " ".join(trap)
        if kod: q["kod"] = " ".join(kod)
        if bol: q["bolum"] = bol
        if ak: q["akilda"] = ak
        out.append(q)
    return out, hata


def karistir(qs, tohum=20261222):
    r = random.Random(tohum); say = collections.Counter(H[q["_d"]] for q in qs if q["_sabit"])
    for q in qs:
        o, g, d = q["o"], q["_g"], q["_d"]
        if not q["_sabit"]:
            hedef = min(range(5), key=lambda i: (say[H[i]], r.random())); say[H[hedef]] += 1
            dig = [i for i in range(5) if i != d]; r.shuffle(dig); sira = dig[:hedef] + [d] + dig[hedef:]
            o, g, d = [o[i] for i in sira], [g[i] for i in sira], hedef
        q["o"] = o; q["a"] = H[d]; q["x"] = {H[i]: g[i] for i in range(5) if i != d}
        for k in ("_g", "_d", "_sabit"): q.pop(k)
    return qs


def denetle(deck, qs):
    W = slss.words(deck); kel = {slss._norm(w["text"])[:5] for _, _, ws in W for w in ws}; ay = set(proto.slaytlar(deck)); sorun, uyari, gor = [], [], {}
    for i, q in enumerate(qs, 1):
        e = []; d = H.index(q["a"]); o = q["o"]
        if q["p"] not in ay: e.append(f"slayt {q['p']} kitaba girmiyor")
        elif q["hl"][:2] == "-@":
            if not re.fullmatch(r"-@D([+*/]D)*(;(D|=.+))?".replace("D", r"[\d.]+(?:,[\d.]+){3}"), q["hl"].replace(" ", "")): e.append("bölge okunamadı: " + q["hl"])
            elif ";=" in q["hl"] and not slss.metin_kutu(W[q["p"] - 1][2] + slss.resim_yazi(deck).get(q["p"], []), q["hl"].split(";=")[1], *W[q["p"] - 1][:2]): e.append("çerçeve metni slaytta yok: " + q["hl"])
        elif "…" in q["hl"]:
            if not slss._aralik(W[q["p"] - 1][2], q["hl"]): e.append(f"aralık {q['p']}. slaytta yok: {q['hl'][:60]}")
        elif q["hl"] != "-" and slss.match(W[q["p"] - 1][2], q["hl"])[0] < 0.6: s, pg = slss.locate(deck, q["p"], q["hl"]); e.append(f"hl {q['p']}. slaytta yok (en iyi {s:.2f}, s{pg}): {q['hl'][:40]}")
        if q.get("fig") and not os.path.exists(os.path.join(KOK, q["fig"])): e.append("soru şekli yok: " + q["fig"])
        if len({slss.fold(x) for x in o}) < 5: e.append("aynı şık iki kez")
        if not q["why"]: e.append("açıklama yok")
        for h, g in q["x"].items():
            if len(g or "") < 12 or BOS.match(g): e.append(f"{h} gerekçesi boş/kısa: {g!r}")
        if len({slss.fold(g or "") for g in q["x"].values()}) < 4: e.append("aynı gerekçe iki şıkta")
        if re.match(r"slayt(a|ta)\b", q["stem"], re.I): e.append("'Slayta göre' kökü")
        if "_mb_" in deck and q["tag"] == "slayt" and (ILAC.search(o[d]) or ILAC.search(q["stem"])): e.append("ilaç/tedavi sorusu")
        k = slss.fold(re.sub(r"\W", "", q["stem"]))[:110] + ("|" + slss.fold(o[d]) if q["tag"] == "fakulte" else "")   # aynı kök, farklı cevap = iki ayrı sınav sorusu
        if k in gor: e.append(f"kök {gor[k]}. soruyla aynı")
        gor.setdefault(k, i)
        ort = sum(len(x) for j, x in enumerate(o) if j != d) / 4
        if len(o[d]) > 1.12 * max(len(x) for j, x in enumerate(o) if j != d) and len(o[d]) - ort > 9: uyari.append(f"#{i} doğru şık uzun ({len(o[d])}/{ort:.0f}): {o[d][:50]}")
        yb = [w for w in re.findall(r"[a-z0-9]{5,}", slss.fold(o[d])) if w[:5] not in kel]
        if yb: uyari.append(f"#{i} s{q['p']} doğru şıkta slaytta geçmeyen kelime: {yb} | {o[d][:50]}")
        if e: sorun.append(f"#{i} {'; '.join(e)} | {q['stem'][:60]}")
    return sorun, uyari


def yap(deck, ayrinti=12):
    qs, hata = oku(deck); qs.sort(key=lambda q: 0)      # kaynak sırası korunur
    qs = karistir(qs); sorun, uyari = denetle(deck, qs); sorun = hata + sorun
    json.dump(qs, open(os.path.join(KOK, "qb", "proto", deck + "_part1.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    enuz = sum(len(q["o"][H.index(q["a"])]) > 1.12 * max(len(x) for j, x in enumerate(q["o"]) if H[j] != q["a"]) for q in qs)
    slayt = {q["p"] for q in qs}; bos = [p for p in proto.slaytlar(deck) if p not in slayt and len(slss.words(deck)[p - 1][2]) > 14]
    print(f"{deck}: {len(qs)} soru, sorunlu {len(sorun)}, uyarı {len(uyari)} | {dict(sorted(collections.Counter(q['a'] for q in qs).items()))} | doğru şık belirgin uzun %{100 * enuz // max(1, len(qs))} | {len({q.get('akilda') for q in qs} - {None})} kart, kodlu soru {sum('kod' in q for q in qs)} | sorusuz yazılı slayt: {bos}")
    for s in sorun[:ayrinti]: print("  !", s)
    for s in uyari[:ayrinti]: print("  ?", s)
    return not sorun


if __name__ == "__main__":
    sys.exit(0 if all([yap(d) for d in sys.argv[1:]]) else 1)
