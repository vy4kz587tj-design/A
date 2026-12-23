"""birden çok desteden kesit: python3 -I kesitcok.py <çıktı.png> <en> <sütun> <deste>:<slayt,...> ..."""
import sys, re; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import pypdfium2, proto; from PIL import Image, ImageDraw
c,W,C=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); I=[]
for a in sys.argv[4:]:
    d,sl=a.split(":"); sl={int(x) for x in sl.split(",")}; ders,konu=proto.DECKS[d]; P=pypdfium2.PdfDocument("/home/user/a/tus-gis/out/%s - %s.pdf"%(ders,konu)); n=len(list(proto.slaytlar(d)))
    for i in range(n,len(P)):
        p=P[i]; t=p.get_textpage(); w,h=p.get_size(); s=t.get_text_range()
        for m in re.finditer(r"Slayt (\d+)",s):
            if int(m.group(1)) not in sl: continue
            b=[t.get_charbox(j) for j in range(m.start(),m.end()) if s[j]!=" "]; x=min(q[0] for q in b); ust=max(q[3] for q in b); sol=x<w/2; z=W/(w/2); im=p.render(scale=z).to_pil().convert("RGB"); y1=round((h-ust-2)*z)
            ok=[t.get_charbox(k.start())[1] for k in re.finditer("CEVAP",s) if (t.get_charbox(k.start())[0]<w/2)==sol and t.get_charbox(k.start())[1]>ust]; y0=round((h-min(ok))*z) if ok else round(50*z)
            im=im.crop((round((0 if sol else w/2)*z),y0,round((w/2 if sol else w)*z),y1+round(14*z))); ImageDraw.Draw(im).text((150,im.height-20),"%s s%s kitap s.%d"%(d,m.group(1),i+1),fill=(200,0,200)); I.append(im)
rows=[I[i:i+C] for i in range(0,len(I),C)]; T=Image.new("RGB",(C*(W+8),sum(max(x.height for x in r)+8 for r in rows)),(90,90,90)); y=0
for r in rows:
    for j,x in enumerate(r): T.paste(x,(j*(W+8),y))
    y+=max(x.height for x in r)+8
T.save(c); print(T.size,len(I))
