import sys,json,os,re
sys.path.insert(0,'bin'); import tus
pat=tus.fold(sys.argv[1]); books=sys.argv[2:]
for b in books:
    pages=tus.index_book(os.path.join(tus.BOOKS,b+'.pdf'))
    for i,pg in enumerate(pages,1):
        for l in pg.splitlines():
            if re.search(pat,tus.fold(l)): print(f"{b} s{i}: {re.sub(r'  +',' ',l.strip())[:140]}")
