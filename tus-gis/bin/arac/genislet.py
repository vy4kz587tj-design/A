# genislet.py <çıktı öneki> <liste.json>=<dışlanan sıra,...>... : eksiketiket kutularını kelimenin tamamına yatay genişletir, OCR ile doğrular, ekyaz.py girdisi + toplu görüntü üretir
import sys, os, json, re, difflib
sys.path.insert(0,"/home/user/a/tus-gis/bin"); sys.path.insert(1,"/tmp/claude-0/s/737002142336/scratchpad")
import slss, pypdfium2, numpy as np
from yanlisetiket import oku, nr
from PIL import Image, ImageDraw, ImageFont, ImageOps
import concurrent.futures as cf
def bir(a):
    d,p,(s,x0,y0,x1,y1)=a; pw,ph,_=slss.words(d)[p-1]; g=pypdfium2.PdfDocument(slss.ocr_kaynak(os.path.join(slss.SLIDES,d+".pdf")))[p-1]
    im=g.render(scale=300/72*pw/g.get_size()[0]).to_pil().convert("RGB"); z=im.width/pw; G=np.asarray(im.convert("L")).astype(np.int16); h=y1-y0
    t,b=int(y0*z),int(y1*z)+1; kut=G[t:b,int(x0*z):int(x1*z)+1]; zem=np.median(np.concatenate([G[max(0,t-3):t,int(x0*z):int(x1*z)+1].ravel(),kut[kut>np.percentile(kut,60)].ravel()])); 
    if np.percentile(kut,85)-np.median(kut)>np.median(kut)-np.percentile(kut,15): zem=np.percentile(kut,35)
    fark=np.abs(kut-zem); es=max(28,np.percentile(fark,97)*0.5); ink=(np.abs(G[t:b]-zem)>es).sum(axis=0)>=max(1,int(0.07*(b-t))); bos=max(2,int(0.24*h*z))
    def yuru(x,yon):
        son=x; k=x; say=0
        while 0<=k<ink.size and abs(k-x)<9*h*z:
            if ink[k]: son=k; say=0
            else:
                say+=1
                if say>bos: break
            k+=yon
        return son
    L,Rr=yuru(int(x0*z)+2,-1),yuru(int(x1*z)-2,1); nx0,nx1=min(x0,L/z-0.3),max(x1,(Rr+1)/z+0.3); ad=s; son=[x0,y0,x1,y1]
    if nx0<x0-0.15*h or nx1>x1+0.15*h:
        q=im.convert("L").crop((int((nx0-0.15*h)*z),int((y0-0.2*h)*z),int((nx1+0.15*h)*z)+1,int((y1+0.2*h)*z)+1)); r=max(1,48/max(1,q.height)); q=ImageOps.expand(q.resize((max(8,int(q.width*r)),max(8,int(q.height*r))),Image.LANCZOS),16,255)
        o=max((oku(q,7),oku(q,8)),key=lambda t:(difflib.SequenceMatcher(None,nr(t),nr(s)).find_longest_match(0,len(nr(t)),0,len(nr(s))).size if nr(t) else 0,len(nr(t)))); m=difflib.SequenceMatcher(None,nr(o),nr(s)).find_longest_match(0,len(nr(o)),0,len(nr(s))).size if nr(o) else 0
        if m>=0.55*len(nr(s)) and len(nr(o))>=len(nr(s)): ad=" ".join(o.split()); son=[nx0,y0,nx1,y1]
    k=im.crop((int((son[0]-30)*z),int((y0-10)*z),int((son[2]+30)*z),int((y1+10)*z))); D=ImageDraw.Draw(k); ox,oy=(son[0]-30)*z,(y0-10)*z
    D.rectangle([x0*z-ox,y0*z-oy,x1*z-ox,y1*z-oy],outline=(0,120,255),width=2); D.rectangle([son[0]*z-ox-2,y0*z-oy-2,son[2]*z-ox+2,y1*z-oy+2],outline=(255,0,0),width=2); k.thumbnail((300,130)); return d,p,[ad]+[round(v,1) for v in son],k
if __name__=="__main__":
    L=[]
    for a in sys.argv[2:]:
        f,_,dis=a.partition("="); dis=set(int(v) for v in dis.split(",") if v); L+=[x for i,x in enumerate(json.load(open(f))) if i not in dis]
    F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13)
    with cf.ProcessPoolExecutor(4) as ex: R=list(ex.map(bir,L,chunksize=4))
    json.dump([(d,p,e) for d,p,e,k in R],open(sys.argv[1]+".json","w"),ensure_ascii=False); C=7; kol=[0]*C; yer=[]; out=[]
    for i,(d,p,e,k) in enumerate(R): g=Image.new("RGB",(306,k.height+18),"white"); g.paste(k,(0,17)); ImageDraw.Draw(g).text((2,1),"%d %s s%d %s"%(i,d[3:],p,e[0][:22]),fill=(0,0,0),font=F); out.append(g)
    for g in out: j=kol.index(min(kol)); yer.append((j*310,kol[j])); kol[j]+=g.height+3
    T=Image.new("RGB",(C*310,max(kol)),(90,90,90))
    for g,q in zip(out,yer): T.paste(g,q)
    T.save(sys.argv[1]+".png"); print(len(R),T.size)
