"""destenin tek satırlık kesitlerinin yerini yazar (üretmeden): python3 -I seritler.py <deste>... → $S/serit/<deste>.json [[sayfa,a0,üst,a1,alt]...]"""
import sys, os, json; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import vektor, klasik
S="/tmp/claude-0/s/737002142336/scratchpad/serit/"; os.makedirs(S,exist_ok=True)
class Bitti(Exception): pass
for d in sys.argv[1:]:
    def gom(yol,deck,cikti=None,on="SL",serit=()): json.dump([list(v) for v in serit],open(S+deck+".json","w")); print(deck,len(serit),flush=True); os.path.exists(yol) and os.remove(yol); raise Bitti
    vektor.gom=gom
    if hasattr(klasik,"vektor"): klasik.vektor.gom=gom
    try: klasik.build(d)
    except Bitti: pass
