# -*- coding: utf-8 -*-
"""qb/banks/*.json içinden GİS sorularını seç, ÖSYM çıkmışlarıyla ve bankalar arası tekrarları ele → qb/bank_cand.json"""
import os, re, sys, json, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "bin"))
import tus

GIS = {
 "AN": r"agiz|oral|dudak|labium|\bdil\b|lingua|papilla|tukuruk|parotis|parotid|submandibular|sublingual|glandula|pharynx|farinks|tonsill|oesophag|ozofag|yemek borusu|"
       r"mide\b|gaster|gastric|pylor|cardia|omentum|hepar|karaciger|vesica fell|safra|choledoch|ductus (hepat|cystic)|portal|vena porta|pancreas|pankreas|dalak|splen|"
       r"duoden|jejun|ileum|ileal|caecum|appendix|colon|kolon|rectum|rektum|canalis analis|anal kanal|peritone|mesenter|inguinal|funiculus|m\. obliquus|aponevroz|"
       r"rectus abdominis|linea alba|a\. mesenterica|truncus coeliacus|a\. gastrica|a\. hepatica|a\. splenica|v\. mesenterica|diaphragma|hiatus|bursa omentalis|retroperiton|"
       r"karin duvar|karin arter|ince bagirsak|kalin bagirsak|bagirsak|hemoroid|plica|ligamentum (hepato|gastro|spleno|falciform|teres)|arteria (gastro|mesent|colica|rectalis|cystica)",
 "HE": r"villus|kript|crypt|paneth|enteroendokrin|goblet|kadeh|parietal hucre|esas hucre|chief|ana hucre|asiner|asinus|hepatosit|kupffer|sinuzoid|disse|portal (alan|ucgen)|lobul|"
       r"epitel.*(mide|bagirsak|ozofag)|mide.*epitel|brunner|peyer|m hucre|lamina propria|muscularis mukoza|submukoza|auerbach|meissner|plexus myenter|tukuruk bez|seroz|mukoz hucre|"
       r"dis (mine|dentin|sement|pulpa)|odontoblast|ameloblast|papilla (foliata|vallata|fungiformis|filiformis)|tat tomurcuk|gastrik cukur|gastric pit|bogaz|sindirim (tupu|kanal)|"
       r"foregut|midgut|hindgut|omfalosel|gastroschisis|meckel|atrezi|hirschsprung|pilor stenoz|annuler pankreas|rotasyon|ventral mezenter|dorsal mezenter|kloak|anal membran|"
       r"umbilikal herni|ozofagus atrezisi|trakeoozofageal|stenoz",
 "FZ": r"gastrik|gastrin|hcl|hidroklorik|pepsin|intrinsik faktor|sekretin|kolesistokinin|cck|\bgip\b|motilin|somatostatin|vip\b|peristalt|segmentasyon|yavas dalga|slow wave|"
       r"migre|mmc|mide bosal|gastrik bosal|ozofagus sfinkt|alt ozofagus|sfinkter|oddi|safra (tuzu|asit|sal)|pankreas (salg|enzim|sivi)|bikarbonat|tripsin|lipaz|amilaz|"
       r"emilim|absorpsiyon|miseller|sasi|kolon (fizyoloji|motilite)|defekasyon|kusma|bulanti|oral faz|sefalik faz|gastrik faz|intestinal faz|tukuruk (salg|amilaz)|"
       r"enterik sinir|myenterik|submukozal pleksus|vagovagal|akalazya|disfaji|laktoz|disakkarid|vitamin b12 emil|demir emil|kalsiyum emil|su emil|sodyum emil|glukoz emil|"
       r"glukagon|insulin|pankreas hormon|alfa hucre|beta hucre|delta hucre|inkretin|\bglp\b",
 "BK": r"glikoliz|glukoneogenez|glikojen|pentoz|uronik|fruktoz|galaktoz|sorbitol|krebs|sitrik asit|sitrat|etz|elektron transport|oksidatif fosforilasyon|oksidatif fosfor|serbest radikal|ros\b|"
       r"yag asid|beta[- ]oksidasyon|keton|lipoliz|lipojenez|kolesterol|lipoprotein|ldl|hdl|vldl|sasi|apo[ab]|fosfolipid|sfingolipid|eikozanoid|prostaglandin|"
       r"amino asit|ure dongusu|amonyak|transaminasyon|fenilketon|alkapton|homosistin|tirozin|triptofan|nukleotid|purin|pirimidin|ürik|urik|gut\b|lesch|orotik|"
       r"insulin|glukagon|aclik|toklk|diyabet|alkol|etanol|safra asit|pankreas enzim|tripsin",
}
SYN = {"BK": "AN"}


def ftxt(q): return tus.fold(q["stem"] + " " + " ".join(q["o"]))


def toks(s): return {w for w in re.findall(r"[a-z0-9]{4,}", tus.fold(s))}


def subject_of(q, bankname):
    t = ftxt(q); pref = bankname[:2].upper()
    hits = {k: len(re.findall(v, t)) for k, v in GIS.items()}
    if pref in ("AN", "BK", "FZ") and hits.get(pref, 0) >= 1:
        if pref == "AN" and hits["HE"] > hits["AN"] + 1: return "HE"
        return pref
    if pref == "TB":
        k = max(hits, key=lambda x: hits[x]); return k if hits[k] >= 2 else None
    return None


def main():
    osym = json.load(open(os.path.join(ROOT, "qb/all_tt.json")))
    osym_t = [toks(q["stem"] + " " + " ".join(q["o"])) for q in osym]
    seen = []; out = []; stat = {}
    CUT = re.compile(r"\s+(?:[A-E]\s*(?:seçeneği|şıkkı|ve\s*[A-E]\s*seçenek)|\*\s|•\s).*$", re.S)
    for f in sorted(glob.glob(os.path.join(ROOT, "qb/banks/*.json"))):
        name = os.path.basename(f)[:-5]
        for q in json.load(open(f)):
            if q["o"] and CUT.search(q["o"][-1]):
                q["exp"] = (CUT.search(q["o"][-1]).group(0).strip() + " " + q["exp"]).strip(); q["o"][-1] = CUT.sub("", q["o"][-1]).strip()
            sub = subject_of(q, name)
            if not sub: continue
            t = toks(q["stem"] + " " + " ".join(q["o"]))
            if len(t) < 5: continue
            dup = None
            for i, ot in enumerate(osym_t):
                if len(t & ot) / max(1, len(t | ot)) >= 0.62: dup = "osym:" + osym[i]["id"]; break
            if dup: stat[name + "_osym"] = stat.get(name + "_osym", 0) + 1; continue
            if any(len(t & s) / max(1, len(t | s)) >= 0.62 for s in seen): stat[name + "_dup"] = stat.get(name + "_dup", 0) + 1; continue
            seen.append(t); q = dict(q); q["subj"] = sub; q["bank"] = name; q["id"] = f"{name}#{q['n']}@{q['page']}"
            out.append(q); stat[name] = stat.get(name, 0) + 1
    json.dump(out, open(os.path.join(ROOT, "qb/bank_cand.json"), "w"), ensure_ascii=False)
    for k in sorted(stat): print(k, stat[k])
    from collections import Counter
    print(Counter(q["subj"] for q in out), len(out))


if __name__ == "__main__":
    main()
