# -*- coding: utf-8 -*-
"""TÜMTUS GİS soru bankası derleyici: sel/<ders>.txt (konu|id'ler) + sol/<ders>_tt*.py (SOL[id]) → PDF.
SS: önce komite slaytı, sonra TUS kitabı; 'f' ifadesinin en iyi eşleştiği sayfa otomatik bulunur."""
import sys, os, json, re, glob, importlib.util, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "bin"))
import tus, pdfplumber
from PIL import Image

LAB = {
 'k_an_agiz': 'Komite slaytı – 1. Ağız Anatomisi', 'k_an_tukuruk': 'Komite slaytı – 2. Tükürük Bezleri', 'k_an_dil': 'Komite slaytı – 3. Dil Anatomisi',
 'k_an_pharynx': 'Komite slaytı – 5. Pharynx', 'k_an_ozofagus': 'Komite slaytı – 6. Oesophagus', 'k_an_inguinal': 'Komite slaytı – 7. Karın Kasları ve İnguinal Kanal',
 'k_an_mide': 'Komite slaytı – 8. Mide', 'k_an_karaciger': 'Komite slaytı – 9. Karaciğer ve Safra Yolları', 'k_an_periton': 'Komite slaytı – 10. Peritoneum',
 'k_an_karin_arter': 'Komite slaytı – 11. Karın Arterleri ve Portal Dolaşım', 'k_an_bagirsak': 'Komite slaytı – 12. Bağırsaklar', 'k_an_pankreas': 'Komite slaytı – 13. Pankreas ve Dalak',
 'an_sampiyon': 'Şampiyon Anatomi (TUS kitabı)', 'an_tusem': 'TUSEM Anatomi (TUS kitabı)', 'an_tusanaliz': 'TUS Analiz Anatomi',
 'k_hi_agiz': 'Komite slaytı – Histoloji: Ağız-Dil-Dişler', 'k_hi_tukuruk': 'Komite slaytı – Histoloji: Tükürük Bezleri ve Pankreas',
 'k_hi_ozofagus_mide': 'Komite slaytı – Histoloji: Özofagus ve Mide', 'k_hi_bagirsak': 'Komite slaytı – Histoloji: İnce ve Kalın Bağırsak',
 'k_hi_kc': 'Komite slaytı – Histoloji: Karaciğer ve Safra Kesesi', 'k_em_sindirim': 'Komite slaytı – Embriyoloji: Sindirim Sisteminin Gelişimi',
 'hi_meditus': 'Meditus Fizyoloji-Histoloji-Embriyoloji', 'hi_fasttrack': 'Fast Track Histoloji',
 'k_fz_org': 'Komite slaytı – Fizyoloji: Sindirim Sisteminin Yapısı ve Organizasyonu', 'k_fz_motilite': 'Komite slaytı – Fizyoloji: GİS Motilitesi',
 'k_fz_salgi': 'Komite slaytı – Fizyoloji: Salgı İşlevleri', 'k_fz_sindirim': 'Komite slaytı – Fizyoloji: GİS\'te Sindirim',
 'k_fz_emilim': 'Komite slaytı – Fizyoloji: GİS\'te Emilim', 'k_fz_pankreas': 'Komite slaytı – Fizyoloji: Pankreas Hormonları',
 'fz_sampiyon2': 'Şampiyon Fizyoloji', 'fz_speetus': 'Speetus Fizyoloji',
 'k_bk_glikojen': 'Komite slaytı – Biyokimya: Glikojen Metabolizması', 'k_bk_kh': 'Komite slaytı – Biyokimya: Karbonhidrat Metabolizması',
 'k_bk_sas': 'Komite slaytı – Biyokimya: Sitrik Asit Siklusu', 'k_bk_uronik': 'Komite slaytı – Biyokimya: Uronik Asit Yolu',
 'k_bk_solunum': 'Komite slaytı – Biyokimya: Hücresel Solunum', 'k_bk_oksijen': 'Komite slaytı – Biyokimya: Hücresel Oksijen Kullanımı',
 'k_bk_lipit': 'Komite slaytı – Biyokimya: Lipit Metabolizması', 'k_bk_lipojenez': 'Komite slaytı – Biyokimya: Lipojenez',
 'k_bk_amino': 'Komite slaytı – Biyokimya: Amino Asit Metabolizması', 'k_bk_nukleotid': 'Komite slaytı – Biyokimya: Nükleotid Metabolizması',
 'k_mb_anaerop': 'Komite slaytı – Mikrobiyoloji: Anaerop Bakteriler', 'k_mb_anaerop_spor': 'Komite slaytı – Mikrobiyoloji: Sporlu Anaeroplar ve Spiroketler',
 'k_mb_enterik': 'Komite slaytı – Mikrobiyoloji: Enterik Bakteriler', 'k_mb_salmonella': 'Komite slaytı – Mikrobiyoloji: Salmonella ve Brucella',
 'mb_speetus': 'Speetus Mikrobiyoloji', 'mb_fasttrack': 'Fast Track Mikrobiyoloji', 'mb_sampiyon2': 'Şampiyon Mikrobiyoloji', 'mb_immun': 'Mikrobiyoloji-İmmünoloji (TUS kitabı)',
 'bk_sampiyon1': 'Şampiyon Biyokimya 1', 'bk_sampiyon2': 'Şampiyon Biyokimya 2', 'bk_tusanaliz': 'TUS Analiz Biyokimya'}
BOOKSETS = {
 'MB': (['k_mb_enterik', 'k_mb_salmonella', 'k_mb_anaerop', 'k_mb_anaerop_spor'], ['mb_speetus', 'mb_fasttrack', 'mb_sampiyon2', 'mb_immun']),
 'PN': ([], ['fz_sampiyon2', 'bk_sampiyon1']),
 'AN': (['k_an_agiz', 'k_an_tukuruk', 'k_an_dil', 'k_an_pharynx', 'k_an_ozofagus', 'k_an_inguinal', 'k_an_mide', 'k_an_karaciger', 'k_an_periton',
         'k_an_karin_arter', 'k_an_bagirsak', 'k_an_pankreas'], ['an_sampiyon', 'an_tusem', 'an_tusanaliz']),
 'HE': (['k_hi_agiz', 'k_hi_tukuruk', 'k_hi_ozofagus_mide', 'k_hi_bagirsak', 'k_hi_kc', 'k_em_sindirim'], ['hi_meditus', 'hi_fasttrack']),
 'FZ': (['k_fz_org', 'k_fz_motilite', 'k_fz_salgi', 'k_fz_sindirim', 'k_fz_emilim', 'k_fz_pankreas'], ['fz_sampiyon2', 'hi_meditus', 'fz_speetus']),
 'BK': (['k_bk_glikojen', 'k_bk_kh', 'k_bk_sas', 'k_bk_uronik', 'k_bk_solunum', 'k_bk_oksijen', 'k_bk_lipit', 'k_bk_lipojenez', 'k_bk_amino', 'k_bk_nukleotid'],
        ['bk_sampiyon1', 'bk_sampiyon2', 'bk_tusanaliz'])}
_WCACHE = {}


def words_of(book, p):
    k = (book, p)
    if k not in _WCACHE:
        with pdfplumber.open(os.path.join(tus.BOOKS, book + '.pdf')) as pdf:
            _WCACHE[k] = [w for w in pdf.pages[p - 1].extract_words() if w['text'].strip()]
    return _WCACHE[k]


def find_ss(find, subj, prefer=None, minscore=0.75):
    """find: 'ifade || ifade2'. Komite destelerinde, sonra kitaplarda en iyi sayfa."""
    parts = [x.strip() for x in find.split('||') if x.strip()]
    toks = [t for t in re.findall(r"[\wçğıöşüÇĞİÖŞÜ]+", parts[0]) if len(t) >= 3]
    terms = [(t, 2 if len(t) >= 6 else 1) for t in toks]
    decks, books = BOOKSETS[subj]
    order = ([prefer] if prefer else []) + [d for d in decks if d != prefer], books
    for group in order:
        cands = tus.search(terms, [(b + '.pdf', b) for b in group], top=8, show=1)
        best = None
        for s, b, p, _ in cands:
            b = b[:-4]
            try:
                ws = words_of(b, p)
            except Exception:
                continue
            sc = min(tus._match(ws, fp)[0] for fp in parts)
            if sc >= minscore and (best is None or sc > best[0] + 1e-9):
                best = (sc, b, p)
                if sc >= 0.999:
                    break
        if best:
            return best
    return None


def fig_crop(q):
    """Orijinal sınav sayfasından soru bölgesini (şekilli) kes."""
    regs = q.get('regs') or []
    if not regs or not regs[0][3]:
        return None
    p, col, t, b = regs[0]
    src = os.path.join(ROOT, 'qb/tumtus', q['exam'] + '.pdf')
    out = os.path.join(tus.IMG, f"fig_{q['exam']}_{q['n']}.jpg")
    if os.path.exists(out):
        return out
    with pdfplumber.open(src) as pdf:
        pg = pdf.pages[p - 1]; PW, PH = float(pg.width), float(pg.height)
    base = out[:-4] + '_raw'
    subprocess.run(['pdftoppm', '-r', '200', '-f', str(p), '-l', str(p), '-png', '-singlefile', src, base], check=True)
    im = Image.open(base + '.png'); s = im.width / PW
    x0, x1 = (0, PW / 2 + 8) if col == 0 else (PW / 2 - 8, PW)
    im = im.crop((int(x0 * s), int(max(0, t - 6) * s), int(x1 * s), int(min(PH, b + 6) * s)))
    im.convert('RGB').save(out, 'JPEG', quality=90); os.remove(base + '.png')
    return out


def exam_label(ex):
    y, s = ex.split('_')
    return f"TUS {y} {'İlkbahar' if s == 'ilkbahar' else 'Sonbahar'}"


def load_sol(pattern):
    SOL = {}
    for fn in sorted(glob.glob(os.path.join(ROOT, 'sol', pattern))):
        sp = importlib.util.spec_from_file_location(os.path.basename(fn)[:-3], fn)
        m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); SOL.update(m.SOL)
    return SOL


def build(subj, selfile, solpat, head, topic, outname, fix=None):
    Q = {q['id']: q for q in json.load(open(os.path.join(ROOT, 'qb/all_tt.json')))}
    SOL = load_sol(solpat)
    fix = fix or {}
    sections, n, miss, noss = [], 0, [], []
    for line in open(os.path.join(ROOT, 'sel', selfile)):
        if '|' not in line:
            continue
        title, ids = line.strip().split('|')
        qs = []
        for i in ids.split():
            if i not in SOL:
                miss.append(i); continue
            base, sol = Q[i], SOL[i]
            n += 1
            st = sol.get('q') or re.sub(r'[ \t]+', ' ', base['stem']).strip()
            st = re.sub(r'\s*(Bu sorunun orijinal hali.*|\(DUS.{0,3}(ta|da) sorulmaya uygun\))', '', st)
            st = re.sub(r'\n(?!\s*(I{1,3}|IV|V)\.\s)', ' ', st)
            st = re.sub(r'(?<=\S)\s+(?=(II|III|IV|V)\.\s)', '\n', st)
            st = re.sub(r'(?<=[a-zçğıöşü\)\.0-9])\s+(?=(Yukarıdaki|Bu hastada|Buna göre|Bu fetusta|Penis bölümleri|Nervus vagus|Regio epigastrica|Hem spatium|Monosakkaritlerin|Kolesistokininin|Gastrointestinal peristaltik|Yağların sindirim|Sperm))', '\n', st) if re.search(r'(^|\n)I\.\s', st) else st
            st = re.sub(r'[ \t]+', ' ', st).strip()
            opts = sol.get('o') or [re.sub(r'\s+', ' ', re.sub(r'\s*(BİLİMLERİ TESTİ.*|TESTİ\s*\d?.*|Diğer sayfaya.*|\d{4} TESTİ.*)$', '', o)).strip() for o in base['o']]
            q = dict(n=n, q=st, o=opts, a=sol.get('a') or base['a'], exp=sol['exp'], oe=sol['oe'], kod=sol.get('kod'),
                     tag=f"(Çıkmış soru – {exam_label(base['exam'])}, S{base['n']})", schema=sol.get('schema'))
            if sol.get('fig'):
                fp = fig_crop(base)
                if fp:
                    q['figimg'] = fp
            if sol.get('ss'):
                b, p, fd = sol['ss']; sol['f'] = fd
                hit = (1.0, b, p)
            elif sol.get('f'):
                hit = find_ss(sol['f'], sol.get('subj', subj), sol.get('d'))
            else:
                hit = None
            if sol.get('f'):
                if hit:
                    sc, b, p = hit
                    img, _ = tus.ss(b + '.pdf', p, sol['f'])
                    if img:
                        q['ss'] = dict(img=img, label=LAB.get(b, b), p=p, book=b)
                if not q.get('ss'):
                    noss.append(i)
            qs.append(q)
        if qs:
            sections.append((title, qs))
    print('çözümsüz:', len(miss), miss[:20]); print('SS bulunamayan:', len(noss), noss)
    path = tus.build_bank(head, topic, sections, outname)
    print(path, f"{os.path.getsize(path)/1e6:.2f} MB", n, 'soru')
    return path
