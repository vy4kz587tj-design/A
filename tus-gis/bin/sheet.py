import sys,os,json,glob
sys.path.insert(0,'bin'); import mkbank, tus
from PIL import Image, ImageDraw, ImageFont
subj, pat, outp = sys.argv[1], sys.argv[2], sys.argv[3]
SOL=mkbank.load_sol(pat); items=[]
for i,s in SOL.items():
    if not s.get('f') and not s.get('ss'): continue
    if s.get('ss'): h=(1,s['ss'][0],s['ss'][1]); s['f']=s['ss'][2]
    else: h=mkbank.find_ss(s['f'],s.get('subj',subj),s.get('d'))
    if len(sys.argv)>4 and i not in sys.argv[4].split(','): continue
    if h:
        img,_=tus.ss(h[1]+'.pdf',h[2],s['f']); items.append((i,h[1],h[2],s['f'],img))
    else: items.append((i,'-',0,s['f'],None))
fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
W,Hc=520,300; cols=3; per=12
for k in range(0,len(items),per):
    ch=items[k:k+per]; rows=(len(ch)+cols-1)//cols
    sh=Image.new('RGB',(W*cols,(Hc+40)*rows),'white'); d=ImageDraw.Draw(sh)
    for j,(i,b,p,f,img) in enumerate(ch):
        x,y=(j%cols)*W,(j//cols)*(Hc+40)
        d.text((x+4,y+2),f"{i} | {b} s{p} | {f[:28]}",fill=(200,0,0),font=fnt)
        if img:
            im=Image.open(img); im.thumbnail((W-8,Hc)); sh.paste(im,(x+4,y+24))
    sh.save(f"{outp}_{k//per+1}.jpg",quality=70)
print(len(items))
