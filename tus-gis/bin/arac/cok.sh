# birden çok desteden slaytları tek görselde toplar: bash cok.sh <çıktı.png> <genişlik> <sütun> <deste>:<slayt,..> ...
S=/tmp/claude-0/s/737002142336/scratchpad; C=$1; W=$2; K=$3; shift 3; n=0; L=""
for a in "$@"; do n=$((n+1)); bash $S/gns.sh ${a%%:*} ${a#*:} $S/cok$n.png $W 1 & L="$L $S/cok$n.png"; done; wait
python3 -I - $C $W $K $L << 'PY'
import sys; from PIL import Image
C,W,K,*L=sys.argv[1:]; W=int(W); K=int(K); r=[]
for f in L:
    im=Image.open(f).convert("RGB"); y=0; px=im.load(); H=im.height
    # tek sütun: slaytlar arasındaki gri çizgiden böl
    b=[]; t=0
    for y in range(H):
        g=all(px[x,y]==(90,90,90) for x in range(0,min(W,im.width),37))
        if g and t is not None: b.append((t,y)); t=None
        elif not g and t is None: t=y
    if t is not None: b.append((t,H))
    r+=[im.crop((0,a,min(W,im.width),e)) for a,e in b if e-a>40]
sat=[r[i:i+K] for i in range(0,len(r),K)]; H=sum(max(x.height for x in s)+8 for s in sat); T=Image.new("RGB",(K*(W+8),H),(90,90,90)); y=0
for s in sat:
    for k,x in enumerate(s): T.paste(x,(k*(W+8),y))
    y+=max(x.height for x in s)+8
T.save(C); print(len(r),T.size)
PY
