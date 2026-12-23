# syf.py <pdf> <çıktı.png> <genişlik> <sütun> <sayfa...> : sayfaları yan yana önizleme (bölge için "n:x0,y0,x1,y1" yüzde)
import sys,pypdfium2
from PIL import Image
D=pypdfium2.PdfDocument(sys.argv[1]); W=int(sys.argv[3]); C=int(sys.argv[4]); I=[]
for a in sys.argv[5:]:
    n,_,k=a.partition(":"); p=D[int(n)-1]
    if k:
        b=[float(v)/100 for v in k.split(",")]; im=p.render(scale=W/(b[2]-b[0])/p.get_size()[0]).to_pil().convert("RGB"); im=im.crop((int(b[0]*im.width),int(b[1]*im.height),int(b[2]*im.width),int(b[3]*im.height)))
    else: im=p.render(scale=W/p.get_size()[0]).to_pil().convert("RGB")
    I.append(im)
R=[I[i:i+C] for i in range(0,len(I),C)]; H=[max(x.height for x in r) for r in R]
T=Image.new("RGB",(W*C+8*(C-1),sum(H)+8*(len(R)-1)),(90,90,90)); y=0
for r,h in zip(R,H):
    for i,x in enumerate(r): T.paste(x,(i*(W+8),y))
    y+=h+8
T.save(sys.argv[2]); print(T.size)
