# -*- coding: utf-8 -*-
# Tüm soru setlerini tek JSON'a aktarır (interaktif uygulama için).
import sys, json, importlib
sys.path.insert(0, ".")

SLIDE = [
 ("sorular_mide","Anatomi","Mide anatomisi","Mide Anatomisi slaytı"),
 ("sorular_dil","Anatomi","Dil ve diş anatomisi","Dil ve Diş Anatomisi slaytı"),
 ("sorular_farinks","Anatomi","Farinks ve özefagus","Pharynx ve Oesophagus slaytı"),
 ("sorular_karin","Anatomi","Karın kasları ve inguinal kanal","Karın Kasları ve İnguinal Kanal slaytı"),
 ("sorular_agiz","Anatomi","Ağız, damak ve tükürük bezleri","Ağız ve Tükürük Bezleri slaytı"),
 ("sorular_ozmh","Histoloji","Özefagus ve mide histolojisi","Özefagus ve Mide Histolojisi slaytı"),
 ("sorular_bagirsak","Histoloji","İnce ve kalın bağırsak histolojisi","İnce ve Kalın Bağırsak Histolojisi slaytı"),
 ("sorular_agizhisto","Histoloji","Ağız ve bağlantılı yapılar histolojisi","Ağız ve Bağlantılı Yapılar slaytı"),
 ("sorular_tukpank","Histoloji","Tükürük bezleri ve pankreas histolojisi","Tükürük Bezleri ve Pankreas slaytı"),
 ("sorular_karb","Biyokimya","Karbonhidrat metabolizması","Karbonhidrat Metabolizması slaytı"),
 ("sorular_enterik","Mikrobiyoloji","Enterik gram negatif çomaklar","Enterik Gram Negatif Çomaklar slaytı"),
 ("sorular_salmshig","Mikrobiyoloji","Salmonella ve Shigella","Salmonella ve Shigella slaytı"),
 ("sorular_neisseria","Mikrobiyoloji","Neisseria ve Moraxella","Neisseria ve Moraxella slaytı"),
 ("sorular_ricnoc","Mikrobiyoloji","Rickettsia ve Nocardia","Rickettsia ve Nocardia slaytı"),
 ("sorular_chlamyc","Mikrobiyoloji","Chlamydia ve Mycoplasma","Chlamydia ve Mycoplasma slaytı"),
 ("sorular_borlep","Mikrobiyoloji","Borrelia ve Leptospira","Borrelia ve Leptospira slaytı"),
]
PREP = [
 ("sorular_lab","Anatomi lab","Atlas (maket)","Komite 2 anatomi atlası"),
 ("sorular_anoprat","Anatomi lab","Pratik defteri (maket)","Komite 2 anatomi pratik defteri"),
 ("sorular_histoprat","Histoloji lab","Preparatlar","Komite 2 histoloji pratik defteri"),
]
BOOK = [
 ("sorular_kitap_ana","Anatomi","Kitap kaynaklı (sindirim sistemi)"),
 ("sorular_kitap_mik","Mikrobiyoloji","Kitap kaynaklı (klinik bakteriyoloji)"),
]

out = []; i = 0
for mod, ders, konu, kaynak in SLIDE:
    M = importlib.import_module(mod)
    for k, ((qt, opts, cor, pg, flag), r) in enumerate(zip(M.Q, M.R)):
        i += 1
        out.append({"id": i, "d": ders, "k": konu, "q": qt, "o": list(opts),
                    "c": "ABCDE".index(cor), "e": r,
                    "s": "%s – slayt %d" % (kaynak, pg),
                    "x": ("%s S%s" % (flag[0], flag[1][1:])) if isinstance(flag, tuple) else None,
                    "t": "slayt"})
for mod, ders, konu, kaynak in PREP:
    M = importlib.import_module(mod)
    for q in M.Q:
        qt, opts, cor, pg, flag, target, mode, exp = q
        i += 1
        out.append({"id": i, "d": ders, "k": konu, "q": qt, "o": list(opts),
                    "c": "ABCDE".index(cor), "e": exp,
                    "s": "%s – s.%d" % (kaynak, pg),
                    "x": ("%s S%s" % (flag[0], flag[1][1:])) if isinstance(flag, tuple) else None,
                    "t": "lab"})
for mod, ders, konu in BOOK:
    M = importlib.import_module(mod)
    for q in M.Q:
        qt, opts, cor, src, flag, exp = q
        i += 1
        out.append({"id": i, "d": ders, "k": konu, "q": qt, "o": list(opts),
                    "c": "ABCDE".index(cor), "e": exp, "s": src,
                    "x": ("%s S%s" % (flag[0], flag[1][1:])) if isinstance(flag, tuple) else None,
                    "t": "kitap"})

json.dump(out, open("sorular.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
import collections
print(len(out), "soru")
print(dict(collections.Counter(x["d"] for x in out)))
print(dict(collections.Counter(x["t"] for x in out)))
print("çıkmış:", sum(1 for x in out if x["x"]))
