# kirp.py <pdf> <çıktı.png> <sayfa> <x0,y0,x1,y1 yüzde> [genişlik]: slayttan soru şekli kırpar
import sys, pypdfium2
from PIL import Image
D=pypdfium2.PdfDocument(sys.argv[1]); p=D[int(sys.argv[3])-1]; b=[float(v)/100 for v in sys.argv[4].split(",")]; W=int(sys.argv[5]) if len(sys.argv)>5 else 1400
im=p.render(scale=W/(b[2]-b[0])/p.get_size()[0]).to_pil().convert("RGB"); im=im.crop((int(b[0]*im.width),int(b[1]*im.height),int(b[2]*im.width),int(b[3]*im.height))); im.save(sys.argv[2]); print(sys.argv[2].split("/")[-1],im.size)
