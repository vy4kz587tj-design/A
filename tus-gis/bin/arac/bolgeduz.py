"""bölge kesitinin sınırını hiçbir kelimeyi kesmeyecek yere taşır: python3 -I bolgeduz.py [--yaz] <deste>...   (yarıdan çoğu içerideyse kelime alınır, azı içerideyse dışarıda bırakılır)"""
import sys, re, os; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import slss
yaz="--yaz" in sys.argv
def duz(W,p,b):
    pw,ph,ws=W[p-1]; q=[float(v) for v in b.split(",")]; R=[q[0]*pw/100,q[1]*ph/100,q[2]*pw/100,q[3]*ph/100]; ws=[w for w in ws if any(c.isalnum() for c in w["text"])]
    for tur in range(30):
        deg=False
        for w in ws:
            h=w["bottom"]-w["top"]; u=(w["x0"],w["top"],w["x1"],w["bottom"]); ix=min(u[2],R[2])-max(u[0],R[0]); iy=min(u[3],R[3])-max(u[1],R[1])
            if ix<=0.5 or iy<=0.5: continue
            fx,fy=ix/(u[2]-u[0]),iy/h
            if fx>=0.995 and fy>=0.995: continue
            if fx<0.995:
                if fx>0.5 or tur>15:
                    if u[0]<R[0]: R[0]=u[0]-0.6
                    if u[2]>R[2]: R[2]=u[2]+0.6
                elif u[0]<R[0]: R[0]=u[2]+0.6
                else: R[2]=u[0]-0.6
            else:
                if fy>0.5 or tur>15:
                    if u[1]<R[1]: R[1]=u[1]-0.6
                    if u[3]>R[3]: R[3]=u[3]+0.6
                elif u[1]<R[1]: R[1]=u[3]+0.6
                else: R[3]=u[1]-0.6
            deg=True; break
        if not deg: break
    R=[max(0,R[0]),max(0,R[1]),min(pw,R[2]),min(ph,R[3])]
    return ",".join("%g"%round(v,1) for v in (100*R[0]/pw,100*R[1]/ph,100*R[2]/pw,100*R[3]/ph))
for d in [a for a in sys.argv[1:] if a!="--yaz"]:
    f="/home/user/a/tus-gis/qb/soru/%s.txt"%d; W=slss.words(d); L=open(f,encoding="utf-8").read().split("\n"); n=0
    for i,s in enumerate(L):
        m=re.match(r"(\s*(\d+)\s*\|\s*-@)([\d.,]+)(.*)$",s)
        if not m: continue
        y=duz(W,int(m.group(2)),m.group(3)); e=[float(v) for v in m.group(3).split(",")]; z=[float(v) for v in y.split(",")]
        if max(abs(a-b) for a,b in zip(e,z))>0.25: print(d,"s"+m.group(2),"satır",i+1,m.group(3),"→",y); L[i]=m.group(1)+y+m.group(4); n+=1
    if n and yaz: open(f+".y","w",encoding="utf-8").write("\n".join(L)); os.replace(f+".y",f); print("  yazıldı",n)
