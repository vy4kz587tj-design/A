import sys; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import slss
d=sys.argv[1]; SEC=[n for q in sys.argv[2].split(",") for n in range(int(q.split("-")[0]),int(q.split("-")[-1])+1)]; W=slss.words(d); R=slss.resim_yazi(d) if len(sys.argv)>3 else {}
print(d,len(W),"slayt")
for p in [n for n in SEC if n<=len(W)]:
    t=" / ".join(" ".join(w["text"] for w in g) for g in slss._rows(W[p-1][2])); r=R.get(p,R.get(str(p),[])); print("==",p,"»",t[:1500]+((" ## RESİM: "+" ".join(w["text"] for w in r)[:400]) if r else ""))
