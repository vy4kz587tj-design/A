# kes.py <tahta pdf> <çıktı> <x0> <y0> <x1> <y1> [genişlik]  (x,y: 1800 genişlikli önizleme koordinatı) · koordinatsız: tamamı
import sys, pypdfium2 as P
D=P.PdfDocument(sys.argv[1]); p=D[0]; W,H=p.get_size(); a=[float(v) for v in sys.argv[3:7]]; k=W/1800
if not a: im=p.render(scale=1800/W).to_pil().convert("RGB")
else:
    x0,y0,x1,y1=(v*k for v in a); en=float(sys.argv[7]) if len(sys.argv)>7 else 1900
    im=p.render(scale=en/(x1-x0),crop=(x0,H-y1,W-x1,y0)).to_pil().convert("RGB")
im.save(sys.argv[2]); print(im.size, round(W), round(H))
