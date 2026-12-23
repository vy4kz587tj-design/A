"""kartlarda ve KODLA satırlarında el yazısı fontunun taşımadığı harfler: python3 -I eksikharf.py <deste>..."""
import sys,collections; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import spot
from reportlab.pdfbase import pdfmetrics
G=pdfmetrics.getFont("EL").face.charToGlyph; T=collections.Counter()
for d in sys.argv[1:]:
    try: K=spot.kartlar(d)
    except Exception as e: print(d,"kart yok",e); K=[]
    s=repr(K)+repr(spot.kodlar(d)); e=collections.Counter(c for c in s if ord(c)>126 and ord(c) not in G and c not in "\u200b"); T+=e
    if e: print(d,dict(e))
print("toplam",dict(T))
