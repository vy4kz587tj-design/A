# gnsoru.py <deste> <kitap sayfası> <çıktı.png> [genişlik]: aynı soru sayfasını kitap PDF'inden ve .goodnotes ekinden yan yana çizer
import sys, io, zipfile
sys.path.insert(0,"/home/user/a/tus-gis/bin")
import proto,tahta,pikepdf,pypdfium2
from PIL import Image
d,pg=sys.argv[1],int(sys.argv[2]); W=int(sys.argv[4]) if len(sys.argv)>4 else 900; ders,konu=proto.DECKS[d]; n=len(list(proto.slaytlar(d))); o="/home/user/a/tus-gis/out/"
K=pikepdf.open(f"{o}{ders} - {konu}.pdf"); kutu=[[float(v) for v in p.mediabox] for p in K.pages]; _,_,_,og=tahta.yerlesim([(k[2]-k[0],k[3]-k[1]) for k in kutu],n)
z=zipfile.ZipFile(f"{o}BEYAZ TAHTA - {konu}.goodnotes"); E=[i for i in z.infolist() if i.filename.startswith("attachments/")][2:]; sira=sorted(og,key=lambda g:"QKSY".index(g[0])); r=[]
p=pypdfium2.PdfDocument(f"{o}{ders} - {konu}.pdf")[pg-1]; r.append(p.render(scale=W/p.get_size()[0]).to_pil())
for g,i in zip(sira,E):
    if g[0]!="S" and g[1]==pg-1: p=pypdfium2.PdfDocument(z.read(i))[0]; r.append(p.render(scale=W/p.get_size()[0]).to_pil()); print(g[0],i.filename)
T=Image.new("RGB",(sum(x.width+8 for x in r),max(x.height for x in r)),(90,90,90)); x=0
for im in r: T.paste(im.convert("RGB"),(x,0)); x+=im.width+8
T.save(sys.argv[3]); print(T.size)
