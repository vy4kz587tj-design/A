# ustcizgi.py <çıktı öneki> <deste>...: altçizgisi harflerin üstüne binen kelimeler; önbellekteki işareti kullanır, bulduklarını teslim dosyasındaki gibi basıp toplu görüntüye dizer
import sys, os, json, io
sys.path.insert(0,"/home/user/a/tus-gis/bin")
import vektor as V, slss, pikepdf, pypdfium2
from PIL import Image, ImageDraw, ImageFont
out=[]; F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13)
for d in sys.argv[2:]:
    f=os.path.join(slss.ROOT,"idx","isaret",d+".json")
    if not os.path.exists(f): print("önbellek yok",d); continue
    J=json.load(open(f)); W=slss.words(d); R=slss.resim_yazi(d); oc=slss.ocr_sayfa(d); K=slss.katman(os.path.join(slss.SLIDES,d+".pdf")); bul={}
    for p in range(1,len(W)+1):
        t=J.get(str(p))
        if not t: continue
        if p in oc and (R.get(p) or len(W[p-1][2])<25): ws=[(w,1) for w in K[p-1][2]]+[(w,0) for w in R.get(p,[])]
        else: ws=[(w,p not in oc) for w in W[p-1][2]]
        for w,asil in ws:
            h=w["bottom"]-w["top"]
            if len(w["text"].strip())<2 or h<=0 or not any(c.isalnum() for c in w["text"]): continue
            cx=(w["x0"]+w["x1"])/2; cy=(w["top"]+w["bottom"])/2; e=0.70 if asil else 0.55
            if not any(b[0]<=cx<=b[2] and b[1]<=cy<=b[3] for b in t["kut"]): continue
            for o in t["op"]:
                if min(o[2],w["x1"])-max(o[0],w["x0"])>0.35*(w["x1"]-w["x0"]) and o[1]<w["top"]+e*h and o[3]>w["top"]+0.3*h: bul.setdefault(p,[]).append((w["text"],w["x0"],w["top"],w["x1"],w["bottom"],asil)); break
    if not bul: print(d,0); continue
    print(d,{p:[(x[0],"m" if x[5] else "r") for x in v][:5] for p,v in bul.items()})
    src,kl=V._kaynak(d); D=pikepdf.new(); L=sorted(bul)
    for p in L:
        ic,ky,pw,ph,_=V.slayt_kur(D,src,kl,d,p,J[str(p)]); q=D.add_blank_page(page_size=(pw,ph)); q.obj["/Contents"]=D.make_stream(ic); q.obj["/Resources"]=ky
    b=io.BytesIO(); D.save(b); P=pypdfium2.PdfDocument(b.getvalue())
    for i,p in enumerate(L):
        im=P[i].render(scale=3).to_pil().convert("RGB")
        for v in bul[p][:3]:
            c=im.crop((max(0,int(v[1]*3-150)),max(0,int(v[2]*3-60)),min(im.width,int(v[3]*3+150)),min(im.height,int(v[4]*3+60)))); c.thumbnail((420,200)); g=Image.new("RGB",(426,c.height+20),"white"); g.paste(c,(0,18)); ImageDraw.Draw(g).text((2,1),"%s s%d %s %s"%(d[3:],p,v[0][:22],"m" if v[5] else "r"),fill=(0,0,0),font=F); out.append(g)
if out:
    C=5; kol=[0]*C; yer=[]
    for g in out: j=kol.index(min(kol)); yer.append((j*430,kol[j])); kol[j]+=g.height+4
    T=Image.new("RGB",(C*430,max(kol)),(90,90,90))
    for g,q in zip(out,yer): T.paste(g,q)
    T.save(sys.argv[1]+".png"); print(len(out),T.size)
