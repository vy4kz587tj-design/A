# slaytbas.py <deste> <sayfa,...> <çıktı.png> [genişlik] [sütun]: seçili slaytları güncel kodla fosforlayıp basar (tahta üretmeden)
import sys, io, os
sys.path.insert(0,"/home/user/a/tus-gis/bin")
import vektor as V, slss, pikepdf, pypdfium2, concurrent.futures as cf
from PIL import Image
def is_(a): d,p=a; r=V.isaret(d,p); (V.pisir((d,p,r)) if r else None); return p,r
if __name__=="__main__":
    d=sys.argv[1]; L=[int(x) for x in sys.argv[2].split(",")]; W=int(sys.argv[4]) if len(sys.argv)>4 else 900; C=int(sys.argv[5]) if len(sys.argv)>5 else 2; slss.words(d); slss.resim_yazi(d)
    with cf.ProcessPoolExecutor(3) as ex: R=dict(ex.map(is_,[(d,p) for p in L]))
    src,kl=V._kaynak(d); D=pikepdf.new()
    for p in L:
        ic,ky,pw,ph,_=V.slayt_kur(D,src,kl,d,p,R[p]); q=D.add_blank_page(page_size=(pw,ph)); q.obj["/Contents"]=D.make_stream(ic); q.obj["/Resources"]=ky
    b=io.BytesIO(); D.save(b); P=pypdfium2.PdfDocument(b.getvalue()); I=[P[i].render(scale=W/P[i].get_size()[0]).to_pil().convert("RGB") for i in range(len(L))]
    rows=[I[i:i+C] for i in range(0,len(I),C)]; T=Image.new("RGB",(C*(W+8),sum(max(x.height for x in r)+8 for r in rows)),(90,90,90)); y=0
    for r in rows:
        for j,im in enumerate(r): T.paste(im,(j*(W+8),y))
        y+=max(x.height for x in r)+8
    T.save(sys.argv[3]); print(T.size)
