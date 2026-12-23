# kars.py <deste> <png> <slayt:x0,y0,x1,y1>... : özgün (üst) ve teslim (alt) aynı bölge yan yana; pt
import sys,json; sys.path[:0]=["/home/user/a/tus-gis/bin","/home/user/a/tus-gis/bin/arac"]
import pypdfium2, slss, os, tamamla as T
from PIL import Image
d,png=sys.argv[1:3]; V=T.slaytlar(d); D=pypdfium2.PdfDocument(os.path.join(slss.SLIDES,d+".pdf")); C=[]
for a in sys.argv[3:]:
    p,b=a.split(":"); p=int(p); b=[float(v) for v in b.split(",")]; pw=slss.words(d)[p-1][0]; k=min(4,1200/(b[2]-b[0]))
    for g in (D[p-1], pypdfium2.PdfDocument(V[p])[0]): C.append(g.render(scale=k*pw/g.get_size()[0]).to_pil().convert("RGB").crop([int(v*k) for v in b]))
W=max(c.width for c in C); J=Image.new("RGB",(W,sum(c.height+6 for c in C)),"red"); y=0
for c in C: J.paste(c,(0,y)); y+=c.height+6
J.save(png); print(J.size)
