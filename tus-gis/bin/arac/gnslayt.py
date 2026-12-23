# gnslayt.py <deste> <slayt,...> <çıktı.png> [genişlik] [sütun]: .goodnotes içindeki slayt parçalarını çizer (pdfium)
import sys, io, zipfile
sys.path.insert(0,"/home/user/a/tus-gis/bin")
import proto,tahta,pikepdf,pypdfium2
from PIL import Image
d=sys.argv[1]; L=[int(x) for x in sys.argv[2].split(",")]; W=int(sys.argv[4]) if len(sys.argv)>4 else 800; C=int(sys.argv[5]) if len(sys.argv)>5 else 2; ders,konu=proto.DECKS[d]; sl=list(proto.slaytlar(d)); o="/home/user/a/tus-gis/out/"
K=pikepdf.open(f"{o}{ders} - {konu}.pdf"); kutu=[[float(v) for v in p.mediabox] for p in K.pages]; _,_,_,og=tahta.yerlesim([(k[2]-k[0],k[3]-k[1]) for k in kutu],len(sl))
z=zipfile.ZipFile(f"{o}BEYAZ TAHTA - {konu}.goodnotes"); E=[i for i in z.infolist() if i.filename.startswith("attachments/")][2:]; sira=sorted(og,key=lambda g:"QKSY".index(g[0])); r={}
for g,i in zip(sira,E):
    if g[0]=="S" and sl[g[1]] in L: p=pypdfium2.PdfDocument(z.read(i))[0]; r[sl[g[1]]]=p.render(scale=W/p.get_size()[0]).to_pil().convert("RGB")
R=[r[n] for n in L]; rows=[R[i:i+C] for i in range(0,len(R),C)]; T=Image.new("RGB",(C*(W+8),sum(max(x.height for x in q)+8 for q in rows)),(90,90,90)); y=0
for q in rows:
    for j,im in enumerate(q): T.paste(im,(j*(W+8),y))
    y+=max(x.height for x in q)+8
T.save(sys.argv[3]); print(T.size)
