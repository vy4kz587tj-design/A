# üretilen .goodnotes ile gerçek örneğin kayıt iskeletlerini karşılaştırır
import sys,zipfile,io,uuid; sys.path.insert(0,'/tmp/claude-0/s/737002142336/scratchpad'); import pbtek
S='/tmp/claude-0/s/737002142336/scratchpad/gn/a.zip'
def kay(b):
    i=0; L=[]
    while i<len(b): n,i=pbtek.vi(b,i); assert i+n<=len(b); L.append(b[i:i+n]); i+=n
    return L
def isk(b,der=0):
    out=[]
    for f,v in pbtek.parse(b):
        if isinstance(v,bytes):
            try: t=v.decode(); yaz=all(c.isprintable() for c in t)
            except Exception: yaz=False
            if yaz: out.append((f,'yazı' if v else 'boş'))
            else:
                try: out.append((f,isk(v,der+1)))
                except Exception: out.append((f,'bayt'))
        else: out.append((f,v[0] if isinstance(v,tuple) else 'v'))
    return tuple(out)
def ac(p):
    z=zipfile.ZipFile(p); assert z.testzip() is None; ad=z.namelist(); pre='' 
    oku=lambda n: z.read(next(a for a in ad if a.endswith(n)))
    ev=kay(oku('index.events.pb')); nn=dict(pbtek.parse(kay(oku('index.notes.pb'))[0])); nt=kay(z.read(next(a for a in ad if a.endswith(nn[2].decode()))))
    at=[dict(pbtek.parse(r)) for r in kay(oku('index.attachments.pb'))]
    return z,ad,ev,nn,nt,at
zo,ado,evo,nno,nto,ato=ac(S); zy,ad,ev,nn,nt,at=ac(sys.argv[1])
E={}
for r in evo: k=[f for f,v in pbtek.parse(r)][1]; E.setdefault(k,set()).add(isk(r))
yok=0
for r in ev:
    k=[f for f,v in pbtek.parse(r)][1]
    if isk(r) not in E.get(k,()): yok+=1; print('OLAY FARKI',k,'\n yeni',isk(r),'\n örnek',list(E.get(k,()))[:1]) if yok<4 else None
N={isk(r) for r in nto}; nf=[r for r in nt if isk(r) not in N]
print('olay',len(ev),'uymayan',yok,'| tahta kaydı',len(nt),'uymayan',len(nf)); [print(isk(r)) for r in nf[:2]]
ids={a[1].decode() for a in at}; dos={a.split('/')[-1] for a in ad if 'attachments/' in a}; print('ek',len(ids),'dosyası eksik',len(ids-dos),'fazla',len(dos-ids))
kul={dict(pbtek.parse(r))[4].decode() for r in nt if 4 in dict(pbtek.parse(r))}; print('tahtada kullanılmayan ek',len(ids-kul),'tanımsız ek',len(kul-ids))
boy={dict(pbtek.parse(dict(pbtek.parse(r))[6]))[1].decode():dict(pbtek.parse(dict(pbtek.parse(r))[6]))[5] for r in ev if 6 in dict(pbtek.parse(r))}
print('boy uymayan',sum(len(zy.read(next(a for a in ad if a.endswith(i))))!=n for i,n in boy.items()))
sf=[dict(pbtek.parse(r))[1].decode() for r in ev if 54 in dict(pbtek.parse(r))][0]; nk=nn[1].decode(); print('not = sayfa+1',uuid.UUID(nk).int-uuid.UUID(sf).int, 'örnekte', uuid.UUID(nno[1].decode()).int-uuid.UUID([dict(pbtek.parse(r))[1].decode() for r in evo if 54 in dict(pbtek.parse(r))][0]).int)
import collections; hepsi=[v for r in ev+nt for f,v in pbtek.parse(r) if f==1 and isinstance(v,bytes) and len(v)==36]; print('kimlik örnekle çakışan',len({x for x in hepsi}&{v for r in evo+nto for f,v in pbtek.parse(r) if f==1 and isinstance(v,bytes) and len(v)==36}))
xs=[]; 
for r in nt:
    d=dict(pbtek.parse(r))
    if 4 not in d: q=dict(pbtek.parse(d[1])); p=dict(pbtek.parse(q[2])); o=dict(pbtek.parse(p[1])); b=dict(pbtek.parse(p[2])); xs.append((o[1][1],o[2][1],b[1][1],b[2][1]))
print('tahta alanı',min(x[0] for x in xs),min(x[1] for x in xs),max(x[0]+x[2] for x in xs),max(x[1]+x[3] for x in xs))
