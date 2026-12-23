"""üretmeden: kitap sayfaları + kartlar + checklist çizilir; yazı tipinde olmayan harfler ve sayfa/sütun dışına taşan yazılar yazılır: python3 -I harftara.py <deste>..."""
import sys,os,tempfile; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import vektor,klasik,spot,checklist,tus,contextlib,io
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
class Bitti(Exception): pass
def gom(yol,*a,**k): os.path.exists(yol) and os.remove(yol); raise Bitti
vektor.gom=gom; T=[]; _ds=canvas.Canvas.drawString; TUR=[""]
def ds(self,x,y,t,*a,**k):
    X,Y=self.absolutePosition(x,y); X2=X+abs(self.absolutePosition(x+pdfmetrics.stringWidth(t,self._fontname,self._fontsize),y)[0]-X); W,H=self._pagesize; sag=W-4
    if TUR[0]=="kart" and self._fontname in("EL","ELB","DJB"): sag=34+(W-68-14)/2-2 if X<34+(W-68-14)/2 else W-34-2
    if t.strip() and (X<3 or X2>sag or Y<8 or Y+self._fontsize*0.7>H): T.append((TUR[0],self.getPageNumber(),t[:40],round(X2-sag),round(Y)))
    return _ds(self,x,y,t,*a,**k)
canvas.Canvas.drawString=ds
for d in sys.argv[1:]:
    tus.EKSIK.clear(); T.clear()
    with contextlib.redirect_stdout(io.StringIO()), tempfile.TemporaryDirectory() as t:
        TUR[0]="kitap"
        try: klasik.build(d)
        except Bitti: pass
        TUR[0]="kart"; spot.kur(d,os.path.join(t,"s.pdf")); TUR[0]="liste"; checklist.kur(d,os.path.join(t,"c.pdf"))
    print("BAK" if tus.EKSIK or T else "temiz",d,"harf",dict(tus.EKSIK),"taşan",len(T),T[:6],flush=True)
