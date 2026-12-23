# sutunekle.py <SUTUN|NOT_KUTU> <deste> '<python sözlüğü>' : vektor.py'ye mtime koruyarak ekler
import sys, re, os, subprocess
F="/home/user/a/tus-gis/bin/vektor.py"; ad,d,s=sys.argv[1:4]; st=os.stat(F); t=open(F,encoding="utf-8").read()
m=re.search(r"^%s = \{"%ad,t,re.M); i=m.end(); k=t.find('"%s": {'%d,i); e=t.find("\n",i)
yeni=eval(s); ns={}
if k>0 and (k<t.find("\n\n",i) or k<e):
    j=k+len('"%s": {'%d); b=1; q=j
    while b: b+={"{":1,"}":-1}.get(t[q],0); q+=1
    var=eval("{"+t[j:q]); var.update(yeni); t=t[:k]+'"%s": %r'%(d,var)+t[q:]
else: t=t[:i]+'"%s": %r, '%(d,yeni)+t[i:]
compile(t,F,"exec"); open(F,"w",encoding="utf-8").write(t); os.utime(F,(st.st_atime,st.st_mtime)); print(ad,d,"tamam")
