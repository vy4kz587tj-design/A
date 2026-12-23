"""Hematopoez 24. slayt (ekran görüntüsü tablo): eski altçizgiler harfleri örtüyordu; yazı aynı tipte (Arial ölçülü), aynı yerde vektör olarak yeniden dizilir.
Çıktı: slides/ek/hemato24.pdf; fosforsil.YENI bu sayfayı yerine koyar. python3 -I tablo24.py [--bak]"""
import sys,io,numpy as np,pikepdf
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
KOK="/home/user/a/tus-gis/"; LB="/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf"
B=[("Hematopoetik büyüme faktörü",36,27),("Hedef hücreler",761,27),("Kaynak",1419,27)]
L=[("Eritropoietin (EPO)",3,172),("Eritrosit hücre hattı",600,172),("Renal korteksin jukstatubuler",1199,172),("intersitisyel hücreleri",1199,214),
("Granülosit koloni sitimüle edici faktör",3,284),("(G-CSF)",3,326),("Nötrofiller",600,284),("Endotel hücreleri, Fibroblastlar, Tüm",1199,284),("organlardaki makrofajlar",1199,326),
("Granülosit-makrofaj koloni sitimüle",3,432),("edici faktör (GM-CSF)",3,474),("Nötrofil, Eozinofil, Bazofil, Monosit,",600,432),("Dendritik hücreler",600,474),("Endotel  hücreleri, T hücreler,",1199,432),("Fibroblastlar ve Monositler",1199,474),
("Trombopoetin (TPO)",3,580),("Megakaryosit projenitörleri ve",600,580),("Hematopoetik kök hücreler",600,621),("Karaciğer (%50), Böbrek ve iskelet",1199,580),("kası",1199,621),
("Kök hücre faktörü (SCF ya da c-kit",3,692),("ligand)",3,734),("Bazofiller, Mast hücreleri, Primordial",600,692),("germ hücreleri, Hematopoetik kök",600,734),("hücreler(IL-3  ve diğer sitokinlerin",600,776),("varlığında)",600,817),("Endotel hücreleri, Fibroblastlar, İlik",1199,692),("stromal hücreleri",1199,734),
("Flt3 ligand (fms-benzeri tirozin kinaz;",3,926),("yapısal ilişkili SCF ve M-CSF)",3,967),("Hematopoetik kök hücreler",600,926),("T hücreler ve İlik stromal hücreleri",1199,926)]
pdf=pikepdf.open(KOK+"slides/_yedek/k1_hi_hemato.pdf"); pg=pdf.pages[23]; im=pikepdf.PdfImage([x for x in pg.obj["/Resources"]["/XObject"].values()][0]).as_pil_image().convert("RGB"); A=np.asarray(im).astype(np.int16); H,W=A.shape[:2]
koyu=(A.max(axis=2)<110).astype(np.float32); ak=(A.min(axis=2)>200).astype(np.float32)
def oturt(yz,x,y,M,ad):      # boyut ve kayma: çizilen harflerin özgün harflerle örtüşmesi en çok olan
    en=None
    for s in np.arange(33.5,36.6,0.25):
        f=ImageFont.truetype(LB%ad,float(s)); w=int(f.getlength(yz))+8; k=Image.new("L",(w,50)); ImageDraw.Draw(k).text((2,38),yz,font=f,fill=255,anchor="ls"); K=np.asarray(k,np.float32)/255; K=K-0.35*(K==0)*0
        for dx in range(-6,7):
            for dy in range(-4,5):
                X0,Y0=x+dx-2,y+dy-38; ky,kx=max(0,-Y0),max(0,-X0); P=M[max(0,Y0):Y0+50,max(0,X0):X0+w]; Q=K[ky:ky+P.shape[0],kx:kx+P.shape[1]]
                p=float((P*Q).sum()-0.5*((1-P)*Q).sum())
                if en is None or p>en[0]: en=(p,s,x+dx,y+dy,float((P*Q).sum()/max(1,Q.sum())))
    return en
R=[(t,"Bold",(1,1,1),oturt(t,x,y,ak,"Bold")) for t,x,y in B]+[(t,"Regular",(0,0,0),oturt(t,x,y,koyu,"Regular")) for t,x,y in L]
for t,ad,_,e in R: print("%-42s boy %.2f x %d y %d örtüşme %.2f"%(t,e[1],e[2],e[3],e[4]))
sb=float(np.median([e[1] for _,ad,_,e in R if ad=="Regular"])); hb=float(np.median([e[1] for _,ad,_,e in R if ad=="Bold"])); print("ortanca",sb,hb)
D=ImageDraw.Draw(im); Y=[(0,124),(135,239),(245,387),(393,535),(541,647),(653,880),(886,999)]; X=[(0,580),(586,1178),(1184,1766)]
for a,b in Y:
    for c,d in X: P=A[a:b,c:d].reshape(-1,3); P=P[P.min(axis=1)>150] if a else P; D.rectangle([c,a,d,b],fill=tuple(int(v) for v in np.median(P,axis=0)))
for ad in ("Bold","Regular"): pdfmetrics.registerFont(TTFont("L"+ad,LB%ad))
PW,PH=454.9091,257.4471; k=PW/W; c=canvas.Canvas(KOK+"slides/ek/hemato24.pdf",pagesize=(PW,PH)); b=io.BytesIO(); im.save(b,"PNG"); c.drawImage(ImageReader(b),0,0,PW,PH)
sut=[float(np.median([e[2] for _,ad,_,e in R if ad=="Regular" and a<=e[2]<b])) for a,b in ((0,300),(300,900),(900,1700))]
for t,ad,r,e in R: e=(e[0],e[1],e[2] if ad=="Bold" else min(sut,key=lambda v:abs(v-e[2])),e[3]); c.setFillColorRGB(*r); c.setFont("L"+ad,(hb if ad=="Bold" else sb)*k); c.drawString(e[2]*k,PH-e[3]*k,t)
c.save()
