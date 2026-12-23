"""soru sayfalarındaki kesitleri slayt numarasına göre bulup tek görüntüde toplar: python3 -I kesitler.py <deste> <slayt,slayt,...> <çıktı.png> [en px] [sütun]"""
import sys, os, re; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import pypdfium2, proto; from PIL import Image
d,sl,c=sys.argv[1],{int(x) for x in sys.argv[2].split(",")},sys.argv[3]; W=int(sys.argv[4]) if len(sys.argv)>4 else 520; C=int(sys.argv[5]) if len(sys.argv)>5 else 4
ders,konu=proto.DECKS[d]; P=pypdfium2.PdfDocument("/home/user/a/tus-gis/out/%s - %s.pdf"%(ders,konu)); n=len(list(proto.slaytlar(d))); I=[]
for i in range(n,len(P)):
    p=P[i]; t=p.get_textpage(); w,h=p.get_size(); s=t.get_text_range()
    for m in re.finditer(r"Slayt (\d+)",s):
        if int(m.group(1)) not in sl: continue
        b=[t.get_charbox(j) for j in range(m.start(),m.end()) if s[j]!=" "]; x=min(q[0] for q in b); ust=max(q[3] for q in b); sol=x<w/2; r=(0 if sol else w/2, ust+2, w/2 if sol else w)
        z=W/(w/2); im=p.render(scale=z).to_pil().convert("RGB"); y1=round((h-r[1])*z); 
        # kesitin üst sınırı: "CEVAP" etiketi ya da sayfa başı
        ok=[t.get_charbox(k.start())[1] for k in re.finditer("CEVAP",s) if (t.get_charbox(k.start())[0]<w/2)==sol and t.get_charbox(k.start())[1]>ust]; y0=round((h-min(ok))*z) if ok else round(50*z)
        im=im.crop((round(r[0]*z),y0,round(r[2]*z),y1+round(14*z))); I.append((int(m.group(1)),im))
I.sort(key=lambda a:a[0]); rows=[I[i:i+C] for i in range(0,len(I),C)]; T=Image.new("RGB",(C*(W+8),sum(max(x.height for _,x in r)+8 for r in rows)),(90,90,90)); y=0
for r in rows:
    for j,(_,x) in enumerate(r): T.paste(x,(j*(W+8),y))
    y+=max(x.height for _,x in r)+8
T.save(c); print(T.size,[a for a,_ in I])
