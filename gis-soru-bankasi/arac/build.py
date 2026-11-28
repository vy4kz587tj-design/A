# -*- coding: utf-8 -*-
import os, re, sys, unicodedata
import pdfplumber
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rcanvas
import bookstyle as BS

DJ="/usr/share/fonts/truetype/dejavu/"
LB="/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("DJ",  LB+"LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("DJB", LB+"LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DJI", LB+"LiberationSans-Italic.ttf"))
pdfmetrics.registerFont(TTFont("DJBI",LB+"LiberationSans-BoldItalic.ttf"))
pdfmetrics.registerFont(TTFont("DJV", DJ+"DejaVuSans.ttf"))

DPI=200
STOP=set("ve ile bir bu da de için olan olarak hangisi hangileri aşağıdakilerden değildir yoktur doğru yanlış nedir ne gibi en çok az var yok vardır".split())

def norm(s):
    s=s.lower()
    tr={'ı':'i','İ':'i','ş':'s','ğ':'g','ü':'u','ö':'o','ç':'c','â':'a','î':'i','û':'u'}
    s="".join(tr.get(c,c) for c in s)
    s=unicodedata.normalize("NFKD",s)
    s="".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9 ]"," ",s)

def toks(s):
    return set(w for w in norm(s).split() if len(w)>3 and w not in STOP)

BULLETS = "•▪▫■□●○‣⁃➢➤§�→⟶*-–—"
def clean_line(t):
    t = " ".join(t.split())
    t = t.lstrip(BULLETS + " ")
    t = "".join(ch for ch in t if ch.isprintable())
    return t.strip()

BULLET_SET=set(["•","*","➢","▪","■","◦","","","-","–","—","o","➔","►","✓","→"])
UNITS=set("saniye saniyede sn sn. dk dk. dakika dakikalık saat saatlik gün cm cm/dk ml ml’lik lt lt’ye litre litrelik mmhg kez hz %".split())
AUX=set("olur eder gelir açar oynar vardır yoktur sürer edilir olmuş açabilir olabilir edebilir gelebilir açmaktadır olmaktadır gerekir sağlar".split())
STOPW=set("ve ile için gibi kadar olarak ise sonra önce de da ki veya ya hem".split())
DET=set("bu bunlar her bir şu o".split())
SKIPLEAD=set("böylece dolayısıyla bundan dolayı ayrıca daha sonra ilk önce normal olarak özellikle ancak yani".split())
GEN=("nın","nin","nun","nün","ın","in","un","ün","ların","lerin")
CASE_RE=re.compile(r"(ı|i|u|ü|a|e|ya|ye|na|ne|da|de|ta|te|dan|den|tan|ten|la|le|yla|yle|ını|ini|unu|ünü|ına|ine|una|üne)$")

def _core(t):
    return t.strip(".,;:()[]\"'“”‘’*•-–—!?").lower()

def _is_bullet(t):
    tt=t.strip()
    if tt in BULLET_SET: return True
    if re.match(r"^\(?\d{1,2}[\.\)]$", tt): return True
    if re.match(r"^[a-eA-E]\)$", tt): return True
    return False

def _colored(w):
    c=w.get("non_stroking_color")
    if c is None: return False
    try: c=tuple(float(x) for x in c)
    except Exception: return False
    if len(c)==3: return (max(c)-min(c))>0.18
    if len(c)==4: return (max(c[:3])-min(c[:3]))>0.18 or (c[3]<0.5 and max(c[:3])>0.3)
    return False

def page_lines(page, imgfilter=True):
    try:
        ws=page.extract_words(use_text_flow=False, keep_blank_chars=False,
                              extra_attrs=["fontname","size","non_stroking_color"])
    except Exception:
        ws=page.extract_words(use_text_flow=False, keep_blank_chars=False)
    PA=float(page.width)*float(page.height)
    imgs=[]
    for im in (getattr(page,"images",[]) or []) if imgfilter else []:
        try:
            a=(im["x1"]-im["x0"])*(im["bottom"]-im["top"])
            if 0.04*PA <= a < 0.60*PA: imgs.append((im["x0"],im["top"],im["x1"],im["bottom"]))
        except Exception: pass
    ws=sorted(ws, key=lambda w:(round(w["top"]/4.0), w["x0"]))
    merged=[]
    for w in ws:
        if merged:
            p=merged[-1]
            same_row=abs(p["top"]-w["top"])<2.5
            gap=w["x0"]-p["x1"]
            frag=(len(p["text"])==1 and p["text"].isalpha() and w["text"][:1].islower() and gap<6)
            if same_row and (-0.5<gap<1.2 or frag) and not _is_bullet(w["text"]) and not _is_bullet(p["text"]):
                p=dict(p); p["text"]=p["text"]+w["text"]; p["x1"]=w["x1"]; p["bottom"]=max(p["bottom"],w["bottom"])
                merged[-1]=p; continue
        merged.append(dict(w))
    keep=[]
    for w in merged:
        cx=(w["x0"]+w["x1"])/2; cy=(w["top"]+w["bottom"])/2
        if any(a<=cx<=c and b<=cy<=d for a,b,c,d in imgs): continue
        keep.append(w)
    groups={}
    for w in keep: groups.setdefault(round(w["top"]/4.0),[]).append(w)
    out=[]
    for k in sorted(groups):
        g=sorted(groups[k], key=lambda w:w["x0"])
        seg=[g[0]]
        for w in g[1:]:
            sz=float(w.get("size",12) or 12)
            if w["x0"]-seg[-1]["x1"] > max(2.6*sz, 26): out.append(seg); seg=[w]
            else: seg.append(w)
        out.append(seg)
    lines=[]
    for g in out:
        lines.append({"text":" ".join(w["text"] for w in g),"x0":min(w["x0"] for w in g),"x1":max(w["x1"] for w in g),
                      "top":min(w["top"] for w in g),"bottom":max(w["bottom"] for w in g),"words":g})
    bl=[L for L in lines if all(_is_bullet(w["text"]) for w in L["words"])]
    for B in bl:
        bh=max(1.0,B["bottom"]-B["top"]); bc=(B["top"]+B["bottom"])/2
        cands=[L for L in lines if L is not B and L not in bl and 0<=L["x0"]-B["x1"]<70
               and L["top"]-0.6*bh<=bc<=L["bottom"]+0.6*bh]
        if cands:
            T=min(cands,key=lambda L:L["x0"]-B["x1"])
            T["words"]=B["words"]+T["words"]; T["x0"]=min(T["x0"],B["x0"])
            T["text"]=" ".join(w["text"] for w in T["words"]); B["_drop"]=True
    lines=[L for L in lines if not L.get("_drop")]
    lines.sort(key=lambda L:(round(L["top"]/4.0), L["x0"]))
    assign_roles(lines)
    return lines

def assign_roles(lines):
    sizes=[float(w.get("size",0) or 0) for L in lines for w in L["words"] if not _is_bullet(w["text"])]
    body=sorted(sizes)[len(sizes)//2] if sizes else 18.0
    seq=[w for L in lines for w in L["words"]]
    for w in seq: w["role"]=None
    clauses=[]; cur=[]; prev=None
    for w in seq:
        t=w["text"]; sz=float(w.get("size",body) or body)
        if _is_bullet(t):
            if cur: clauses.append(cur); cur=[]
            prev=w; continue
        if prev is not None and cur:
            pt=prev["text"].rstrip(); psz=float(prev.get("size",body) or body)
            if pt.endswith((".",";",":","?","!")) or abs(psz-sz)>0.25*body:
                clauses.append(cur); cur=[]
        cur.append(w); prev=w
    if cur: clauses.append(cur)
    for cl in clauses:
        cw=[w for w in cl if _core(w["text"])!=""]
        if not cw: continue
        avg=sum(float(w.get("size",body) or body) for w in cw)/len(cw)
        if avg>=1.28*body or cw[-1]["text"].rstrip().endswith(":"):
            for w in cw: w["role"]="ozne"
            continue
        n=len(cw)
        yk=[n-1]; lc=_core(cw[-1]["text"])
        if n>=2 and (lc in AUX or (len(lc)<=3 and cw[-1]["text"][:1].islower())): yk=[n-2,n-1]
        oz=[]; s0=0
        while s0<n-2 and _core(cw[s0]["text"]) in SKIPLEAD: s0+=1
        if n-s0>=3:
            if _core(cw[s0]["text"]) in DET and n-s0>=4: oz=[s0,s0+1]
            else:
                oz=[s0]
                if n-s0>=4 and not cw[s0]["text"].endswith(",") and _core(cw[s0+1]["text"]) not in STOPW and s0+1<min(yk):
                    oz.append(s0+1); j=s0+1
                    while j+1<min(yk) and len(oz)<4 and _core(cw[j]["text"]).endswith(GEN) and not cw[j]["text"].endswith(",") and _core(cw[j+1]["text"]) not in STOPW:
                        oz.append(j+1); j+=1
        ns=[]; k=min(yk)-1
        if k>=0 and _core(cw[k]["text"])=="ile" and k-1>=0: ns=[k-1,k]
        else:
            while k>=0 and len(ns)<2 and k not in oz and CASE_RE.search(_core(cw[k]["text"])) and _core(cw[k]["text"]) not in STOPW:
                ns.insert(0,k); k-=1
        for i2 in oz: cw[i2]["role"]="ozne"
        for i2 in ns:
            if i2 not in oz: cw[i2]["role"]="nesne"
        for i2 in yk: cw[i2]["role"]="yuklem"
        for i2,w in enumerate(cw):
            fn=str(w.get("fontname","")).lower(); c=_core(w["text"]); isnum=bool(re.search(r"\d", c))
            if "bold" in fn or _colored(w) or isnum:
                if i2 in yk and not ("bold" in fn or _colored(w)) and not isnum: continue
                w["role"]="vurgu"
                if isnum and i2+1<n and _core(cw[i2+1]["text"]) in UNITS: cw[i2+1]["role"]="vurgu"
        if n<=2:
            for w in cw:
                if w["role"] is None: w["role"]="ozne"

def _otsu(lum, np_):
    h,e=np_.histogram(lum, bins=64, range=(0,255))
    tot=h.sum(); best=-1.0; thr=127.0; w0=0.0; s0=0.0
    cen=(e[:-1]+e[1:])/2.0; stot=(h*cen).sum()
    for b in range(64):
        w0+=h[b]; s0+=h[b]*cen[b]; w1=tot-w0
        if w0==0 or w1==0: continue
        m0=s0/w0; m1=(stot-s0)/w1; v=w0*w1*(m0-m1)**2
        if v>best: best=v; thr=cen[b]
    return thr

def build(src_pdf, questions, out_pdf, header, title_lines, rat=None, xtag=None, jq=80, imgfilter=True, slides=True, srclabel=None, pageoff=0):
    import numpy as np
    base=os.path.splitext(os.path.basename(src_pdf))[0]
    wd="r_"+base; os.makedirs(wd, exist_ok=True)
    os.system('pdftoppm -r %d -png "%s" %s/p' % (DPI, src_pdf, wd))
    pdf=pdfplumber.open(src_pdf); npages=len(pdf.pages)
    lines_by_page={i+1:page_lines(p, imgfilter) for i,p in enumerate(pdf.pages)}
    pdf.close()
    SC=DPI/72.0
    arrows={}; rationale={}; qline={}; clean_imgs={}
    def _sb(L):
        return _is_bullet(L["words"][0]["text"]) if L.get("words") else False
    def _cont(L):
        t=L["text"].rstrip(); return t.endswith((":",";",",")) or t.endswith(" ve") or t.endswith(" ile")
    def _hard(L):
        return L["text"].rstrip().endswith((".","?","!"))
    for idx,q in enumerate(questions, start=1):
        qt,opts,cor,pg,flag=q
        if pg<1 or pg>npages: pg=1
        ans=opts["ABCDE".index(cor)]; atk=toks(ans); qtk=toks(qt)
        best,bi,bestok=-1,None,False
        LLs=lines_by_page.get(pg,[])
        for li,L in enumerate(LLs):
            lt=toks(L["text"])
            if not lt: continue
            ha=len(atk&lt); hq=len(qtk&lt)
            sc=(2.0*ha+hq)/(len(lt)**0.5)
            if len(L["text"].strip())<22: sc*=0.45
            if sc>best: best,bi,bestok=sc,li,(ha>=1 and ha+hq>=2)
        sent=[bi] if bi is not None else []
        if bi is not None:
            cur=bi
            for _ in range(3):
                cand=[j for j in range(len(LLs)) if j!=cur and j not in sent and abs(LLs[j]["x0"]-LLs[cur]["x0"])<120 and 0<=(LLs[cur]["top"]-LLs[j]["bottom"])<40]
                if not cand: break
                j=max(cand,key=lambda j:LLs[j]["top"])
                if _hard(LLs[j]) or (_sb(LLs[cur]) and not _cont(LLs[j])): break
                sent.insert(0,j); cur=j
            cur=bi
            for _ in range(4):
                if _hard(LLs[cur]): break
                cand=[j for j in range(len(LLs)) if j!=cur and j not in sent and abs(LLs[j]["x0"]-LLs[cur]["x0"])<120 and 0<=(LLs[j]["top"]-LLs[cur]["bottom"])<40]
                if not cand: break
                j=min(cand,key=lambda j:LLs[j]["top"])
                if _sb(LLs[j]) and not _cont(LLs[cur]): break
                sent.append(j); cur=j
        ovr=(rat[idx-1] if (rat and idx-1<len(rat)) else None)
        if ovr:
            nov=re.sub(r"\s+"," ",norm(ovr)).strip()
            parts=[]; pos=0; hit=None
            for li,L in enumerate(LLs):
                t=re.sub(r"\s+"," ",norm(L["text"])).strip()
                parts.append((pos,li)); pos+=len(t)+1
            full=" ".join(re.sub(r"\s+"," ",norm(L["text"])).strip() for L in LLs)
            for key in [nov[:40], nov[:25], nov[:15], nov[-25:]]:
                if not key.strip(): continue
                k=full.find(key)
                if k>=0:
                    cand=[li for p0,li in parts if p0<=k]
                    hit=cand[-1] if cand else None
                    if hit is not None: break
            if hit is None:
                ot=toks(ovr); best=0.0
                for li,L in enumerate(LLs):
                    lt=toks(L["text"])
                    if not lt or not ot: continue
                    sc=len(ot&lt)/((len(lt)+1)**0.5)
                    if sc>best: best,hit=sc,li
                if best<0.35: hit=None
            if hit is not None: sent=[hit]
            else: print("UYARI soru %d: gerekçe sayfa %d'de bulunamadı"%(idx,pg))
            raw=ovr
        else:
            raw=" ".join(w["text"] for k3 in sent for w in LLs[k3]["words"] if not _is_bullet(w["text"]))
            raw=clean_line(raw); raw=re.sub(r"\s+([,.;:)])", r"\1", raw); raw=re.sub(r"\(\s+", "(", raw)
            romanish=bool(re.match(r"^\s*(I{1,3}V?|IV|V)\b", ans)) or len(ans)<12
            if (not bestok and not romanish) or len(raw)<12: raw="Slayt %d: %s"%(pg,ans)
        rationale[idx]=raw; qline[idx]=(pg,sent)
        if sent: arrows.setdefault(pg,[]).append((idx,sent[0]))
    slide_imgs={}
    ROLEC={"ozne":(205,0,0),"yuklem":(10,20,170),"nesne":(0,125,35),"vurgu":(0,0,0)}
    YEL=np.array([255.,242.,70.],dtype=np.float32); INK=np.array([18.,14.,6.],dtype=np.float32)
    for pg in range(1,npages+1):
        cand=[f for f in os.listdir(wd) if re.match(r"p-?0*%d\.png$"%pg,f)]
        if not cand: continue
        im=Image.open(os.path.join(wd,cand[0])).convert("RGB")
        a_=np.asarray(im).astype(np.float32).copy(); boxes=[]
        for li,L in enumerate(lines_by_page.get(pg,[])):
            x0,x1,t,b=L["x0"]*SC,L["x1"]*SC,L["top"]*SC,L["bottom"]*SC
            pad=max(1,int((b-t)*0.10))
            y0,y1=max(0,int(t-pad)),min(a_.shape[0],int(b+pad)); xx0,xx1=max(0,int(x0-2)),min(a_.shape[1],int(x1+2))
            if y1<=y0 or xx1<=xx0: continue
            reg=a_[y0:y1,xx0:xx1]; lum=reg.mean(axis=2); thr=_otsu(lum,np)
            band=max(22.0,(lum.max()-lum.min())*0.30)
            if float((lum<thr).mean())>0.5:
                al=np.clip((lum-(thr-band))/(2*band),0.0,1.0)
                a_[y0:y1,xx0:xx1]=al[...,None]*INK+(1.0-al[...,None])*YEL
            else:
                a_[y0:y1,xx0:xx1]=reg*(YEL/255.0)
            boxes.append((b,pad,li))
        im=Image.fromarray(a_.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
        LLp=lines_by_page.get(pg,[])
        for (b,pad,li) in boxes:
            L=LLp[li]; ws_=L["words"]; th=max(3,int((L["bottom"]-L["top"])*SC*0.15)); yb=b+pad; i3=0
            while i3<len(ws_):
                r=ws_[i3].get("role")
                if not r: i3+=1; continue
                j3=i3
                while j3+1<len(ws_) and ws_[j3+1].get("role")==r: j3+=1
                d.rectangle([ws_[i3]["x0"]*SC-1,yb,ws_[j3]["x1"]*SC+1,yb+th], fill=ROLEC[r]); i3=j3+1
        cp=os.path.join(wd,"cl-%03d.jpg"%pg); im.save(cp,"JPEG",quality=jq,optimize=True); clean_imgs[pg]=cp
        for li in sorted(set(l for (_,l) in arrows.get(pg,[]))):
            L=LLp[li]; y=int((L["top"]+L["bottom"])/2*SC); tip=int(L["x0"]*SC)-int(6*SC/2.08); tail=tip-int(30*SC/2.08)
            d.line([tail,y,tip,y],fill=(220,0,0),width=max(2,int(3.2*SC/2.08))); hh=int(6*SC/2.08)
            d.polygon([(tip,y),(tip-hh*2,y-hh),(tip-hh*2,y+hh)],fill=(220,0,0))
        if slides:
            p=os.path.join(wd,"hl-%03d.jpg"%pg); im.save(p,"JPEG",quality=jq,optimize=True); slide_imgs[pg]=p
    crops={}
    for idx in range(1,len(questions)+1):
        pg,sent=qline.get(idx,(None,[]))
        if not sent or pg not in clean_imgs: continue
        img=Image.open(clean_imgs[pg]); LL=lines_by_page[pg]; SL=[LL[k] for k in sent]
        ctx=[l for l in LL if abs(l["x0"]-SL[0]["x0"])<160 and min(x["top"] for x in SL)-60<=l["top"]<=max(x["bottom"] for x in SL)+60] or SL
        top=max(0,int(min(l["top"] for l in ctx)*SC)-8); bot=min(img.height,int(max(l["bottom"] for l in ctx)*SC)+14)
        xa=max(0,int(min(l["x0"] for l in ctx)*SC)-int(62*SC/2.08)); xb=min(img.width,int(max(l["x1"] for l in ctx)*SC)+int(0.035*img.width))
        if xb-xa<40 or bot-top<20: continue
        cr=img.crop((xa,top,xb,bot)).convert("RGB"); dc=ImageDraw.Draw(cr)
        L=SL[0]; ay=int((L["top"]+L["bottom"])/2*SC)-top; axt=int(min(l["x0"] for l in SL)*SC)-10-xa; axs=max(2,axt-int(46*SC/2.08))
        dc.line([axs,ay,axt,ay],fill=(214,0,0),width=max(3,int(3.4*SC/2.08))); hh=int(7*SC/2.08)
        dc.polygon([(axt,ay),(axt-hh*2,ay-hh),(axt-hh*2,ay+hh)],fill=(214,0,0))
        rx0=int(min(l["x0"] for l in SL)*SC)-6-xa; rx1=int(max(l["x1"] for l in SL)*SC)+6-xa
        ry0=int(min(l["top"] for l in SL)*SC)-5-top; Lb=SL[-1]; ry1=int(Lb["bottom"]*SC)+int((Lb["bottom"]-Lb["top"])*SC*0.34)+5-top
        dc.rectangle([max(0,rx0),max(0,ry0),min(cr.width-1,rx1),min(cr.height-1,ry1)],outline=(214,0,0),width=max(2,int(2.2*SC/2.08)))
        cp=os.path.join(wd,"crop-%04d.jpg"%idx); cr.save(cp,"JPEG",quality=88,optimize=True); crops[idx]=cp
    W,H=BS.PAGE; c=rcanvas.Canvas(out_pdf,pagesize=BS.PAGE)
    RED=BS.RED; GRY=BS.GRY; BLK=BS.BLK; pno=[0]
    BOOK=os.environ.get("BOOKNAME","GİS KURULU SORU BANKASI")
    CHAP=(title_lines[0] if title_lines else header)
    def newpage(h=True):
        if h: BS.page_foot(c,W,pno[0]+1)
        c.showPage(); pno[0]+=1
        if h: BS.running_head(c,W,H,BOOK,CHAP)
    BS.ribbon(c,W,H,title_lines,y_top=H-46*mm)
    c.setFillColorRGB(*BLK); c.setFont("DJ",10.5)
    y=H-80*mm
    c.drawCentredString(W/2,y,"%d soru"%len(questions))
    c.setFillColorRGB(*GRY); c.setFont("DJ",9.2)
    c.drawCentredString(W/2,y-7*mm,"Her soruda doğru cevap, gerekçe, çeldirici açıklamaları")
    c.drawCentredString(W/2,y-13*mm,"ve kaynağın ekran görüntüsü  •  Cevap anahtarı bölümün sonunda")
    c.setFillColorRGB(0,0,0)
    if slides:
        newpage(False); c.setFont("DJB",13); c.drawCentredString(W/2,H/2,"SLAYTLAR"); newpage(False)
    for pg in (range(1,npages+1) if slides else []):
        if pg not in slide_imgs: continue
        p=slide_imgs[pg]; iw,ih=Image.open(p).size; PW=iw*72.0/DPI; PH=ih*72.0/DPI
        c.setPageSize((PW,PH)); c.drawImage(p,0,0,PW,PH)
        lbl="Bu PDF'te sayfa %d  •  slayt %d"%(pno[0]+1,pg); c.setFont("DJB",7.6); tw=pdfmetrics.stringWidth(lbl,"DJB",7.6)
        c.setFillColorRGB(*RED); c.roundRect((PW-tw-8*mm)/2,2.4*mm,tw+8*mm,5.4*mm,1.8*mm,stroke=0,fill=1)
        c.setFillColorRGB(1,1,1); c.drawCentredString(PW/2,4.2*mm,lbl); c.setFillColorRGB(0,0,0)
        slide_imgs[pg]=(p,pno[0]+1); c.showPage(); pno[0]+=1
    c.setPageSize((W,H)); spo={pg:v[1] for pg,v in slide_imgs.items() if isinstance(v,tuple)}
    c.setFont("DJB",13); c.drawCentredString(W/2,H/2,"SORULAR"); newpage()
    LM=BS.MARGIN_L; TOP=H-BS.MARGIN_T-11; BOT=BS.MARGIN_B; GAP=BS.COLGAP; COLW=BS.COLW; colx=[LM,LM+COLW+GAP]; col=0; y=TOP
    def wrap(runs,size,width):
        out=[]; cur=[]; cw=0.0
        for txt,f in runs:
            for w_ in txt.split(" "):
                if not w_: continue
                ww=pdfmetrics.stringWidth(w_+" ",f,size)
                if cw+ww>width and cur: out.append(cur); cur=[]; cw=0.0
                cur.append((w_+" ",f)); cw+=ww
        if cur: out.append(cur)
        return out
    BLOCKS=[]
    for idx,q in enumerate(questions,start=1):
        qt,opts,cor,pg,flag=q; sp=spo.get(pg)
        tag="[Çıkmış soru – %s, %s]"%(flag[0],flag[1]) if isinstance(flag,tuple) else "[Komite]"
        B=[]; NW=pdfmetrics.stringWidth("%d.  "%idx,"DJB",BS.S_Q)
        B.append(("hang",wrap([(qt,"DJB")],BS.S_Q,COLW-NW),BS.S_Q,RED,NW,"%d."%idx,0,RED,True,False))
        OW=pdfmetrics.stringWidth("A) ","DJB",BS.S_OPT)
        ci0="ABCDE".index(cor)
        for i,o in enumerate(opts):
            B.append(("hang",wrap([(o,"DJB" if i==ci0 else "DJ")],BS.S_OPT,COLW-3.4*mm-OW),BS.S_OPT,RED,OW,"%s)"%"ABCDE"[i],3.4*mm,RED,False,i==ci0))
        B+=[("gap",5),("ans",cor,tag)]
        if xtag and idx-1<len(xtag) and xtag[idx-1]:
            B+=[("rich",wrap([("Kitapta da soruluyor: ","DJB"),(xtag[idx-1],"DJBI")],6.2,COLW),6.2,BS.RED)]
        _ans=opts["ABCDE".index(cor)]
        B+=[("gap",4),("rich",wrap([(rationale.get(idx,""),"DJBI")],BS.S_EXP,COLW),BS.S_EXP,BLK),("gap",4),
            ("head","DİĞER ŞIKLAR",BS.S_HEAD)]
        ci="ABCDE".index(cor)
        for i,o in enumerate(opts):
            if i==ci: continue
            ot=o if len(o)<=72 else o[:72].rsplit(" ",1)[0]+"..."
            B.append(("rich",wrap([(ot,"DJB"),(" – doğru cevap değildir.","DJ")],BS.S_DIS,COLW-3.0*mm),BS.S_DIS,BLK,"b"))
        h=sum(it[1] if it[0]=="gap" else (BS.S_ANS*BS.LEAD if it[0]=="ans" else (it[2]*1.6 if it[0]=="head" else len(it[1])*it[2]*BS.LEAD)) for it in B)
        ihp=0.0
        if idx in crops:
            iw,ihh=Image.open(crops[idx]).size; ihp=min(COLW*ihh/iw,(44 if slides else 44)*mm)
        h+=(2*mm+ihp if ihp else 0)+2*mm+6.2*mm
        BLOCKS.append({"B":B,"h":h,"ihp":ihp,"img":crops.get(idx),"sp":sp,"pg":pg})
    # --- blokları sütunlara dağıt, artan boşluğu sorular arasına eşit paylaştır ---
    COLH=TOP-BOT; GMIN=5*mm; GMAX=40*mm
    COLS=[]; cur=[]; used=0.0
    for b in BLOCKS:
        add=b["h"]+(GMIN if cur else 0)
        if cur and used+add>COLH:
            COLS.append(cur); cur=[]; used=0.0; add=b["h"]
        cur.append(b); used+=add
    if cur: COLS.append(cur)
    col=-1
    for items in COLS:
        col+=1
        if col>1: col=0; newpage()
        hsum=sum(b["h"] for b in items); n=len(items)
        gap=GMIN if n<2 else min(GMAX,max(GMIN,(COLH-hsum)/(n-1)))
        y=TOP; x=colx[col]
        for bi,blk in enumerate(items):
            B=blk["B"]; ihp=blk["ihp"]; sp=blk["sp"]; pg=blk["pg"]
            for it in B:
                    if it[0]=="gap": y-=it[1]; continue
                    if it[0]=="ans":
                        c.setFillColorRGB(*BLK); c.setFont("DJBI",BS.S_ANS); t="Doğru cevap: %s"%it[1]; c.drawString(x,y-BS.S_ANS,t)
                        c.setFillColorRGB(*GRY); c.setFont("DJ",BS.S_TAG); c.drawString(x+pdfmetrics.stringWidth(t,"DJBI",BS.S_ANS)+2*mm,y-BS.S_ANS,it[2]); y-=BS.S_ANS*BS.LEAD; continue
                    if it[0]=="hang":
                        hl=False
                        if len(it)>=10: _,ls,size,colr,nw,lbl,left,tcol,uline,hl=it[:10]
                        elif len(it)==9: _,ls,size,colr,nw,lbl,left,tcol,uline=it
                        else: _,ls,size,colr,nw,lbl,left=it[:7]; tcol=colr; uline=False
                        availw=COLW-left-nw
                        if hl:
                            yy=y
                            for run in ls:
                                wl=sum(pdfmetrics.stringWidth(t,f,size) for t,f in run)
                                c.setFillColorRGB(*BS.HILITE)
                                c.rect(x+left+nw-1.4,yy-size-1.7,min(wl+2.8,availw+2.8),size*1.24,stroke=0,fill=1)
                                yy-=size*BS.LEAD
                        c.setFillColorRGB(*colr); c.setFont("DJB",size); c.drawString(x+left,y-size,lbl)
                        c.setFillColorRGB(*tcol)
                        lastw=0.0
                        for li,run in enumerate(ls):
                            cx=x+left+nw
                            if li==len(ls)-1: lastw=sum(pdfmetrics.stringWidth(t,f,size) for t,f in run)
                            extra=BS.justify_gap(run,size,availw,li==len(ls)-1)
                            for wi,(txt,f) in enumerate(run):
                                c.setFont(f,size); c.drawString(cx,y-size,txt)
                                wsp=pdfmetrics.stringWidth(txt,f,size)
                                if uline and BS.should_underline(txt):
                                    ww=pdfmetrics.stringWidth(txt.rstrip(),f,size)
                                    c.setStrokeColorRGB(*tcol); c.setLineWidth(0.6)
                                    c.line(cx,y-size-1.3,cx+ww,y-size-1.3)
                                cx+=wsp+(extra if wi<len(run)-1 else 0)
                            y-=size*BS.LEAD
                        if hl:
                            cxv=x+left+nw+min(lastw+2.5,availw-7)
                            c.setFillColorRGB(*BS.CHECK); c.setFont("DJV",size*0.92)
                            c.drawString(cxv,y+size*BS.LEAD-size,"\u2713")
                            c.setFillColorRGB(0,0,0)
                        continue
                    if it[0]=="head":
                        BS.red_label(c,x,y-it[2],it[1],it[2]); y-=it[2]*1.6; continue
                    _,ls,size,colr=it[0],it[1],it[2],it[3]
                    bullet = (it[0]=="bullet") if False else (len(it)>4 and it[4]=="b")
                    c.setFillColorRGB(*colr)
                    ind = 3.0*mm if bullet else 0
                    for li,run in enumerate(ls):
                        cx=x+ind
                        if bullet and li==0:
                            c.setFillColorRGB(*BS.RED); c.setFont("DJB",size); c.drawString(x,y-size,"•")
                            c.setFillColorRGB(*colr)
                        extra=BS.justify_gap(run,size,COLW-ind,li==len(ls)-1)
                        for wi,(txt,f) in enumerate(run):
                            c.setFont(f,size); c.drawString(cx,y-size,txt)
                            cx+=pdfmetrics.stringWidth(txt,f,size)+(extra if wi<len(run)-1 else 0)
                        y-=size*BS.LEAD
            c.setFillColorRGB(0,0,0)
            if ihp: y-=2*mm; c.drawImage(blk["img"],x,y-ihp,COLW,ihp)
            c.setStrokeColorRGB(*BS.RED); c.setLineWidth(0.7); c.rect(x,y-ihp,COLW,ihp,stroke=1,fill=0)
            y-=ihp
            y-=2*mm; bh=4.4*mm; c.setFillColorRGB(*RED); c.roundRect(x,y-bh,COLW,bh,1.6*mm,stroke=0,fill=1)
            c.setFillColorRGB(1,1,1); c.setFont("DJB",BS.S_BAND)
            c.drawCentredString(x+COLW/2,y-bh+1.4*mm,("Bu PDF'te sayfa %d – cevap kırmızı okla gösterildi"%sp) if sp else ((srclabel%(pg+pageoff)) if srclabel else "Slayt %d"%pg))
            c.setFillColorRGB(0,0,0); y-=bh
            if bi<len(items)-1: y-=gap
    newpage()
    BS.ribbon(c,W,H,["CEVAP ANAHTARI"],y_top=H-20*mm,h=11*mm); colw=(W-36*mm)/6; y=H-45*mm; c.setFont("DJ",9.2); i=0
    while i<len(questions):
        if y<20*mm: newpage(); c.setFont("DJ",9.2); y=H-24*mm
        for cc in range(6):
            if i>=len(questions): break
            qq=questions[i]; c.drawString(18*mm+cc*colw,y,"%d. %s%s"%(i+1,qq[2],"*" if isinstance(qq[4],tuple) else "")); i+=1
        y-=5.6*mm
    c.setFont("DJ",7.6); c.setFillColorRGB(*GRY); c.drawString(18*mm,14*mm,"* ile işaretliler gerçek çıkmış sorulardır.")
    c.showPage(); c.save(); return out_pdf
