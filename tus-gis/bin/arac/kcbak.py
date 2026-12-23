# kalan altçizgi adaylarını toplu bas: kcbak.py <çıktı öneki>
import re,glob,os,sys
import pypdfium2
from PIL import Image,ImageDraw,ImageFont
S="/tmp/claude-0/s/737002142336/scratchpad/"; C=[]
GOR=set(eval(open(S+"kcgor.txt").read())) if os.path.exists(S+"kcgor.txt") else set()
for f in sorted(glob.glob(S+"kanit/*.kc.txt")):
    for l in open(f,encoding="utf-8"):
        m=re.match(r"(\S+) s(\d+) \[(-?\d+) (-?\d+) (-?\d+) (-?\d+)\] en (\d+) boy (\d+) w ([\d.]+) uzaklık (-?[\d.]+)h örtme ([\d.]+) (\S+)",l)
        if not m: continue
        d,p=m[1],int(m[2]); k=[int(v) for v in m.groups()[2:6]]; en,boy,u,o=int(m[7]),int(m[8]),float(m[10]),float(m[11])
        if en/max(1,boy)<3.2 or o<0.1 or not -0.45<=u<=1.9 or (d,p,tuple(k)) in GOR: continue
        C.append((d,p,k,u,o))
print(len(C)); print(" ".join("%d:%s" % (i, repr((c[0],c[1],tuple(c[2])))) for i,c in enumerate(C)), file=open(S+"kcb.txt","w")); F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",15); PD={}; T=[]
for i,(d,p,k,u,o) in enumerate(C):
    if (d,p) not in PD:
        pg=pypdfium2.PdfDocument("/home/user/a/tus-gis/slides/%s.pdf"%d)[p-1]; PD[(d,p)]=pg.render(scale=2).to_pil().convert("RGB")
    im=PD[(d,p)]; x0,y0,x1,y1=k; cx=(x0+x1)/2; w=max(120,(x1-x0)/2+30)
    c=im.crop((int(max(0,cx-w)*2),int(max(0,y0-45)*2),int(min(im.width/2,cx+w)*2),int(min(im.height/2,y1+30)*2)))
    r=440/c.width; c=c.resize((440,max(1,int(c.height*r)))); 
    if c.height>200: c=c.crop((0,0,440,200))
    t=Image.new("RGB",(440,c.height+20),"white"); t.paste(c,(0,20)); ImageDraw.Draw(t).text((3,1),"%d %s s%d u%.2f"%(i,d[3:],p,u),font=F,fill="black"); T.append(t)
W=5; say=0
while T:
    kol=[0]*W; M=Image.new("RGB",(W*446,1800),(90,90,90)); n=0
    for t in T:
        j=kol.index(min(kol))
        if kol[j]+t.height>1800: break
        M.paste(t,(j*446,kol[j])); kol[j]+=t.height+6; n+=1
    M.crop((0,0,W*446,max(kol))).save(sys.argv[1]+"%d.png"%say); print(say,n,max(kol)); T=T[n:]; say+=1
