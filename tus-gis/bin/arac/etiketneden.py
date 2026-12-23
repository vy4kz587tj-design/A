"""şekildeki hangi etiket neden sarı alamıyor: python3 -I etiketneden.py <deste> <sayfa>"""
import sys; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import vektor as V, slss, numpy as np
from PIL import Image
d,p=sys.argv[1],int(sys.argv[2]); pw,ph,ws=slss.words(d)[p-1]; rz=slss.resim_yazi(d).get(p,[])
im2=V._ham(d,p,144,True); im=im2.resize((im2.width//2,im2.height//2),Image.BOX); k=im.width/pw; ka=im2.width/pw; A=np.asarray(im2,np.float32)/255
rz=[dict(w) for w in rz]; rz=V._tamamla(im2,ka,V._ocr_temiz(im2,ka,rz),[] if p in slss.ocr_sayfa(d) else ws)
for x0,y0,x1,y1 in slss._segments(rz,1.0):
    ic=[w for w in rz if x0<=(w["x0"]+w["x1"])/2<=x1 and y0<=(w["top"]+w["bottom"])/2<=y1]; hp=0.10*(y1-y0); b=(x0-hp,y0-hp*0.5,x1+hp,y1)
    z,t,*_=V._zemin(im,k,b,ic) if not any(w["d"] for w in ic) else (V._zemin_koyu(im2,ka,b),0); q=[(b,z,t,V._payli(ic))]; L=V._saglam(A,ka,q,3,True)
    zz=[1-v for v in z] if t==1 else list(z)
    print("VAR " if L else "YOK ",[w["text"] for w in ic],[round(float(v)) for v in b],"z",[round(float(v),2) for v in z],"ters",t,[tuple(round(float(v),2) if v is not None else v for v in V._soluk(A,ka,w,zz,int(t),3)) for w in V._payli(ic)] if t is not None else "")
