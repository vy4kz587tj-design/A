# kars2.py <deste> <png> <slayt:x0,y0,x1,y1>... : özgün solda, teslim sağda; satır satır
import sys; sys.path[:0]=["/home/user/a/tus-gis/bin","/home/user/a/tus-gis/bin/arac"]
import pypdfium2, slss, os, tamamla as T
from PIL import Image, ImageDraw
d,png=sys.argv[1:3]; V=T.slaytlar(d); D=pypdfium2.PdfDocument(os.path.join(slss.SLIDES,d+".pdf")); R=[]
for a in sys.argv[3:]:
    p,b=a.split(":"); p=int(p); b=[float(v) for v in b.split(",")]; pw=slss.words(d)[p-1][0]; k=min(5,600/(b[2]-b[0]),330/(b[3]-b[1])); r=[]
    for g in (D[p-1], pypdfium2.PdfDocument(V[p])[0]): r.append(g.render(scale=k*pw/g.get_size()[0]).to_pil().convert("RGB").crop([int(v*k) for v in b]))
    J=Image.new("RGB",(1224,r[0].height+4),"red"); J.paste(r[0],(0,0)); J.paste(r[1],(612,0)); ImageDraw.Draw(J).text((4,4),a,fill="magenta"); R.append(J)
kol=2; y=[0]*kol; yer=[]
for J in R: c=y.index(min(y)); yer.append((c*1234,y[c])); y[c]+=J.height
K=Image.new("RGB",(1234*kol,max(y)),"gray")
for J,(x,t) in zip(R,yer): K.paste(J,(x,t))
K.save(png); print(K.size)
