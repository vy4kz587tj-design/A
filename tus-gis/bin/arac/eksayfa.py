"""bir sayfanın şekil etiketlerini baştan yazar (mtime korunur, sayfanın önbelleği silinir): python3 -I eksayfa.py <deste> <sayfa> '<{"sil":[[x0,üst,x1,alt]],"ekle":[["yazı",x0,üst,x1,alt,1]]}>'"""
import sys, os, re, json, subprocess
S = "/tmp/claude-0/s/737002142336/scratchpad/"; f = "/home/user/a/tus-gis/qb/ekyazi.json"; d, p, v = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
st = os.stat(f); E = json.load(open(f, encoding="utf-8")); eski = E.get(d, {}).get(p)
open(S + "bak/ekyazi.json.%d" % int(__import__("time").time()), "w", encoding="utf-8").write(open(f, encoding="utf-8").read())
E.setdefault(d, {})[p] = v; g = f + ".y"; t = re.sub(r"\[\s+([^\[\]{}]*?)\s+\]", lambda m: "[" + re.sub(r"\s*\n\s*", " ", m.group(1)) + "]", json.dumps(E, ensure_ascii=False, indent=1)); assert json.loads(t) == E; open(g, "w", encoding="utf-8").write(t); os.replace(g, f); os.utime(f, ns=(st.st_atime_ns, st.st_mtime_ns))
print("eski:", eski); subprocess.run(["python3", "-I", S + "sayfasil.py", "%s:%s" % (d, p)])
