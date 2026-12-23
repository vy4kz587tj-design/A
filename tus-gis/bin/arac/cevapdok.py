"""kök → doğru cevap, tek satır: python3 -I cevapdok.py <deste>..."""
import re,sys
for d in sys.argv[1:]:
    print("##",d[3:]); n=0
    for b in re.split(r"\n\s*\n",open("/home/user/a/tus-gis/qb/soru/%s.txt"%d,encoding="utf-8").read()):
        L=[l for l in b.split("\n") if l.strip()]; i=[k for k,l in enumerate(L) if re.match(r"(\d+|-)[^|]*\|",l)]
        if not i: continue
        n+=1; g=L[i[0]+1:]; kok=" ".join(l.lstrip("~") for l in g if not re.match(r"[+\-=!&%] ?",l)); dg=[l[2:] for l in g if l.startswith("+ ")]
        kok=re.sub(r"\s*(aşağıdakilerden |hangi(si|sidir|leri|leridir)|nedir|\?)\s*"," ",kok).strip(); print("%d %s → %s"%(n,kok[:150]," | ".join(dg)))
