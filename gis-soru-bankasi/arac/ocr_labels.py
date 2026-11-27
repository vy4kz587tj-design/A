# -*- coding: utf-8 -*-
import subprocess, os, json, re, sys
out={}
for f in sorted(os.listdir("labimg")):
    if not f.endswith(".png"): continue
    pg=int(re.search(r"(\d+)",f).group(1))
    tsv=subprocess.run(["tesseract","labimg/"+f,"stdout","-l","tur","--psm","11","tsv"],
                       capture_output=True,text=True).stdout
    words=[]
    for ln in tsv.splitlines()[1:]:
        c=ln.split("\t")
        if len(c)<12: continue
        try: conf=float(c[10])
        except: continue
        txt=c[11].strip()
        if not txt or conf<40: continue
        l,t,w,h=int(c[6]),int(c[7]),int(c[8]),int(c[9])
        words.append({"t":txt,"x":l,"y":t,"w":w,"h":h,"c":conf})
    # aynı satırda yatay yakın kelimeleri birleştir
    words.sort(key=lambda d:(d["y"]//20, d["x"]))
    groups=[]
    for wd in words:
        if groups:
            g=groups[-1]
            if abs((wd["y"]+wd["h"]/2)-(g["y"]+g["h"]/2))<wd["h"]*0.8 and wd["x"]-(g["x"]+g["w"])<wd["h"]*1.6:
                g["t"]+=" "+wd["t"]; g["w"]=wd["x"]+wd["w"]-g["x"]
                g["h"]=max(g["h"],wd["h"]); g["c"]=min(g["c"],wd["c"]); continue
        groups.append(dict(wd))
    out[pg]=groups
json.dump(out,open("lab_labels.json","w",encoding="utf8"),ensure_ascii=False,indent=0)
for pg in sorted(out):
    print("=== s.%d"%pg)
    for g in out[pg]:
        print("   %-55s x=%4d y=%4d w=%4d h=%3d c=%d"%(g["t"][:55],g["x"],g["y"],g["w"],g["h"],g["c"]))
