"""tek satırlık kesitlerde komşu satırla çakışma: python3 -I sikbak.py [eşik]"""
import sys,json,glob,os,collections; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import slss
E=float(sys.argv[1]) if len(sys.argv)>1 else 0.15
for f in sorted(glob.glob("/tmp/claude-0/s/737002142336/scratchpad/serit/*.json")):
    d=os.path.basename(f)[:-5]; L=json.load(open(f)); W=slss.words(d); K=collections.defaultdict(list)
    for p,a0,t,a1,b in L:
        ws=[w for w in W[p-1][2] if any(c.isalnum() for c in w["text"]) and min(w["x1"],a1)-max(w["x0"],a0)>1]; own=[w for w in ws if min(w["bottom"],b)-max(w["top"],t)>0.6*(w["bottom"]-w["top"]) and abs((w["top"]+w["bottom"])/2-(t+b)/2)<0.3*(b-t)]
        if not own: continue
        T=min(w["top"] for w in own); A=max(w["bottom"] for w in own); h=A-T
        o=max([min(w["bottom"],A)-max(w["top"],T) for w in ws if w not in own and abs((w["top"]+w["bottom"])/2-(T+A)/2)>0.35*h]+[0])/h
        if o>E: K[p].append(round(o,2))
    print(d,"kesit",len(L),"sıkışık",sum(map(len,K.values())),{p:(len(v),max(v)) for p,v in sorted(K.items())} if K else "")
