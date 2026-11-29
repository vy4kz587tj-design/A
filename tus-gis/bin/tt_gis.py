# -*- coding: utf-8 -*-
"""TÜMTUS sorularına ders etiketi (dönem sınırları) + GİS konu adayları. Çıktı: qb/all_tt.json, qb/cand_<DERS>.txt"""
import json, glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tt_subj import fold

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ERA = {  # (AN son, FHE son, BK son)
    'A': (10, 20, 40), 'B': (14, 32, 54), 'C': (13, 28, 46)}


def era(exam):
    y, s = exam.split('_')
    y = int(y)
    if y <= 2011:
        return 'A'
    if y < 2023 or (y == 2023 and s == 'ilkbahar'):
        return 'B'
    return 'C'


def ders_of(exam, n):
    a, f, b = ERA[era(exam)]
    return 'AN' if n <= a else 'FHE' if n <= f else 'BK' if n <= b else 'X'


GIS = {
 'AN': ('mide gaster gastric gastrica gastro duoden jejun ileum ileal ileo ileocaec colon kolon caec cekum appendi rect rektum anal anus '
        'sigmoid hepat karaciger safra bilia chole kolesist fellea pancrea pankreas dalak splen lien periton omentum omental mesenter '
        'mezenter epiploic winslow coeliac celiac colyak portal portae porta portokaval oesophag ozofag esophag pharyn farinks yutak '
        'tonsil dil lingua gloss tukuruk parotis parotid submandibul sublingual saliv agiz oral oris palat damak dis dent gingiv inguinal '
        'kasik herni fitik abdominis obliquus linea alba umbilic gobek hiatus splanchnic splanknik plexus myenteric auerbach meissner '
        'hemoroid pecten sphincter falciform teres pylor pilor cardia kardiya fundus mesocolon flexura treitz paracolic retroperiton '
        'cisterna chyli karin abdomen abdominal cholecyst ampulla vater oddi canalis analis haustra taenia caecum'),
 'FHE': ('mide gastr parietal pariyetal esas hucre zimojen chief paneth goblet kadeh kript lieberkuhn brunner villus mikrovill enterosit '
        'm hucre peyer kolon rektum ozofag dil papilla tat tomurc dis mine dentin odontoblast ameloblast sement pulpa tukuruk parotis '
        'submandibul sublingual seroz mukoz musin hepatosit kupffer ito yildiz disse sinuzoid portal lobul asinus safra bilier pankreas '
        'asiner langerhans adacik insulin glukagon somatostatin gastrin sekretin kolesistokinin cck motilin gip vip ghrelin grelin leptin '
        'istah tokluk aclik yavas dalga cajal migrating mmc peristalt segmentasyon yutma deglutisyon kusma defekasyon gastrokolik '
        'enterik miyenterik submukoz auerbach meissner sindirim emilim absorpsiyon sekresyon hcl asit pepsin intrinsik b12 kobalamin '
        'demir kalsiyum yag sindirimi misel safra tuzu enterohepatik lipaz amilaz tripsin enterokinaz disakkaridaz laktaz sglt glut5 '
        'bagirsak ince kalin barsak duodenum ileum jejunum foregut midgut hindgut on bagirsak orta bagirsak arka bagirsak rotasyon '
        'meckel omfalosel gastrosizis atrezi stenoz anuler pankreas divisum kloak urorektal hirschsprung dorsal mezenter ventral '
        'mezenter septum transversum karaciger tomurc hepatik divertikul safra kesesi bukkofaringeal stomodeum proktodeum'),
 'BK': ('glikoliz glukoneogenez glikojen glukoz fruktoz galaktoz pentoz fosfat heksoz piruvat laktat asetil koa sitrik asit krebs tca '
        'trikarboksilik siklus elektron transport oksidatif fosforilasyon atp sentaz kemiozmotik uncoupl dekupl mitokondri sitokrom '
        'koenzim q ubikinon nadh fadh nadph serbest radikal reaktif oksijen superoksit katalaz glutatyon peroksidaz antioksidan '
        'uronik glukuronat glukuronik asit sorbitol poliol yag asid beta oksidasyon karnitin keton asetoasetat hidroksibutirat '
        'lipogenez lipojenez malonil asetil koa karboksilaz yag asidi sentaz trigliserid triasilgliserol fosfolipid sfingolipid '
        'gangliozid serebrozid kolesterol hmg koa mevalonat safra asidi lipoprotein kilomikron vldl ldl hdl apo lipaz lpl eikozanoid '
        'prostaglandin tromboksan losotrien lokotrien amino asit transaminasyon aminotransferaz alt ast deaminasyon ure dongusu '
        'amonyak glutamin glutamat aspartat alanin fenilalanin tirozin triptofan histidin metionin sistein homosistein serin glisin '
        'treonin losin izolosin valin dallı zincirli lizin arginin ornitin sitrulin kreatin karnitin katekolamin serotonin melatonin '
        'histamin gaba nitrik oksit polyamin sam pürin purin pirimidin nukleotid prpp ribonukleotid redüktaz ribonukleotid urik asit gut '
        'lesch hgprt ksantin oksidaz orotik asit adenozin deaminaz timidilat dihidrofolat folat b12 tiamin riboflavin niasin pantotenik '
        'biotin piridoksal lipoik koenzim vitamin metabolizma metabolik insulin glukagon aclik tokluk aclik durumu beslenme kalori '
        'glikojen depo hastaligi von gierke pompe mcardle cori hers galaktozemi fruktoz intoleransi esansiyel fruktozuri pku fenilketonuri '
        'alkaptonuri akcaagac maple homosistinuri tirozinemi albinizm hartnup sistinuri hiperamonyemi ornitin transkarbamilaz '
        'pdh piruvat dehidrogenaz piruvat karboksilaz pepck fosfofruktokinaz pfk heksokinaz glukokinaz piruvat kinaz g6pd '
        'glukoz 6 fosfataz glikojen fosforilaz glikojen sentaz dallandirici dal yikici sindirim enzim emilim')}
GISF = {k: [fold(w) for w in v.split()] for k, v in GIS.items()}


def hits(q, d):
    t = ' ' + fold(q['stem'] + ' ' + ' '.join(q.get('o') or [])) + ' '
    t = re.sub(r'[^a-z0-9 ]', ' ', t)
    toks = t.split()
    hs = set()
    for w in GISF[d]:
        if ' ' in w:
            continue
        if len(w) <= 3:
            if w in toks:
                hs.add(w)
        elif any(x.startswith(w) for x in toks):
            hs.add(w)
    return sorted(hs)


def load_all():
    qs = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'qb/tt/*.json'))):
        ex = os.path.basename(f)[:-5]
        for q in json.load(open(f)):
            q['exam'] = ex
            qs.append(q)
    # 2026 sonbahar: q/temel.json (Sebil, 1-100)
    if not any(q['exam'] == '2026_sonbahar' for q in qs):
        for q in json.load(open(os.path.join(ROOT, 'q/temel.json'))):
            if 1 <= q['n'] <= 100:
                qs.append(dict(exam='2026_sonbahar', n=q['n'], stem=q['q'], o=q['o'], a=q['a'], regs=[], img=False))
    for q in qs:
        q['ders'] = ders_of(q['exam'], q['n'])
        q['id'] = f"{q['exam']}#{q['n']}"
    return qs


if __name__ == '__main__':
    qs = load_all()
    json.dump(qs, open(os.path.join(ROOT, 'qb/all_tt.json'), 'w'), ensure_ascii=False)
    for d in ['AN', 'FHE', 'BK']:
        sub = [q for q in qs if q['ders'] == d]
        lines = []
        nh = 0
        for q in sub:
            h = hits(q, d)
            nh += bool(h)
            st = re.sub(r'\s+', ' ', q['stem'])
            op = ' | '.join(re.sub(r'\s+', ' ', o)[:28] for o in q.get('o') or [])
            lines.append(f"{'*' if h else ' '} {q['id']:20} [{q['a']}] {st[:170]} || {op}  {{{','.join(h[:6])}}}")
        open(os.path.join(ROOT, f'qb/cand_{d}.txt'), 'w').write('\n'.join(lines))
        print(d, len(sub), 'soru,', nh, 'GİS anahtar kelimeli')
