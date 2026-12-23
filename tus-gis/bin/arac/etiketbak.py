# etiketbak.py <çıktı.png> <ekyaz girdisi.json>...: eklenen/silinen etiketlerin çevresini güncel kodla basıp toplu görüntüler
import sys, io, os, json
sys.path.insert(0,"/home/user/a/tus-gis/bin")
import vektor as V, slss, pikepdf, pypdfium2, concurrent.futures as cf
from PIL import Image, ImageDraw, ImageFont
def deste(a):
    d,S=a; L=sorted(map(int,S)); out=[]; slss.resim_yazi(d); src,kl=V._kaynak(d); D=pikepdf.new()
    for p in L:
        r=V.isaret(d,p); (V.pisir((d,p,r)) if r else None); ic,ky,pw,ph,_=V.slayt_kur(D,src,kl,d,p,r); q=D.add_blank_page(page_size=(pw,ph)); q.obj["/Contents"]=D.make_stream(ic); q.obj["/Resources"]=ky
    b=io.BytesIO(); D.save(b); P=pypdfium2.PdfDocument(b.getvalue())
    for i,p in enumerate(L):
        W=slss.words(d)[p-1][0]; k=2200/P[i].get_size()[0]; im=P[i].render(scale=k).to_pil().convert("RGB"); z=im.width/W; B=[]
        for x in S[str(p)]: 
            b_=[x[-4]-55,x[-3]-22,x[-2]+55,x[-1]+22]
            for c in B:
                if min(c[2],b_[2])>max(c[0],b_[0]) and min(c[3],b_[3])>max(c[1],b_[1]): c[0]=min(c[0],b_[0]); c[1]=min(c[1],b_[1]); c[2]=max(c[2],b_[2]); c[3]=max(c[3],b_[3]); break
            else: B.append(b_)
        for c in B: q=im.crop(tuple(int(max(0,v)*z) for v in c)); q.thumbnail((400,300)); out.append((d,p,q))
    return out
if __name__=="__main__":
    Y={}
    for f in sys.argv[2:]:
        for d,v in json.load(open(f)).items():
            for p,e in v.items(): Y.setdefault(d,{}).setdefault(p,[]).extend(e.get("ekle",[])+e.get("sil",[]))
    with cf.ProcessPoolExecutor(4) as ex: R=[x for y in ex.map(deste,sorted(Y.items(),key=lambda t:-len(t[1]))) for x in y]
    F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13); C=5; kol=[0]*C; yer=[]; out=[]
    for d,p,q in sorted(R,key=lambda t:(t[0],t[1])): g=Image.new("RGB",(404,q.height+17),"white"); g.paste(q,(0,16)); ImageDraw.Draw(g).text((2,1),"%s s%d"%(d[3:],p),fill=(0,0,0),font=F); out.append(g)
    n=0
    while out:
        kol=[0]*C; yer=[]; G=[]
        while out:
            j=kol.index(min(kol))
            if kol[j]+out[0].height>2150: break
            yer.append((j*408,kol[j])); kol[j]+=out[0].height+3; G.append(out.pop(0))
        T=Image.new("RGB",(C*408,max(kol)),(90,90,90))
        for g,q in zip(G,yer): T.paste(g,q)
        T.save(sys.argv[1].replace(".png","%d.png"%n)); print(n,T.size,len(G)); n+=1
