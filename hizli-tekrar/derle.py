#!/usr/bin/env python3
"""Spot dosyalarını uygulamanın okuduğu biçime çevirir ve denetler.

  python3 hizli-tekrar/derle.py                 derler (spotlar.json + index.html içindeki konu listesi)
  python3 hizli-tekrar/derle.py --slayt KLASOR [--soru KLASOR]   ayrıca spotları slayt metinleriyle karşılaştırır

Spot satırı:  slayt | başlık | gövde        gövdede " // " alt satır, " ~~ " sonrası kodlama
Tablolu spot: slayt | başlık | [tablo] Sütun :: Terim; açıklama // Terim; açıklama ;; Sütun :: ...
Slayt alanı:  "60" veya "60, 61"; kaynağın slayt numarası yoksa "-"
Slayt metni:  KLASOR/<konu>.txt, sayfa başları "=== SLAYT 12 ===" (telifli olduğu için depoda yok)

Soru (sorular/<konu>.txt):
  ? slayt | çıktığı sınavlar | soru kökü        kökte " // " alt satır (I, II, III öncülleri); çıkmadıysa "-"
  ! resim.webp                                 görselli soruysa (gorsel/ klasöründen; telifli olduğu için depoda yok)
  + doğru şık
  - yanlış şık (dört tane)
  = açıklama
Sınav kısaltması: K23 = 2023-24 kurul, F = final, B = bütünleme, X = yılı yazılı olmayan kurul sınavı
Şıkların sırası derlerken karıştırılır; "I ve II" ya da sayı gibi şıklar kendi sırasında kalır.
"""
import argparse, collections, hashlib, json, pathlib, re, sys
from konular import BIYOKIMYA, KURULLAR, METIN

KOK = pathlib.Path(__file__).resolve().parent
YASAK = re.compile(r"slayta göre|hocaya göre|yukarıdaki|aşağıdaki|hepsi doğru", re.I)
SORU_YASAK = re.compile(r"slayt|hocaya göre|yukarıdaki(lerin)? hepsi|hiçbiri|hepsi doğru", re.I)
SINAV = re.compile(r"^(K2[1-4]|F2[1-3]|B2[1-3]|X)$")
# Mikrobiyolojide ilaç ve tedavi sorulmuyor
ILAC = re.compile(r"antibiyotik tedavi|tedavi(si|de|sinde)\b|profilaksi|penisilin|vankomisin|eritromisin|tetrasiklin|sefalosporin|seftriakson|"
                  r"gentamisin|siprofloksasin|rifampi|metronidazol|klindamisin|doksisiklin|metisilin|oksasilin|makrolid", re.I)


def sinav_adi(k):
    return "Yılı yazılı olmayan kurul" if k == "X" else f"20{k[1:]}-{int(k[1:]) + 1} {dict(K='Kurul Sınavı', F='Final', B='Bütünleme')[k[0]]}"


def sade(s):
    s = s.replace("İ", "i").replace("I", "ı").lower()
    return s.translate(str.maketrans("ışğüöçâîû", "isguocaiu"))


def oku(konu):
    yol = KOK / "spotlar" / f"{konu}.txt"
    if not yol.exists():
        return None
    spotlar = []
    for no, satir in enumerate(yol.read_text(encoding="utf-8").splitlines(), 1):
        satir = satir.strip()
        if not satir or satir.startswith("#"):
            continue
        parca = [p.strip() for p in satir.split("|", 2)]
        if len(parca) != 3 or not all(parca):
            sys.exit(f"{yol.name}:{no}: satır 'slayt | başlık | gövde' biçiminde değil: {satir[:80]}")
        govde, _, kod = (p.strip() for p in parca[2].partition("~~"))
        spotlar.append({"satir": no, "slayt": parca[0], "baslik": parca[1],
                        "govde": re.sub(r"\s*//\s*", "\n", govde), "kod": kod})
    return spotlar


def slaytlar(klasor, konu):
    p = pathlib.Path(klasor) / f"{METIN.get(konu, konu)}.txt"
    if not p.exists():
        return None
    parca = re.split(r"=== SLAYT (\d+) ===", p.read_text(encoding="utf-8"))
    return {int(parca[i]): sade(parca[i + 1]) for i in range(1, len(parca) - 1, 2)} or {0: sade(parca[0])}


def ek_kaynak(klasor, konu, slayt):
    """Slayttaki şekil ve resim yazıları metinde yoktur; doğrulanmış soru dosyası varsa onu da kaynağa ekler."""
    p = pathlib.Path(klasor) / f"{konu}.txt"
    if not p.exists(): return slayt
    # Soru dosyasının slayt numaraları birleştirilmiş (güncel) PDF'e göredir, bu yüzden onun numarası esas alınır
    yeni, no, tum = {}, None, ""
    for satir in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^([\d, \-]+)\|(.*)", satir)
        if m: no = [int(x) for x in re.findall(r"\d+", m[1])]; satir = m[2]
        tum += " " + sade(satir)
        for n in no or []: yeni[n] = yeni.get(n, "") + " " + sade(satir)
    for n, t in (slayt or {}).items(): yeni[n] = yeni.get(n, "") + " " + t
    yeni[-9] = tum
    return yeni


def kelimeler(s):
    return {k for k in re.findall(r"[a-z0-9]+", sade(s)) if len(k) >= 4 or k.isdigit()}


def tablo_denetle(s, yer):
    sutunlar = [c.split("::") for c in s["govde"][7:].split(";;")]
    if not 2 <= len(sutunlar) <= 3 or any(len(c) != 2 or not c[0].strip() or not c[1].strip() for c in sutunlar):
        sys.exit(f"{yer}: tablo '[tablo] Sütun :: madde // madde ;; Sütun :: madde' biçiminde değil")
    return [f"{yer} tablo sütun başlığı uzun: {c[0].strip()}" for c in sutunlar if len(c[0].strip()) > 45]


def denetle(konu, spotlar, slayt):
    sorun, gorulen = [], {}
    for s in spotlar:
        yer = f"{konu}:{s['satir']}"
        if len(s["baslik"]) > 130: sorun.append(f"{yer} başlık uzun ({len(s['baslik'])})")
        tablo = s["govde"].startswith("[tablo]")
        if tablo: sorun += tablo_denetle(s, yer)
        if s["baslik"].endswith(("...", "…")): sorun.append(f"{yer} üç nokta kendiliğinden ekleniyor, yazma")
        if len(s["govde"]) > (900 if tablo else 420): sorun.append(f"{yer} gövde uzun ({len(s['govde'])})")
        if YASAK.search(s["baslik"] + s["govde"]): sorun.append(f"{yer} yasak ifade: {s['baslik'][:60]}")
        if "mb_" in konu and ILAC.search(s["baslik"] + " " + s["govde"]): sorun.append(f"{yer} ilaç/tedavi: {s['baslik'][:60]}")
        a = (sade(s["baslik"]), sade(s["govde"]))
        if a in gorulen: sorun.append(f"{yer} tekrar (satır {gorulen[a]})")
        gorulen[a] = s["satir"]
        if not slayt: continue
        nolar = [int(x) for x in re.findall(r"\d+", s["slayt"])]
        if any(n not in slayt for n in nolar): sorun.append(f"{yer} olmayan slayt no {s['slayt']}")
        tum = " ".join(slayt.values())
        # Slayt numarası olmayan metinde (Hemostaz) alan "-" yazılır, bütün metinle karşılaştırılır
        yakin = " ".join(slayt.get(n + d, "") for n in nolar for d in (-1, 0, 1)) if nolar else tum
        k = kelimeler(s["govde"].removeprefix("[tablo]")) or kelimeler(s["baslik"])
        kok = lambda w: w if w.isdigit() or len(w) < 6 else w[:max(4, len(w) - 3)]
        yok = [w for w in k if kok(w) not in yakin]
        if k and len(yok) / len(k) > .5:
            sorun.append(f"{yer} slaytla örtüşme %{round(100 - 100 * len(yok) / len(k))}, destede de yok: "
                         f"{[w for w in yok if kok(w) not in tum][:6]} | {s['baslik'][:50]} -> {s['govde'][:60]!r}")
    return sorun


def soru_oku(konu):
    yol = KOK / "sorular" / f"{konu}.txt"
    if not yol.exists(): return []
    sorular, s = [], None
    for no, satir in enumerate(yol.read_text(encoding="utf-8").splitlines(), 1):
        satir = satir.strip()
        if not satir or satir.startswith("#"): continue
        im, metin = satir[0], satir[1:].strip()
        if im == "?":
            parca = [p.strip() for p in metin.split("|", 2)]
            if len(parca) != 3 or not all(parca): sys.exit(f"{yol.name}:{no}: '? slayt | sınavlar | kök' biçiminde değil")
            s = {"satir": no, "slayt": parca[0], "cikti": [] if parca[1] == "-" else parca[1].split(),
                 "kok": re.sub(r"\s*//\s*", "\n", parca[2]), "dogru": None, "yanlis": [], "acik": ""}
            sorular.append(s)
        elif not s or im not in "+-=!": sys.exit(f"{yol.name}:{no}: tanınmayan satır: {satir[:60]}")
        elif im == "+": s["dogru"] = metin if s["dogru"] is None else sys.exit(f"{yol.name}:{no}: ikinci doğru şık")
        elif im == "-": s["yanlis"].append(metin)
        elif im == "!": s["gorsel"] = metin
        else: s["acik"] = metin
    for s in sorular:
        if s["dogru"] is None or len(s["yanlis"]) != 4 or not s["acik"]: sys.exit(f"{yol.name}:{s['satir']}: 1 doğru, 4 yanlış şık ve açıklama olmalı")
        s["id"] = hashlib.sha1(f"{konu}|{s['kok']}|{s['dogru']}".encode()).hexdigest()[:7]
        siklar = [s["dogru"]] + s["yanlis"]
        roma = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5}
        oncul = [[roma[r] for r in re.findall(r"\b(?:IV|V|I{1,3})\b", x)] for x in siklar]
        if all(re.fullmatch(r"(Yalnız )?(IV|V|I{1,3})((, | ve )(IV|V|I{1,3}))*", x) for x in siklar): anahtar = {x: (len(o), o) for x, o in zip(siklar, oncul)}
        elif all(re.match(r"%?\d", x) for x in siklar): anahtar = {x: float(re.search(r"\d+(?:,\d+)?", x)[0].replace(",", ".")) for x in siklar}
        else: anahtar = {x: hashlib.sha1((s["id"] + x).encode()).hexdigest() for x in siklar}
        s["sik"] = sorted(siklar, key=anahtar.get)
    return sorular


def soru_denetle(konu, sorular, slayt):
    sorun, gorulen = [], {}
    for s in sorular:
        yer, metin = f"{konu} soru:{s['satir']}", " ".join([s["kok"], *s["sik"], s["acik"]])
        if len(set(map(sade, s["sik"]))) != 5: sorun.append(f"{yer} aynı şık iki kez")
        if len(s["kok"]) > 420: sorun.append(f"{yer} kök uzun ({len(s['kok'])})")
        if max(map(len, s["sik"])) > 120: sorun.append(f"{yer} şık uzun ({max(map(len, s['sik']))})")
        if not 15 <= len(s["acik"]) <= 300: sorun.append(f"{yer} açıklama uzunluğu {len(s['acik'])}")
        if SORU_YASAK.search(metin): sorun.append(f"{yer} yasak ifade: {SORU_YASAK.search(metin)[0]}")
        if konu.startswith(("mb_", "k1_mb_")) and ILAC.search(metin): sorun.append(f"{yer} ilaç/tedavi: {ILAC.search(metin)[0]}")
        if any(not SINAV.match(x) for x in s["cikti"]): sorun.append(f"{yer} sınav kısaltması: {s['cikti']}")
        resim = s.get("gorsel")
        if resim and not re.fullmatch(r"[a-z0-9-]+\.webp", resim): sorun.append(f"{yer} görsel adı: {resim}")
        elif resim and (KOK / "gorsel").is_dir() and not (KOK / "gorsel" / resim).exists(): sorun.append(f"{yer} görsel dosyası yok: {resim}")
        if not resim and re.search(r"resim|şemada|kesitte .*gösterilen|görülen", s["kok"], re.I): sorun.append(f"{yer} görsel satırı unutulmuş olabilir: {s['kok'][:60]}")
        a = sade(s["kok"]) + (resim or "")
        if a in gorulen: sorun.append(f"{yer} aynı kök (satır {gorulen[a]})")
        gorulen[a] = s["satir"]
        if not slayt: continue
        nolar = [int(x) for x in re.findall(r"\d+", s["slayt"])]
        if any(n not in slayt for n in nolar): sorun.append(f"{yer} olmayan slayt no {s['slayt']}")
        tum = " ".join(slayt.values())
        yakin = " ".join(slayt.get(n + d, "") for n in nolar for d in (-1, 0, 1)) if nolar else tum
        # Olumsuz kökte doğru şık slaytta geçmez; orada açıklama karşılaştırılır
        olumsuz = re.search(r"yanlış|değildir|yoktur|dışında|\w+m[ae]z(dı|lar|ler)?\?", s["kok"])
        k = kelimeler(s["acik"] if olumsuz or re.search(r"\bI\b", s["dogru"]) else s["dogru"] + " " + s["acik"])
        kok = lambda w: w if w.isdigit() or len(w) < 6 else w[:max(4, len(w) - 3)]
        yok = [w for w in k if kok(w) not in yakin]
        if k and len(yok) / len(k) > .6:
            sorun.append(f"{yer} slaytla örtüşme %{round(100 - 100 * len(yok) / len(k))}, destede de yok: {[w for w in yok if kok(w) not in tum][:7]} | {s['kok'][:60]!r}")
    uzun = sum(len(s["dogru"]) > 1.15 * max(map(len, s["yanlis"])) for s in sorular)
    if len(sorular) >= 6 and uzun / len(sorular) > .3: sorun.append(f"{konu}: {uzun}/{len(sorular)} soruda doğru şık belirgin biçimde en uzun")
    return sorun


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--slayt"); ap.add_argument("--soru"); ap.add_argument("--konu"); a = ap.parse_args()
    satirlar, sorular, menu, kimlik, sorunlar = [], [], [], collections.Counter(), []
    for k in KURULLAR:
        dersler = []
        for d in k["dersler"]:
            konular = []
            for konu, ad in d["konular"]:
                spotlar, soru = oku(konu), soru_oku(konu)
                if not spotlar: continue
                if not a.konu or a.konu == konu:
                    kaynak = slaytlar(a.slayt, konu) if a.slayt else None
                    sorunlar += soru_denetle(konu, soru, kaynak)
                    sorunlar += denetle(konu, spotlar, ek_kaynak(a.soru, konu, kaynak) if a.soru else kaynak)
                ad_ = konu.replace("_", "-")  # sayfa adresinde alt çizgi kullanılamıyor
                konular.append({"id": ad_, "ad": ad, "sayi": len(spotlar), **({"soru": len(soru)} if soru else {}),
                                **({"gorsel": n} if (n := sum("gorsel" in x for x in soru)) else {})})
                for x in soru:
                    kimlik[x["id"]] += 1
                    sorular.append([ad_, x["id"], x["slayt"].strip("-"), x["kok"], x["sik"], x["sik"].index(x["dogru"]), x["acik"], " ".join(x["cikti"])] + ([x["gorsel"]] if "gorsel" in x else []))
                for s in spotlar:
                    # Kimlik içerikten gelir: sıra değişse de favoriler doğru spotu gösterir
                    kid = hashlib.sha1(f"{konu}|{s['baslik']}|{s['govde']}".encode()).hexdigest()[:7]
                    kimlik[kid] += 1
                    satirlar.append([ad_, kid, s["slayt"].strip("-"), s["baslik"], s["govde"]] + ([s["kod"]] if s["kod"] else []))
            if konular: dersler.append({"id": d["id"], "ad": d["ad"], "renk": d["renk"], **({} if d["renk"] == BIYOKIMYA else {"nokta": 1}), "konular": konular})
        if dersler: menu.append({"id": k["id"], "ad": k["ad"], "alt": k["alt"], "renk": k["renk"], "dersler": dersler})
    ikiz = [x for x, n in kimlik.items() if n > 1]
    if ikiz: sorunlar.append(f"aynı kimlik: {ikiz}")
    kisa = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    (KOK / "spotlar.json").write_text("[\n" + ",\n".join(map(kisa, satirlar)) + "\n]\n", encoding="utf-8")
    if sorular: (KOK / "sorular.json").write_text("[\n" + ",\n".join(map(kisa, sorular)) + "\n]\n", encoding="utf-8")
    sayfa = KOK / "index.html"
    yeni, n = re.subn(r'(<script type="application/json" id="konular">).*?(</script>)',
                      lambda m: m[1] + kisa(menu).replace("<", "\\u003c") + m[2], sayfa.read_text(encoding="utf-8"), count=1, flags=re.S)
    assert n == 1
    # Çıkmış sınavlar yalnız özel yayında durur (cikmis.json depoda yok); dosya varsa sınav listesi sayfaya yazılır
    if (KOK / "cikmis.json").exists():
        sayac = collections.Counter(x[0] for x in json.loads((KOK / "cikmis.json").read_text(encoding="utf-8")))
        yeni, n = re.subn(r'(<script type="application/json" id="sinavlar">).*?(</script>)', lambda m: m[1] + kisa([[x, sinav_adi(x), y] for x, y in sayac.items()]) + m[2], yeni, count=1)
        assert n == 1
    sayfa.write_text(yeni, encoding="utf-8")
    print("\n".join(sorunlar))
    for k in menu:
        print(f"{k['ad']}: " + ", ".join(f"{d['ad']} {sum(t['sayi'] for t in d['konular'])}" for d in k["dersler"]))
        if any("soru" in t for d in k["dersler"] for t in d["konular"]):
            print("  soru (görselli): " + ", ".join(f"{d['ad']} {sum(t.get('soru', 0) for t in d['konular'])} ({sum(t.get('gorsel', 0) for t in d['konular'])})" for d in k["dersler"]))
    print(f"toplam {len(satirlar)} spot, {len(sorular)} soru, {len(sorunlar)} uyarı")


if __name__ == "__main__":
    main()
