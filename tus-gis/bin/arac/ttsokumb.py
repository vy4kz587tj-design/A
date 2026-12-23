# ttsoku.py <ilk>-<son> : TTS fizyoloji sayfalarından yalnız kök + şık + cevap (açıklama yok)
import re,os,sys
S="/tmp/claude-0/s/737002142336/scratchpad/banka/ttsmb/ocr/"; a,b=map(int,sys.argv[1].split("-"))
for n in range(a,b+1):
    f=S+"%03d.txt"%n
    if not os.path.exists(f): print("=== s%d yok"%n); continue
    L=[re.sub(r"\s+"," ",x).strip() for x in open(f,encoding="utf8",errors="ignore").read().split("\n")]; L=[x for x in L if x]
    print("=== s%d"%n); al=0; buf=[]
    def bas():
        t=" ".join(buf); t=re.sub(r"\(DUS.{0,30}uygun\)","",t); t=re.sub(r"\s+"," ",t)
        if re.search(r"\b[B-D]\)",t): print("-",t[:900])
    for x in L:
        if re.search(r"(?i)do[gğ]ru\s*cevap",x): 
            if buf: bas(); buf=[]
            print("   ✔",re.sub(r".*cevap\s*:?","",x,flags=re.I)[:8]); al=0; continue
        m=re.match(r"^\d{1,3}\s*[\.,]\s*\S",x)
        if m and len(x)>16 and al!=1: 
            if buf: bas()
            buf=[]; al=1
        if al: buf.append(x)
        if al==1 and re.search(r"(^|\s)E\)",x): al=2
        elif al==2:
            if len(x)>42 or re.match(r"^[A-ZÇĞİÖŞÜ*»s]",x): buf.pop(); al=0
            else: al=0
    if buf: bas()
