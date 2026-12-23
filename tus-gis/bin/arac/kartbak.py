"""tahtadaki kart ve checklist sayfaları .goodnotes ekinden: python3 -I kartbak.py <deste> <çıktı.png> [genişlik] [sütun] [kaç]"""
import sys,zipfile; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import proto,tahta,gntahta,pikepdf,pypdfium2
from PIL import Image
d,c=sys.argv[1:3]; W=int(sys.argv[3]) if len(sys.argv)>3 else 640; S=int(sys.argv[4]) if len(sys.argv)>4 else 5; N=int(sys.argv[5]) if len(sys.argv)>5 else 99; ders,konu=proto.DECKS[d]; n=len(list(proto.slaytlar(d))); o="/home/user/a/tus-gis/out/"
K=pikepdf.open(f"{o}{ders} - {konu}.pdf"); kutu=[[float(v) for v in p.mediabox] for p in K.pages]; og=tahta.yerlesim([(k[2]-k[0],k[3]-k[1]) for k in kutu],n)[3]
z=zipfile.ZipFile(f"{o}BEYAZ TAHTA - {konu}.goodnotes"); E=[i for i in z.infolist() if i.filename.startswith("attachments/")]; r=[]
for g,i in zip(gntahta.ekler(d,og),E):
    if g[0]=="K" and len(r)<N: p=pypdfium2.PdfDocument(z.read(i))[0]; r.append(p.render(scale=W/p.get_size()[0]).to_pil().convert("RGB"))
h=max(x.height for x in r)+6; T=Image.new("RGB",(S*(W+6),-(-len(r)//S)*h),(90,90,90))
for k,x in enumerate(r): T.paste(x,(k%S*(W+6),k//S*h))
T.save(c); print(d,len(r),T.size)
