import re, glob, json, sys
sys.path.insert(0,'bin')
from tt_parse import split_opts, clean_stem
def fix(t):
    t=re.sub(r'[ÖG]*Ö?[ŞS]YM','',t)
    t=re.sub(r'(?m)^\s*(11|Il|ll)\.\s',r'II. ',t)
    t=re.sub(r'(?m)^\s*(IN|NI|Ill|Ili|lll|Ni|III)\.?\s',r'III. ',t)
    return t
# 2022 ilkbahar: sayfa -> soru (1-20: p, 22-55: p-1)
out=[]
for p in list(range(1,21))+list(range(22,56)):
    t=open(f'qb/ocr22/{p:03d}.txt').read()
    m=re.search(r'Cevap\s*Anahtar\w*\s*[:;]?\s*([A-E])',t); a=m.group(1) if m else None
    t=re.sub(r'Cevap\s*Anahtar.*','',t,flags=re.S)
    t='\n'.join(l for l in t.split('\n') if not re.search(r'So[ru]*\s*N[oc«]',l) and l.strip() not in ('X','#','b.','pe'))
    t=fix(t); so=split_opts(clean_stem(t))
    n=p if p<=20 else p-1
    stem,o=(so if so else (clean_stem(t),[]))
    out.append(dict(exam='2022_ilkbahar',n=n,stem=stem,o=o,a=a,regs=[[p,0,0,0]],img=False,ocr=True))
json.dump(out,open('qb/tt/2022_ilkbahar.json','w'),ensure_ascii=False)
print('2022', len(out), 'şıksız', [q['n'] for q in out if len(q['o'])!=5], 'cevapsız',[q['n'] for q in out if not q['a']])
# 2011 ilkbahar: OCR akış + anahtar (metin katmanı s.38)
import subprocess
key=subprocess.run(['pdftotext','-layout','-f','38','-l','38','qb/tumtus/2011_ilkbahar.pdf','-'],capture_output=True,text=True).stdout
K={int(n):a for n,a in re.findall(r'(\d{1,3})\.\s*([A-E])',key)}
txt='\n'.join(fix(open(f).read()) for f in sorted(glob.glob('qb/ocr11/*.txt'))[2:20])
lines=txt.split('\n'); qs=[]; cur=None; exp=1
for l in lines:
    m=re.match(r'^\s*(\d{1,3})\s*[\.,]\s*(.*)$',l)
    nopt=len(set(re.findall(r'(?:(?<=\s)|^)([A-E])\)', '\n'.join(cur['lines'])))) if cur else 5
    if m and exp<=60 and (int(m.group(1))==exp or (nopt>=5 and exp<int(m.group(1))<=exp+2)):
        exp=int(m.group(1)); cur=dict(n=exp,lines=[m.group(2)]); qs.append(cur); exp+=1
    elif cur and nopt>=5 and re.match(r'^\s*(Aşağıdaki|Yukarıdaki|[A-ZÇĞİÖŞÜ][a-zçğıöşü]+ yaşında|I\. )',l) and exp<=60:
        cur=dict(n=exp,lines=[l]); qs.append(cur); exp+=1
    elif cur: cur['lines'].append(l)
out=[]
for q in qs:
    t=clean_stem('\n'.join(q['lines'])); so=split_opts(t)
    stem,o=(so if so else (t,[]))
    out.append(dict(exam='2011_ilkbahar',n=q['n'],stem=stem,o=o,a=K.get(q['n']),regs=[],img=False,ocr=True))
json.dump(out,open('qb/tt/2011_ilkbahar.json','w'),ensure_ascii=False)
print('2011', len(out), 'şıksız', [q['n'] for q in out if len(q['o'])!=5])
