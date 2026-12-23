# hlduz tablosundaki soruların kesitlerini toplu basar: kesbak.py <çıktı öneki> [deste süzgeci]
import sys, os, re
sys.path.insert(0,"/home/user/a/tus-gis/bin"); os.chdir("/home/user/a/tus-gis")
import slss, soru
from PIL import Image, ImageDraw, ImageFont
exec(open("/tmp/claude-0/s/737002142336/scratchpad/hlduz.py",encoding="utf-8").read().split("kuru=")[0])
F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",15); H=[]; on={}
def is_(a):
    d,k=a
    for q in soru.oku(d)[0]:
        if q["stem"].startswith(k):
            p,fr,rows,lh,pw,ph=slss.yer_satir(d,int(q["p"]),q["hl"],q["o"][q["_d"]],q["stem"])
            import pypdfium2; P=pypdfium2.PdfDocument("slides/%s.pdf"%d)[p-1]; k=1100/P.get_size()[0]; im=P.render(scale=k).to_pil().convert("RGB")
            if fr:
                ImageDraw.Draw(im).rectangle([v*k for v in fr],outline=(220,0,0),width=4); m=14*k; im=im.crop((max(0,int(fr[0]*k-m)),max(0,int(fr[1]*k-m)),min(im.width,int(fr[2]*k+m)),min(im.height,int(fr[3]*k+m))))
            return d,q["stem"],q["o"][q["_d"]],im
    return d,k,"?",None
import concurrent.futures as cf
L=[(d,k) for d,k,_ in T if len(sys.argv)<3 or re.search(sys.argv[2],d)]
with cf.ProcessPoolExecutor(3) as ex: R=list(ex.map(is_,L))
W=560; K=[]
for d,st,an,r in R:
    im=r if r else Image.new("RGB",(W,60),(200,0,0)); h=int(im.height*W/im.width); c0=min(1.0,W/im.width)
    if h>330: im=im.resize((int(im.width*330/im.height),330)); 
    else: im=im.resize((int(im.width*c0),int(im.height*c0)))
    c=Image.new("RGB",(W,im.height+42),(255,255,255)); c.paste(im,(0,42)); g=ImageDraw.Draw(c); g.text((3,2),(d[3:]+" "+st)[:66],fill=(0,0,0),font=F); g.text((3,21),"→ "+an[:64],fill=(180,0,0),font=F); K.append(c)
sut=4; col=[[] for _ in range(sut)]; hh=[0]*sut; n=0; sayfa=0
def bas():
    global col,hh,sayfa
    if not max(hh): return
    M=Image.new("RGB",(sut*(W+8),max(hh)),(90,90,90))
    for j,c in enumerate(col):
        y=0
        for x in c: M.paste(x,(j*(W+8),y)); y+=x.height+8
    M.save("%s%d.png"%(sys.argv[1],sayfa)); print(M.size); sayfa+=1; col=[[] for _ in range(sut)]; hh=[0]*sut
for c in K:
    j=hh.index(min(hh))
    if hh[j]+c.height>1650: bas(); j=0
    col[j].append(c); hh[j]+=c.height+8
bas()
