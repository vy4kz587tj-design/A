"""ekyazi.json'a etiket ekleme (biçim ve mtime korunur): ekle(deste, sayfa, sil, etiketler, birlestir)"""
import json,os,re
F="/home/user/a/tus-gis/qb/ekyazi.json"
def ekle(d,p,sil,L,ustune=False):
    st=os.stat(F); E=json.load(open(F,encoding="utf-8")); k=E.setdefault(d,{}); eski=k.get(str(p),{}) if ustune else {}
    n={}; s=eski.get("sil",[])+sil; e=eski.get("ekle",[])+L
    if s: n["sil"]=s
    if e: n["ekle"]=e
    k[str(p)]=n; t=re.sub(r"\[\s+([^\[\]{}]*?)\s+\]",lambda m:"["+re.sub(r"\s*\n\s*"," ",m.group(1))+"]",json.dumps(E,ensure_ascii=False,indent=1)); assert json.loads(t)==E
    open(F+".y","w",encoding="utf-8").write(t); os.replace(F+".y",F); os.utime(F,ns=(st.st_atime_ns,st.st_mtime_ns))
