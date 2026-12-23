"""üstünde sarı olmayan başıboş altçizgi: python3 -I bosalt.py <deste>... → deste: sayfa [(x0,y,x1)]"""
import sys,json
top=0
for d in sys.argv[1:]:
    J=json.load(open("/home/user/a/tus-gis/idx/isaret/%s.json"%d)); r=[]
    for p,t in sorted(((k,v) for k,v in J.items() if k.isdigit()),key=lambda u:int(u[0])):
        if not isinstance(t,dict): continue
        for o in t["op"]:
            x0,y0,x1,y1=o[:4]; en=max(0.1,x1-x0); ort=0; h=0
            for b in t["kut"]:
                if b[1]-1<=y0<=b[3]+0.35*(b[3]-b[1])+1.5: ort+=max(0,min(x1,b[2])-max(x0,b[0]))
            if ort<0.5*en: r.append((int(p),round(x0),round(y0),round(x1)))
    top+=len(r); say={}
    for q in r: say.setdefault(q[0],[]).append(q[1:])
    print(d,len(r),{p:v[:4] for p,v in say.items()})
print("toplam",top)
