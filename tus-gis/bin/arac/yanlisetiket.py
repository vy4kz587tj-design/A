# yanlisetiket.py <çıktı öneki> <deste>...: resim içi OCR kelimelerinden kendi kutusu yeniden okununca tutmayanlar (çizimi yazı sanma) → toplu görüntü + liste
import sys, os, json, re, difflib, subprocess, tempfile, concurrent.futures as cf
sys.path.insert(0,"/home/user/a/tus-gis/bin")
import slss, pypdfium2
from PIL import Image, ImageDraw, ImageFont, ImageOps
nr=lambda t: re.sub(r"[^a-z0-9]","",slss.fold(t))
def oku(im,psm):
    with tempfile.TemporaryDirectory() as t:
        im.save(t+"/a.png")
        try: return subprocess.run(["tesseract",t+"/a.png","-","-l","tur","--psm",str(psm)],capture_output=True,text=True,timeout=20,env=dict(os.environ,OMP_THREAD_LIMIT="1")).stdout.strip()
        except subprocess.TimeoutExpired: return ""
def bak(a):
    im,yazi=a; en=0
    for psm,ters in ((8,0),(7,0),(8,1)):
        g=ImageOps.expand(ImageOps.invert(im) if ters else im,16,255 if not ters else 0); o=nr(oku(g,psm)); n=nr(yazi); en=max(en,difflib.SequenceMatcher(None,o,n).ratio() if o and n else 0)
        if en>=0.6: break
    return en
if __name__=="__main__":
    F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13); out=[]; L2=[]
    for d in sys.argv[2:]:
        W=slss.words(d); R=slss.resim_yazi(d); f=os.path.join(slss.ROOT,"idx","isaret",d+".json"); J=json.load(open(f)) if os.path.exists(f) else {}
        P=pypdfium2.PdfDocument(slss.ocr_kaynak(os.path.join(slss.SLIDES,d+".pdf"))); aday=[]
        for p,L in sorted(R.items()):
            t=J.get(str(p)); pw,ph,_=W[p-1]
            if J and not t: continue
            s=[w for w in L if not w.get("e") and (w.get("c",99)<78 or w.get("n",9)<=2) and any(c.isalnum() for c in w["text"]) and (not t or any(b[0]<=(w["x0"]+w["x1"])/2<=b[2] and b[1]<=(w["top"]+w["bottom"])/2<=b[3] for b in t["kut"]))]
            if not s: continue
            g=P[p-1]; k=300/72*pw/g.get_size()[0]; im=g.render(scale=k).to_pil().convert("RGB"); z=im.width/pw
            for w in s:
                h=w["bottom"]-w["top"]; q=im.convert("L").crop((int((w["x0"]-0.15*h)*z),int((w["top"]-0.2*h)*z),int((w["x1"]+0.15*h)*z)+1,int((w["bottom"]+0.2*h)*z)+1)); r=max(1,48/max(1,q.height)); q=q.resize((max(8,int(q.width*r)),max(8,int(q.height*r))),Image.LANCZOS); aday.append((d,p,w,q,im))
        with cf.ThreadPoolExecutor(3) as ex: S=list(ex.map(bak,[(a[3],a[2]["text"]) for a in aday]))
        kt=[(a,s) for a,s in zip(aday,S) if s<0.5]; print(d,"aday",len(aday),"tutmayan",len(kt),flush=True)
        for (d_,p,w,q,im),s in kt:
            z=im.width/W[p-1][0]; h=w["bottom"]-w["top"]; b=(w["x0"]-45,w["top"]-14,w["x1"]+45,w["bottom"]+14); c=im.crop(tuple(int(v*z) for v in b)); D=ImageDraw.Draw(c); D.rectangle([45*z,14*z,c.width-45*z,c.height-14*z],outline=(255,0,0),width=2); c.thumbnail((300,150)); g=Image.new("RGB",(306,c.height+18),"white"); g.paste(c,(0,17)); ImageDraw.Draw(g).text((2,1),"%d %s s%d %s c%d n%d"%(len(out),d[3:],p,w["text"][:14],w.get("c",0),w.get("n",0)),fill=(0,0,0),font=F); out.append(g); L2.append((d,p,w["text"],[round(w[k],1) for k in("x0","top","x1","bottom")]))
    C=7; n=0
    for bas in range(0,len(out),112):
        kol=[0]*C; yer=[]; G=out[bas:bas+112]
        for g in G: j=kol.index(min(kol)); yer.append((j*310,kol[j])); kol[j]+=g.height+3
        T=Image.new("RGB",(C*310,max(kol)),(90,90,90))
        for g,q in zip(G,yer): T.paste(g,q)
        T.save("%s%d.png"%(sys.argv[1],n)); print(n,T.size); n+=1
    json.dump(L2,open(sys.argv[1]+".json","w"),ensure_ascii=False)
