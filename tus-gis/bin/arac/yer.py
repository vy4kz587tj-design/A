# yer.py <deste> <slayt,...>: slaydın tahta PDF'indeki yeri (1800 genişlik önizleme koordinatı) → kes.py'ye verilecek kutu; ikinci bağımsız değişken yoksa hepsi
import sys
sys.path.insert(0,"/home/user/a/tus-gis/bin")
import proto,tahta,pikepdf
d=sys.argv[1]; ders,konu=proto.DECKS[d]; sl=list(proto.slaytlar(d)); K=pikepdf.open(f"/home/user/a/tus-gis/out/{ders} - {konu}.pdf"); kutu=[[float(v) for v in p.mediabox] for p in K.pages]
W,H,_,og=tahta.yerlesim([(k[2]-k[0],k[3]-k[1]) for k in kutu],len(sl)); o=1800/W
for n in [int(x) for x in sys.argv[2].split(",")]:
    g=[g for g in og if g[0]=="S" and sl[g[1]]==n][0]; print(" ".join("%.1f"%(v*o) for v in (g[2],g[3],g[2]+g[4],g[3]+g[5])))
