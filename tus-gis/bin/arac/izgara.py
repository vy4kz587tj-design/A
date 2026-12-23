# izgara.py <çıktı.png> <deste,sayfa,x0,y0,x1,y1,ölçek[,adım]>... : temiz slaydın kesitini pt ızgarasıyla büyütür (ekyazi kutusu yazmak için), alt alta dizer
import sys; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import slss, os, pypdfium2
from PIL import Image, ImageDraw, ImageFont
F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",11); out=[]
for a in sys.argv[2:]:
    q=a.split(","); d,p=q[0],int(q[1]); box=[float(v) for v in q[2:6]]; k=float(q[6]); adim=int(q[7]) if len(q)>7 else 20
    pw,ph,_=slss.words(d)[p-1]; P=pypdfium2.PdfDocument(slss.ocr_kaynak(os.path.join(slss.SLIDES,d+".pdf")))[p-1]
    im=P.render(scale=k*pw/P.get_size()[0]).to_pil().convert("RGB").crop(tuple(int(v*k) for v in box)); D=ImageDraw.Draw(im)
    x=(int(box[0])//adim+1)*adim
    while x<box[2]: D.line([((x-box[0])*k,0),((x-box[0])*k,im.height)],fill=(0,160,255),width=1); D.text(((x-box[0])*k+1,0),str(x),fill=(255,0,0),font=F); x+=adim
    y=(int(box[1])//adim+1)*adim
    while y<box[3]: D.line([(0,(y-box[1])*k),(im.width,(y-box[1])*k)],fill=(0,160,255),width=1); D.text((0,(y-box[1])*k),str(y),fill=(255,0,0),font=F); y+=adim
    out.append(im)
T=Image.new("RGB",(max(i.width for i in out),sum(i.height+6 for i in out)),(90,90,90)); y=0
for i in out: T.paste(i,(0,y)); y+=i.height+6
T.save(sys.argv[1]); print(T.size,[i.size for i in out])
