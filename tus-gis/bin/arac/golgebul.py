"""yazı gölgesi (1:1 piksel, saydam maskeli resim) bulunan slaytlar: python3 -I golgebul.py <deste>... """
import sys, pikepdf
sys.path.insert(0,"/home/user/a/tus-gis/bin")
import slss, proto
for d in sys.argv[1:]:
    P=pikepdf.open("/home/user/a/tus-gis/slides/%s.pdf"%d); W=slss.words(d); out=[]
    for p in proto.slaytlar(d):
        pg=P.pages[p-1]; xo=pg.obj.get("/Resources",{}).get("/XObject",{}) or {}
        im={k:x for k,x in xo.items() if x.get("/Subtype")=="/Image" and "/SMask" in x}
        if not im: continue
        n=0
        try: ops=list(pikepdf.parse_content_stream(pg))
        except Exception: continue
        for i,o in enumerate(ops):
            if str(o.operator)!="Do" or str(o.operands[0]) not in im: continue
            x=im[str(o.operands[0])]; j=i-1
            while j>0 and str(ops[j].operator)!="cm": j-=1
            m=[float(v) for v in ops[j].operands]
            if abs(abs(m[0])-int(x.Width))<1.5 and abs(abs(m[3])-int(x.Height))<1.5 and int(x.Height)<90: n+=1
        if n: out.append((p,n))
    if out: print(d,len(out),out[:40])
