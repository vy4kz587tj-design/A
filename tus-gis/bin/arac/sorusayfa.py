# sorusayfa.py <pdf> <ilk> <son> <png> [genişlik] [sütun]: soru sayfalarını tek görüntüye dizer
import sys, pypdfium2
from PIL import Image
f,a,b,png=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; W=int(sys.argv[5]) if len(sys.argv)>5 else 420; K=int(sys.argv[6]) if len(sys.argv)>6 else 6
D=pypdfium2.PdfDocument(f); R=[]
for i in range(a-1,min(b,len(D))):
    p=D[i]; R.append(p.render(scale=W/p.get_size()[0]).to_pil().convert("RGB"))
H=max(r.height for r in R); n=-(-len(R)//K); C=Image.new("RGB",(K*(W+6),n*(H+6)),"gray")
for j,r in enumerate(R): C.paste(r,((j%K)*(W+6),(j//K)*(H+6)))
C.save(png); print(C.size,len(D))
