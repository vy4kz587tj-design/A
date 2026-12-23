"""içeriği sayfanın küçük bir köşesinde kalan slaytlar: python3 -I kucuknot.py <deste>..."""
import sys; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import proto, numpy as np, pypdfium2, concurrent.futures as cf
def is_(d):
    P=pypdfium2.PdfDocument("/home/user/a/tus-gis/slides/%s.pdf"%d); r=[]
    for p in proto.slaytlar(d):
        pg=P[p-1]; w,h=pg.get_size(); A=pg.render(scale=480/w).to_numpy()[...,:3].astype(int); z=np.median(A.reshape(-1,3),axis=0); M=(np.abs(A-z).sum(2)>90)
        if not M.any(): r.append((p,"BOŞ")); continue
        y=np.flatnonzero(M.any(1)); x=np.flatnonzero(M.any(0)); k=w/480; b=(x[0]*k,y[0]*k,x[-1]*k,y[-1]*k); o=(b[2]-b[0])*(b[3]-b[1])/(w*h)
        if o<0.3: r.append((p,round(o,2),[round(v) for v in b],round(w),round(h)))
    return d,r
with cf.ProcessPoolExecutor(3) as ex:
    for d,r in ex.map(is_,sys.argv[1:]):
        if r: print(d,*r)
