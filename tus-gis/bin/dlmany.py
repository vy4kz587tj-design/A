import json,subprocess,re
from concurrent.futures import ThreadPoolExecutor
L=json.load(open('dl_all/list.json'))
def go(x):
    i,t=x
    out='dl_all/'+re.sub(r'[^\w\-. ()İıŞşĞğÜüÖöÇç]','_',t)[:120]
    if not out.lower().endswith('.pdf'): out+='.pdf'
    r=subprocess.run(['bash','bin/dl.sh',i,out],capture_output=True,text=True)
    print((r.stdout.strip() or r.stderr.strip())[-160:],flush=True)
with ThreadPoolExecutor(6) as ex: list(ex.map(go,L))
print("ALLDONE",flush=True)
