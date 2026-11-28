# -*- coding: utf-8 -*-
import os, sys, json, time, importlib
sys.path.insert(0, ".")
from build import build
from shuffle import shuffle_q
TAGS = json.load(open("meditus_tags.json", encoding="utf8"))
DECKS = {
 "ozmh":      ("ozmh.pdf",      "sorular_ozmh",      "GİS – ÖZEFAGUS VE MİDE HİSTOLOJİSİ",        ["ÖZEFAGUS VE MİDE HİSTOLOJİSİ","SORU BANKASI (slayt kaynaklı)"]),
 "bagirsak":  ("bagirsak.pdf",  "sorular_bagirsak",  "GİS – İNCE VE KALIN BAĞIRSAK HİSTOLOJİSİ",  ["İNCE VE KALIN BAĞIRSAK","HİSTOLOJİSİ – SORU BANKASI"]),
 "agizhisto": ("agizhisto.pdf", "sorular_agizhisto", "GİS – AĞIZ VE BAĞLANTILI YAPILAR HİSTOLOJİSİ",["AĞIZ VE BAĞLANTILI YAPILAR","HİSTOLOJİSİ – SORU BANKASI"]),
 "tukpank":   ("tukpank.pdf",   "sorular_tukpank",   "GİS – TÜKÜRÜK BEZLERİ VE PANKREAS HİSTOLOJİSİ",["TÜKÜRÜK BEZLERİ VE PANKREAS","HİSTOLOJİSİ – SORU BANKASI"]),
 "mide":      ("mide.pdf",      "sorular_mide",      "GİS – MİDE ANATOMİSİ",                       ["MİDE ANATOMİSİ","SORU BANKASI (slayt kaynaklı)"]),
 "dil":       ("dil.pdf",       "sorular_dil",       "GİS – DİL VE DİŞ ANATOMİSİ",                 ["DİL VE DİŞ ANATOMİSİ","SORU BANKASI (slayt kaynaklı)"]),
 "farinks":   ("farinks.pdf",   "sorular_farinks",   "GİS – FARİNKS VE ÖZEFAGUS ANATOMİSİ",        ["FARİNKS VE ÖZEFAGUS ANATOMİSİ","SORU BANKASI (slayt kaynaklı)"]),
 "karin":     ("karin.pdf",     "sorular_karin",     "GİS – KARIN KASLARI VE İNGUİNAL KANAL",      ["KARIN KASLARI VE İNGUİNAL KANAL","SORU BANKASI (slayt kaynaklı)"]),
 "agiz":      ("agiz.pdf",      "sorular_agiz",      "GİS – AĞIZ, DAMAK VE TÜKÜRÜK BEZLERİ ANATOMİSİ",["AĞIZ, DAMAK VE TÜKÜRÜK BEZLERİ","ANATOMİSİ – SORU BANKASI"]),
 "karb":      ("karb.pdf",      "sorular_karb",      "GİS – KARBONHİDRAT METABOLİZMASI (BİYOKİMYA)",["KARBONHİDRAT METABOLİZMASI","TIBBİ BİYOKİMYA"]),
 "karb2":     ("karb.pdf",      "sorular_karb2",     "GİS – KARBONHİDRAT METABOLİZMASI (EK SORULAR)",["KARBONHİDRAT METABOLİZMASI","EK SORULAR"]),
 "enterik":   ("enterik.pdf",   "sorular_enterik",   "GİS – ENTERİK GRAM NEGATİF ÇOMAKLAR",        ["ENTERİK GRAM NEGATİF ÇOMAKLAR","MİKROBİYOLOJİ – SORU BANKASI"]),
 "salmshig":  ("salmshig.pdf",  "sorular_salmshig",  "GİS – SALMONELLA VE SHIGELLA",               ["SALMONELLA VE SHIGELLA","MİKROBİYOLOJİ – SORU BANKASI"]),
 "neisseria": ("neisseria.pdf", "sorular_neisseria", "GİS – NEISSERIA VE MORAXELLA",               ["NEISSERIA VE MORAXELLA","MİKROBİYOLOJİ – SORU BANKASI"]),
 "ricnoc":    ("ricnoc.pdf",    "sorular_ricnoc",    "GİS – RICKETTSIA VE NOCARDIA CİNSLERİ",      ["RICKETTSIA VE NOCARDIA","MİKROBİYOLOJİ – SORU BANKASI"]),
 "chlamyc":   ("chlamyc.pdf",   "sorular_chlamyc",   "GİS – CHLAMYDIA VE MYCOPLASMA",              ["CHLAMYDIA VE MYCOPLASMA","MİKROBİYOLOJİ – SORU BANKASI"]),
 "borlep":    ("borlep.pdf",    "sorular_borlep",    "GİS – BORRELIA VE LEPTOSPIRA",               ["BORRELIA VE LEPTOSPIRA","MİKROBİYOLOJİ – SORU BANKASI"]),
}
# Bu destelerde yazı dekoratif görsellerin üstünde; görsel filtresi kapalı olmalı.
NOFILTER = {"ozmh", "tukpank", "karin", "agiz"}
for key in sys.argv[1:]:
    src, mod, header, title = DECKS[key]
    M = importlib.import_module(mod)
    xt = TAGS.get(mod)
    t0 = time.time()
    print("BASLA", key, flush=True)
    build(src, shuffle_q(M.Q), os.environ.get("PFX","v2_")+"%s.pdf" % key, header, title, rat=M.R, xtag=xt, jq=int(os.environ.get("JQ","80")),
          imgfilter=(key not in NOFILTER), slides=(os.environ.get("SLIDES","1")=="1"))
    print("OK", key, len(M.Q), "soru", round(time.time()-t0), "sn", flush=True)
print("BITTI", flush=True)
