# slayt metninde ara: python3 -I sg.py "<regex>" <deste,deste> [bağlam harfi]
import re,sys,unicodedata
rx=re.compile(sys.argv[1],re.I); n=int(sys.argv[3]) if len(sys.argv)>3 else 70
for d in sys.argv[2].split(","):
    t=open("/home/user/a/tus-gis/slides/txt/k1_%s.txt"%d,encoding="utf8").read()
    say=0
    for i,s in enumerate(re.split(r"=== SLAYT \d+ ===",t)[1:],1):
        s=re.sub(r"\s+"," ",s)
        son=-1
        for m in rx.finditer(s):
            if m.start()<son: continue
            son=m.end()+n; print("%s s%d: …%s…"%(d,i,s[max(0,m.start()-n):m.end()+n])); say+=1
            if say>=9: break
        if say>=9: break
