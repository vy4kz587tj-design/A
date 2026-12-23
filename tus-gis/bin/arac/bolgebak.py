"""soru kaynağındaki bölge (-@x0,y0,x1,y1) kesitlerinin sınırı bir yazıyı kesiyor mu: python3 -I bolgebak.py <deste>..."""
import sys, re, collections; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import slss
for d in sys.argv[1:]:
    W=slss.words(d); B=collections.defaultdict(list)
    for n,s in enumerate(open("/home/user/a/tus-gis/qb/soru/%s.txt"%d,encoding="utf-8"),1):
        m=re.match(r"\s*(\d+)\s*\|\s*-@([\d.,]+)",s)
        if m: B[int(m.group(1)),m.group(2)].append(n)
    for (p,b),L in sorted(B.items()):
        pw,ph,ws=W[p-1]; q=[float(v) for v in b.split(",")]; X0,Y0,X1,Y1=q[0]*pw/100,q[1]*ph/100,q[2]*pw/100,q[3]*ph/100; K=[]
        for w in ws:
            if not any(c.isalnum() for c in w["text"]): continue
            h=w["bottom"]-w["top"]; en=w["x1"]-w["x0"]; u=(w["x0"],w["top"]+0.18*h,w["x1"],w["bottom"]-0.18*h)
            ix=min(u[2],X1)-max(u[0],X0); iy=min(u[3],Y1)-max(u[1],Y0)
            if ix<=0.03*en or iy<=0.05*h: continue
            if ix<0.95*en or iy<0.92*(u[3]-u[1]): K.append(w["text"][:14])
        if K: print(d,"s%d"%p,b,"satır",L,"kesilen",len(K),K[:7],flush=True)
