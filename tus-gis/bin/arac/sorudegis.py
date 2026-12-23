"""soru bloğu değiştirme: degis(deste, kökten parça, yeni blok) ve kart metni: kart(deste, eski, yeni)"""
def _yol(d): return "/home/user/a/tus-gis/qb/soru/%s.txt"%d
def degis(d,k,yeni):
    s=open(_yol(d),encoding="utf-8").read(); B=s.split("\n\n"); i=[n for n,b in enumerate(B) if k in b and not b.lstrip().startswith(("@","#"))]; assert len(i)==1,(k,i)
    B[i[0]]=yeni.strip("\n") if yeni else None; s2="\n\n".join(b for b in B if b is not None); open(_yol(d),"w",encoding="utf-8").write(s2 if s2.endswith("\n") else s2+"\n")
def kart(d,a,b):
    s=open(_yol(d),encoding="utf-8").read(); assert s.count(a)==1,(a,s.count(a)); open(_yol(d),"w",encoding="utf-8").write(s.replace(a,b))
