# eksiketiket.py <çıktı öneki> <deste>...: etiketlerinin çoğu sarı olan şekillerde sarısız kalan basılı kelimeler → ekyaz.py girdisi + toplu görüntü
import sys, os, json, re, subprocess, tempfile, concurrent.futures as cf
sys.path.insert(0,"/home/user/a/tus-gis/bin"); sys.path.insert(1,"/tmp/claude-0/s/737002142336/scratchpad")
import slss, vektor as V, pypdfium2
from yanlisetiket import bak
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
RED=re.compile(r"www|https?:|\.(com|org|net|gov)|copyr|©|companies|permission|reserved|reproduc|publish|display|saunders|elsevier|kluwer|lippincott|mcgraw|hill|figure|yükleniyor",re.I)
KISA=re.compile(r"^[\(\[]?[A-Za-zİÇÖŞÜαβγμΠ]{1,2}\d{0,2}[+\-–*]{0,2}[\)\].,:]?$")
def sayfa(a):
    d,p,t,pt=a; pw,ph,_=slss.words(d)[p-1]; g=pypdfium2.PdfDocument(slss.ocr_kaynak(os.path.join(slss.SLIDES,d+".pdf")))[p-1]; out=[]
    im0=g.render(scale=300/72*pw/g.get_size()[0]).to_pil().convert("RGB"); z=im0.width/pw; im=im0.convert("L"); D=ImageDraw.Draw(im); bg=lambda b: 255
    for b in t["kut"]: D.rectangle([(b[0]-1)*z,(b[1]-1)*z,(b[2]+1)*z,(b[3]+2.5)*z],fill=255)
    for w in pt: D.rectangle([(w["x0"]-1)*z,(w["top"]-0.5)*z,(w["x1"]+1)*z,(w["bottom"]+0.5)*z],fill=255)
    duz=im.filter(ImageFilter.UnsharpMask(2,150,0)); yer=ImageChops.subtract(im.filter(ImageFilter.BoxBlur(25)),im).point(lambda v:0 if v>28 else 255); kel=[]
    for q,k in (((duz,1.0),(duz,0.66),(yer,0.8)) if os.environ.get("TUR","1")=="1" else ((duz,1.6),(yer,1.5),(duz,2.2)) if os.environ.get("TUR")=="2" else ((duz,1.0),(duz,1.8),(yer,1.3))):
        r=q if k==1 else q.resize((int(q.width*k),int(q.height*k)),Image.LANCZOS)
        with tempfile.TemporaryDirectory() as td:
            r.save(td+"/p.png")
            try: tsv=subprocess.run(["tesseract",td+"/p.png","-","-l","tur","--psm","11","tsv"],capture_output=True,text=True,timeout=100,env=dict(os.environ,OMP_THREAD_LIMIT="1")).stdout
            except subprocess.TimeoutExpired: continue
        for ln in tsv.splitlines()[1:]:
            c=ln.split("\t")
            if len(c)<12 or not c[11].strip() or float(c[10])<(55 if os.environ.get("TUR","1")=="1" else 42): continue
            x,y,w,h=(int(v)/z/k for v in c[6:10]); s=c[11].strip()
            if os.environ.get("TUR")=="3":
                if not KISA.match(s) or not 4.2<h<45 or not 0.25<w/h/len(s)<1.5: continue
            elif sum(ch.isalpha() for ch in s)<3 or not slss.SESLI.search(s) or RED.search(s) or not 4.2<h<45 or not 0.25<w/h/len(s)<1.1: continue
            if any(min(v[3],x+w)>max(v[1],x) and min(v[4],y+h)>max(v[2],y) for v in kel): continue
            kel.append([s,x,y,x+w,y+h,float(c[10])])
    for s,x0,y0,x1,y1,c in kel:
        h=y1-y0; q=im0.convert("L").crop((int((x0-0.15*h)*z),int((y0-0.2*h)*z),int((x1+0.15*h)*z)+1,int((y1+0.2*h)*z)+1)); r=max(1,48/max(1,q.height)); q=q.resize((max(8,int(q.width*r)),max(8,int(q.height*r))),Image.LANCZOS)
        if bak((q,s))<0.6: continue
        k=im0.crop((int((x0-40)*z),int((y0-12)*z),int((x1+40)*z),int((y1+12)*z))); ImageDraw.Draw(k).rectangle([40*z,12*z,k.width-40*z,k.height-12*z],outline=(255,0,0),width=2); k.thumbnail((300,140)); out.append((d,p,[s,round(x0,1),round(y0,1),round(x1,1),round(y1,1)],c,k))
    return out
if __name__=="__main__":
    F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13); hep=[]
    for d in sys.argv[2:]:
        W=slss.words(d); R=slss.resim_yazi(d); K=slss.katman(os.path.join(slss.SLIDES,d+".pdf")); T=V.isaretler(d,[p for p in R if R[p]]) if R else {}; is_=[]
        kp=V._kapali(d)
        for p,L in sorted(R.items()):
            t=T.get(p)
            if not t or p in V.EL_YAZISI.get(d,()) or not any(not b[4] for b in t["kut"]) or str(p) in kp: continue
            is_.append((d,p,t,K[p-1][2] or W[p-1][2] if p not in slss.ocr_sayfa(d) else K[p-1][2]))
        with cf.ProcessPoolExecutor(3) as ex: r=[x for y in ex.map(sayfa,is_) for x in y]
        print(d,"sayfa",len(is_),"eksik",len(r),flush=True); hep+=r
    Y={}; out=[]
    for i,(d,p,e,c,k) in enumerate(hep):
        Y.setdefault(d,{}).setdefault(str(p),{}).setdefault("ekle",[]).append(e); g=Image.new("RGB",(306,k.height+18),"white"); g.paste(k,(0,17)); ImageDraw.Draw(g).text((2,1),"%d %s s%d %s"%(i,d[3:],p,e[0][:20]),fill=(0,0,0),font=F); out.append(g)
    json.dump([(d,p,e) for d,p,e,c,k in hep],open(sys.argv[1]+"liste.json","w"),ensure_ascii=False); C=7; n=0
    for bas in range(0,len(out),119):
        kol=[0]*C; yer=[]; G=out[bas:bas+119]
        for g in G: j=kol.index(min(kol)); yer.append((j*310,kol[j])); kol[j]+=g.height+3
        T=Image.new("RGB",(C*310,max(kol)),(90,90,90))
        for g,q in zip(G,yer): T.paste(g,q)
        T.save("%s%d.png"%(sys.argv[1],n)); print(n,T.size); n+=1
