# -*- coding: utf-8 -*-
"""Sınav içindeki soruları ders sırasına göre böler (Anatomi, Histo-Embriyo, Fizyoloji, Biyokimya, Mikro, Pato, Farma).
Anahtar kelime puanı + sıralı bölütleme (DP). Çıktı: her soruya 'ders' alanı yazar."""
import sys, json, glob, os, re, unicodedata

SUBJ = ['AN', 'HE', 'FZ', 'BK', 'MB', 'PA', 'FA']


def fold(s):
    s = s.replace('İ', 'i').replace('I', 'ı').lower()
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return s.replace('ı', 'i')


KW = {
 'AN': ('arteria a. nervus n. vena v. musculus m. lig. ligamentum fossa foramen canalis regio plexus ganglion nucleus gyrus sulcus fissura '
        'processus tuberculum articulatio trigonum truncus ramus recessus glandula ductus cavitas bursa fascia septum lobus cortex os ossis '
        'tendo membrana spatium hiatus vagina radix cornu corpus pars margo facies inerve innervasyon zedelen felc kirig kirik palpe komsu '
        'lenf dugum drene dali seyreder gecer anastomoz kasinin siniri sinir kasi duyu kaybi hareket kaybi abduksiyon adduksiyon fleksiyon '
        'ekstansiyon rotasyon tendon eklem kemik hiza izdusum lumbal servikal torakal cranii'),
 'HE': ('epitel hucresi hucreleri doku histoloj embriy hafta gelisim turev koken mezoderm endoderm ektoderm noral krista somit plasenta '
        'trofoblast kikirdak bag dokusu lamina mikroskop boya organel desmozom bagl kompleks kollajen sitoplazma granul paneth goblet kupffer '
        'sertoli leydig osteoklast osteoblast kondrosit fibroblast mast makrofaj astrosit oligodendrosit schwann villus kript bez bezi '
        'odontoblast ameloblast blastosist zigot gastrulasyon notokord faringeal kese yarik arkus primordiyal germ'),
 'FZ': ('potansiyel membran iyon kanali depolarizasyon repolarizasyon esik akson sinaps basinc akim direnc debi kompliyans ventilasyon '
        'perfuzyon difuzyon oksijen po2 pco2 ph asidoz alkaloz filtrasyon glomerul klirens tubul hormon salgi salgisi uyari refleks '
        'kasilma kalp ekg ses uyku termoreg egzersiz artar azalir artis azalma plazma osmolarite hacim fizyoloj sempatik parasempatik '
        'reseptor ileti motor noron retina koklea vestibul'),
 'BK': ('enzim sentez metabol koenzim kofaktor vitamin amino asit yag asid lipid lipit kolesterol lipoprotein glikoliz glukoneogenez '
        'glikojen glukoz piruvat laktat asetil koa atp nadh nadph fad elektron mitokondri ure keton purin pirimidin nukleotid dna rna gen '
        'replikasyon transkripsiyon translasyon mutasyon polimeraz kinaz fosforilasyon hemoglobin hem porfiri bilirubin eksikligi birikimi '
        'lizozomal depo molekul substrat km vmax camp g protein sinyal reaksiyon ester fosfat sulfat biyokimya kodon intron ekzon histon'),
 'MB': ('bakteri virus viral mantar fung parazit protozoon helmint enfeksiyon etken kultur besiyeri gram aside direncli spor toksin antijen '
        'antikor immun immunoglobulin ig kompleman t hucre b hucre mhc hla sitokin interlokin asi seroloj pcr dezenfeksiyon sterilizasyon '
        'staphylococcus streptococcus escherichia salmonella shigella clostridium mycobacterium neisseria haemophilus pseudomonas candida '
        'aspergillus plasmodium leishmania toxoplasma giardia entamoeba echinococcus taenia hiv hbv hcv hepatit herpes influenza rotavirus '
        'norovirus adenovirus polio virusu bakterisi lenfosit kemokin fagosit'),
 'PA': ('tumor tumoru karsinom sarkom lenfoma losemi neoplaz metastaz histopatoloj biyopsi mikroskopik makroskopik lezyon nekroz apoptoz '
        'inflamasyon granulom amiloid hiperplazi metaplazi displazi atrofi hipertrofi adenom onkogen supresor patogenez morfoloj '
        'immunohistokimya glomerulonefrit siroz ulser polip kanser malign benign olgu yasindaki hasta hastalik sendrom kitle'),
 'FA': ('ilac ilaci ilaclar tedavi tedavisinde kullanilan kullanilir etki mekanizmasi yan etki advers toksisite doz yari omur yarilanma '
        'biyoyararlanim agonist antagonist inhibitoru bloker blokor zehirlenme antidot kontrendike etkilesim olol pril sartan dipin statin '
        'azol mab nib mycin micin sillin floksasin vir prazol tidin zepam barbital kain uronyum kurin semid tiazid parin aban gatran farmako'),
}
KWF = {k: [fold(w) for w in v.split()] for k, v in KW.items()}


def score(q):
    t = ' ' + fold(q['stem'] + ' ' + ' '.join(q.get('o') or [])) + ' '
    t = re.sub(r'[^a-z0-9. ]', ' ', t)
    toks = t.split()
    out = []
    for k in SUBJ:
        s = 0.0
        for w in KWF[k]:
            if len(w) <= 3:
                s += sum(1 for x in toks if x == w)
            else:
                s += sum(1 for x in toks if x.startswith(w))
        out.append(s)
    tot = sum(out) + 1e-6
    return [x / tot for x in out]


def segment(qs):
    import math
    n = len(qs)
    S = [score(q) for q in qs]
    NEG = -1e18
    best = [[NEG] * 7 for _ in range(n)]
    back = [[0] * 7 for _ in range(n)]
    best[0][0] = S[0][0]
    for i in range(1, n):
        for k in range(7):
            stay = best[i - 1][k]
            move = best[i - 1][k - 1] if k > 0 else NEG
            if stay >= move:
                best[i][k], back[i][k] = stay + S[i][k], k
            else:
                best[i][k], back[i][k] = move + S[i][k], k - 1
    k, lab = 6, [0] * n
    for i in range(n - 1, -1, -1):
        lab[i] = k
        k = back[i][k]
    return [SUBJ[x] for x in lab], S


if __name__ == '__main__':
    for f in sorted(glob.glob(sys.argv[1] + '/*.json')):
        qs = json.load(open(f))
        if not qs:
            continue
        lab, S = segment(qs)
        for q, l in zip(qs, lab):
            q['ders'] = l
        json.dump(qs, open(f, 'w'), ensure_ascii=False, indent=0)
        cnt = {s: lab.count(s) for s in SUBJ}
        firsts = {s: lab.index(s) + 1 for s in SUBJ if s in lab}
        print(f"{os.path.basename(f)[:-5]:14} " + ' '.join(f"{s}:{firsts.get(s,'-')}-{firsts.get(s,0)+cnt[s]-1}({cnt[s]})" for s in SUBJ))
