# -*- coding: utf-8 -*-
import json, re, subprocess
LB=json.load(open("lab_labels.json",encoding="utf8"))
titles={}
txt=subprocess.run(["pdftotext","-layout","-f","4","-l","38","labs/komite2_atlas.pdf","-"],capture_output=True,text=True).stdout
for i,pg in enumerate(txt.split("\f")):
    ls=[l.strip() for l in pg.split("\n") if l.strip()]
    titles[i+4]=ls[0] if ls else ""
BAD=re.compile(r"(^|\s)(KARIN|MİDE|KOLON|DİL|AĞIZ|PANKREAS|DUODENUM|REKTUS|ABDOMİNAL|TRUNCUS|RENAL|MESANE|KARACİĞER|ÇEKUM|JEJENUM|MALPİGHİ|SAFRA|DALAK|BÖBREK|ÜRETER|GENEL|KESİT|ORGANLAR|FARKLARI|ARTERLER|CİSİMCİĞİ|YÜZ|DUVAR|DUVARI|KILIFI|DIŞ|İÇ|ÜST|ALT|ARKA|ÖN|ve|DALLARI|SİSTEM)(\s|$)")
pool={}
for k,v in LB.items():
    pg=int(k); good=[]
    for g in v:
        t=g["t"].strip()
        if g["w"]<40 or g["h"]<14 or g["c"]<80: continue
        if len(t)<7: continue
        if t.upper()==t and BAD.search(t.upper()): continue
        if not re.search(r"[A-Za-zÇĞİÖŞÜçğıöşü]{4}",t): continue
        if re.search(r"[0-9]{2,}",t): continue
        t=t.strip(" .,:;—–-()>|#“”\"'").replace("İ","İ")
        if len(t)<7: continue
        good.append({"t":t,"x":g["x"],"y":g["y"],"w":g["w"],"h":g["h"],"c":g["c"]})
    if good: pool[pg]=good
json.dump({"titles":titles,"pool":pool},open("lab_pool.json","w",encoding="utf8"),ensure_ascii=False)
for pg in sorted(pool):
    print("=== s.%d  %s"%(pg,titles.get(pg,"")))
    for i,g in enumerate(pool[pg]):
        print("  [%d] %-46s (%4d,%4d,%4d,%3d) c=%d"%(i,g["t"][:46],g["x"],g["y"],g["w"],g["h"],g["c"]))
