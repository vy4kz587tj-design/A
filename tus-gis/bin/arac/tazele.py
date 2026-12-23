"""destelerin fosfor önbelleğini tazeler: python3 -I tazele.py <deste>..."""
import sys,time,json,os; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import vektor as V, slss
for d in sys.argv[1:]:
    t=time.time(); f=os.path.join(slss.ROOT,"idx","isaret",d+".json"); once=set(json.load(open(f))) if os.path.exists(f) else set(); n=len(slss.words(d)); V.isaretler(d,list(range(1,n+1))); print(d,"sayfa",n,"eksikti",[p for p in range(1,n+1) if str(p) not in once][:20],round(time.time()-t,1),"sn",flush=True)
