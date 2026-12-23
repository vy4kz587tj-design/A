# tusara.py "<regex>" : TUS havuzunda ara; id | yıl | kök | şıklar | işaretli
import json,re,sys
D=json.load(open("/home/user/a/tus-gis/qb/all_tt.json",encoding="utf8")); rx=re.compile(sys.argv[1],re.I)
D=D if isinstance(D,list) else D.get("q") or list(D.values())
n=0
for q in D:
    t=(q.get("stem") or q.get("q") or "")+" "+" ".join(str(x) for x in (q.get("o") or q.get("opts") or []))
    if rx.search(t):
        n+=1; print("%s | %s | %s\n    %s | ✔%s"%(q.get("id") or q.get("no") or "",q.get("exam") or q.get("src") or "",re.sub(r"\s+"," ",(q.get("stem") or q.get("q") or ""))[:420]," / ".join(re.sub(r"\s+"," ",str(x))[:90] for x in (q.get("o") or q.get("opts") or [])),q.get("a")))
print(n)
