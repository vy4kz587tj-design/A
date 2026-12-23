# kayipbak.py <deste> <slayt,...> <çıktı.png> [genişlik]: özgün | temizlenmiş | teslim edilen; kaybolan blok ve kelimeler kırmızı kutuda
import sys, os, tempfile
sys.path.insert(0,"/home/user/a/tus-gis/bin")
import okunur as O, proto, slss, tahta, pikepdf
from PIL import Image, ImageDraw
d=sys.argv[1]; L=[int(x) for x in sys.argv[2].split(",")]; W=int(sys.argv[4]) if len(sys.argv)>4 else 640
ders,konu=proto.DECKS[d]; sl=list(proto.slaytlar(d)); n=len(sl); R=slss.ROOT
with tempfile.TemporaryDirectory() as t:
    kutu=[[float(v) for v in p.mediabox] for p in pikepdf.open(f"{R}/out/{ders} - {konu}.pdf").pages]; S=[g for g in tahta.yerlesim([(k[2]-k[0],k[3]-k[1]) for k in kutu],n)[3] if g[0]=="S"]; rows=[]
    ham=os.path.join(slss.SLIDES,d+".pdf"); oz=os.path.join(slss.SLIDES,"_yedek",d+".pdf"); oz=oz if os.path.exists(oz) else ham
    for p in L:
        g=[g for g in S if sl[g[1]]==p][0]; r=O._satir(f"{R}/out/BEYAZ TAHTA - {konu}.pdf",[g],[slss.words(d)[p-1][0]],t)[g[1]]; o=O._bas(oz,p,p,t,"o%d"%p)[p]; h=O._bas(slss.ocr_kaynak(ham),p,p,t,"h%d"%p)[p]
        _,kay,yok=O._kayip((d,p,o,h,r)); im=[Image.open(f).convert("RGB") for f in (o,h,r)]; k=im[1].width/slss.words(d)[p-1][0]; im=[x.resize(im[1].size) for x in im]
        for x in im[1:]:
            D=ImageDraw.Draw(x)
            for a,b in yok: D.rectangle([a*k,b*k,a*k+20,b*k+20],outline=(255,0,0),width=3)
            for q in kay: D.rectangle([q[2][0]*k-6,q[2][1]*k-6,q[2][0]*k+90,q[2][1]*k+40],outline=(255,0,255),width=4)
        rows.append([x.resize((W,round(W*x.height/x.width))) for x in im]); print(p,len(kay),len(yok))
    T=Image.new("RGB",(3*(W+6),sum(r[0].height+6 for r in rows)),(90,90,90)); y=0
    for r in rows:
        for j,x in enumerate(r): T.paste(x,(j*(W+6),y))
        y+=r[0].height+6
    T.save(sys.argv[3]); print(T.size)
