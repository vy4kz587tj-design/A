# -*- coding: utf-8 -*-
import random, re
KEEP_LAST = ("hiçbiri","hepsi","hiçbir","tümü","yukarıdakilerin")
def _fixed(o):
    t=o.lower()
    return any(t.startswith(k) or k in t[:14] for k in KEEP_LAST)
def shuffle_q(Q, seed=20261123):
    rnd=random.Random(seed); out=[]
    for i,(qt,opts,cor,pg,flag) in enumerate(Q):
        opts=list(opts); ci="ABCDE".index(cor)
        if isinstance(flag,tuple):
            out.append((qt,tuple(opts),cor,pg,flag)); continue
        if any(re.match(r"^\s*(I{1,3}V?|IV|V)\b[,\s]", o) or ("doğru" in o.lower() and "," in o) for o in opts):
            out.append((qt,tuple(opts),cor,pg,flag)); continue
        tail=[j for j in range(len(opts)) if _fixed(opts[j])]
        free=[j for j in range(len(opts)) if j not in tail]
        perm=free[:]; rnd.shuffle(perm)
        order=perm+tail
        newopts=[opts[j] for j in order]
        out.append((qt,tuple(newopts),"ABCDE"[order.index(ci)],pg,flag))
    return out
