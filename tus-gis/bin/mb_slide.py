# -*- coding: utf-8 -*-
import os,sys,json
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.join(ROOT,"bin"))
import bank_slide, mkbank
bank_slide.DECKS["MB"]=mkbank.BOOKSETS["MB"][0]
bank_slide.ALLD=[d for v in bank_slide.DECKS.values() for d in v]
out=[]
for name in sys.argv[1:]:
    qs=json.load(open(os.path.join(ROOT,"qb/banks",name+".json")))
    for k,q in enumerate(qs):
        q=dict(q); q["subj"]="MB"
        # only search the MB committee decks (4 decks) to avoid false hits in other subjects
        own=bank_slide.DECKS["MB"]
        save=bank_slide.ALLD; bank_slide.ALLD=own
        try: b=bank_slide.find_slide(q)
        finally: bank_slide.ALLD=save
        if b:
            q["slide"]=dict(deck=b[0],page=b[1],find=b[2],ctx=b[4]); q["bank"]=name; q["id"]=f"{name}#{q['n']}@{q['page']}"; out.append(q)
    print(name,len(qs),"slayt eşleşen:",len(out),flush=True)
json.dump(out,open(os.path.join(ROOT,"qb/mb_slide.json"),"w"),ensure_ascii=False)
