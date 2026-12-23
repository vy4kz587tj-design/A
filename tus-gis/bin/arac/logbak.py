"""hat kayıtlarının özeti: python3 -I logbak.py isci1 isci2 ... → her deste için kısa satır, yalnız sorunlu ayrıntı"""
import sys,re
for a in sys.argv[1:]:
    try: L=open("/tmp/claude-0/s/737002142336/scratchpad/hatlog/%s.log"%a,encoding="utf-8").read().split("\n")
    except OSError: continue
    print("==",a)
    for l in L:
        if re.search(r"okunmayan [1-9]|kaybolan yazı: [1-9]|farklı [1-9]|Traceback|Error|EKSİK|!!|HAT BIT|sn$|sorunlu [1-9]|kayıplı slayt [1-9]|False\)",l) or l.startswith("   s") and "blok" not in l: print(l.rstrip()[:330])
