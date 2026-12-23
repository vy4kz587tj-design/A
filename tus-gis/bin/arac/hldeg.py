"""soru kaynağında hl değiştir: girdi satırı 'deste|sayfa|eski hl|yeni hl' ; eski hl o sayfada tek geçmeli (birden çoksa '#n' ile sıra)"""
import sys,os,re,shutil,time
S="/tmp/claude-0/s/737002142336/scratchpad/"; B="/home/user/a/tus-gis/qb/soru/"; T={}
for l in open(sys.argv[1],encoding="utf-8"):
    l=l.rstrip("\n")
    if l.strip(): d,p,a,b=[x.strip() for x in l.split("||")]; T.setdefault(d,[]).append((p,a,b))
for d,L in T.items():
    f=B+d+".txt"; s=open(f,encoding="utf-8").read().split("\n"); shutil.copy(f,S+"bak/%s.txt.%d"%(d,time.time())); n=0
    for p,a,b in L:
        m=re.match(r"(.*)#(\d+)$",a); a,k=(m[1].strip(),int(m[2])) if m else (a,0)
        ix=[i for i,x in enumerate(s) if re.match(r"%s \| "%re.escape(p),x) and x.split(" | ")[1].startswith(a)]
        if not ix: print("OLMADI",d,p,a[:50]); continue
        if len(ix)>1 and not k:
            print(d,p,a[:30],len(ix),"soruda")
            for i in ix[1:]: c=s[i].split(" | "); c[1]=b; s[i]=" | ".join(c); n+=1
        i=ix[k-1 if k else 0]; c=s[i].split(" | "); c[1]=b; s[i]=" | ".join(c); n+=1
    open(f+".y","w",encoding="utf-8").write("\n".join(s)); os.replace(f+".y",f); print(d,n,"değişti")
