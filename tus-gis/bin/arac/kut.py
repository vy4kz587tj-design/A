# kut.py <deste> <sayfa>... : güncel kodun o slayttaki sarı kutuları (pt)
import sys; sys.path.insert(0,"/home/user/a/tus-gis/bin"); import vektor as V
for p in sys.argv[2:]:
    r=V.isaret(sys.argv[1],int(p)); print(p,sorted([[round(v,1) for v in b[:4]] for b in r["kut"]],key=lambda b:(round(b[1]/6),b[0])))
