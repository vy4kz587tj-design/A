# sinavara.py "<regex>" [en fazla satır] : tüm sınav metinlerinde soruyu bul, soru no + metin + şıklar bas
import re,sys,glob,os
S="/tmp/claude-0/s/737002142336/scratchpad/sinav/txt/"
rx=re.compile(sys.argv[1],re.I); mx=int(sys.argv[2]) if len(sys.argv)>2 else 16; only=sys.argv[3] if len(sys.argv)>3 else ""
for f in sorted(glob.glob(S+"*.txt")):
    n=os.path.basename(f)[:-4]
    if n.endswith(".ham") and os.path.exists(S+n[:-4]+".txt"): continue
    if only and only not in n: continue
    L=open(f,encoding="utf8",errors="ignore").read().split("\n"); bas=[i for i,l in enumerate(L) if re.match(r"^[\W_]*(<[^>]*>)?[\W_]*\d{1,3}\s*[\.\)]\s*\S",l) and not re.match(r"^\s*[a-e][\)\.]",l)]
    bas.append(len(L))
    for a,b in zip(bas,bas[1:]):
        t="\n".join(x for x in L[a:b] if x.strip())
        if rx.search(t): print("[%s] "%n+"\n   ".join(re.sub(r"\s+"," ",x)[:230] for x in t.split("\n")[:mx]))
