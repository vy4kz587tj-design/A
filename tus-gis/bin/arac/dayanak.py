"""soru bloğu + slaytta geçen yer: python3 -I dayanak.py <deste> <kökten parça> <slaytta aranacak düzenli ifade>"""
import sys,re; sys.path.insert(0,"/home/user/a/tus-gis/bin"); import slss
A=sys.argv[1:]
for d,k,r in zip(A[::3],A[1::3],A[2::3]):
    for b in re.split(r"\n\s*\n",open("/home/user/a/tus-gis/qb/soru/%s.txt"%d,encoding="utf-8").read()):
        if k in b and not b.startswith("@"): print("=====",d,"\n"+b)
    for p,(w,h,ws) in enumerate(slss.words(d),1):
        s=" ".join(x["text"] for x in ws); son=-1
        for m in re.finditer(r,s):
            if m.start()>son: print("  s%d |"%p,s[max(0,m.start()-130):m.end()+170]); son=m.end()+170
