# -*- coding: utf-8 -*-
"""TÜMTUS sınav kitapçıklarından (ÖSYM, 2 sütun) Temel Tıp Bilimleri sorularını çıkarır.
Kullanım: python3 -I tt_parse.py <exam.pdf> <out.json>
Çıktı: [{exam, n, stem, o[5], a, loc:[[page,col,top,bottom],...], img}]"""
import sys, re, json
import numpy as np
import pdfplumber

KEYRE = re.compile(r'(?<![\d.])(\d{1,3})\s*[\.\-]\s*([A-E]|İPTAL|İptal|iptal|IPTAL)(?![A-Za-zÇĞİÖŞÜçğıöşü])')
NOISE = [re.compile(p, re.I) for p in [
    r'Diğer sayfaya geçiniz', r'\bTTBT\b', r'\bKTBT\b', r'^\s*[AB]\s*$', r'^\s*\d{1,3}\s*$',
    r'TUS\s*(İlkbahar|Sonbahar|\d\.\s*Dönem)', r'\d{4}\s*-\s*TUS', r'^\s*\d{4}-[AB]-', r'Tusdata', r'www\.',
    r'DUS.{0,3}da sorulmaya uygun', r'Orijinal Sorular', r'yayın hakkını', r'^\s*TEMEL (TIP )?BİLİMLER(İ)? TESTİ\s*\d?\s*$',
    r'^\s*KLİNİK (TIP )?BİLİMLER(İ)? TESTİ\s*\d?\s*$', r'Bu testte', r'cevap kâğıdı', r'^\s*A KİTAPÇIĞI\s*$',
    r'^\s*\d-\d{8}-', r'Ölçme, Seçme', r'^\s*Soru\s*Kitapçığı', r'^\s*SORU KİTAPÇIĞI', r'^\s*\.{5,}\s*$']]


def is_noise(t):
    return any(p.search(t) for p in NOISE)


def lines_of(words, gap=7.0):
    words = sorted(words, key=lambda w: (w['top'], w['x0']))
    groups = []
    for w in words:
        if groups and abs(w['top'] - groups[-1]['top']) <= 2.8:
            groups[-1]['ws'].append(w)
        else:
            groups.append({'top': w['top'], 'ws': [w]})
    out = []
    for g in groups:
        ws = sorted(g['ws'], key=lambda w: w['x0'])
        s, prev = '', None
        for w in ws:
            if prev is not None:
                s += '   ' if (w['x0'] - prev['x1']) > gap else ' '
            s += w['text']
            prev = w
        out.append(dict(top=min(w['top'] for w in ws), bottom=max(w['bottom'] for w in ws),
                        x0=ws[0]['x0'], x1=ws[-1]['x1'], text=s))
    return out


def gutter(page, words):
    W = float(page.width)
    body = [w for w in words if 50 < w['top'] < float(page.height) - 40]
    if len(body) < 20:
        return None
    cov = np.zeros(int(W) + 2)
    for w in body:
        cov[int(max(0, w['x0'])):int(min(W, w['x1'])) + 1] += 1
    lo, hi = int(W * 0.38), int(W * 0.62)
    seg = cov[lo:hi]
    m = seg.min()
    if m > 3:
        return None
    best, start = (0, 0), None
    for i, v in enumerate(list(seg) + [m + 1]):
        if v == m and start is None:
            start = i
        if v != m and start is not None:
            if i - start > best[1] - best[0]:
                best = (start, i)
            start = None
    return lo + (best[0] + best[1]) / 2.0


NUMTOK = re.compile(r'^\d{1,3}\.$')


def page_stream(page, pno):
    words = page.extract_words(x_tolerance=1.5, y_tolerance=2.5, keep_blank_chars=False, use_text_flow=False)
    W = float(page.width)
    # sağ sütunun soru numaraları oluğa sarkar: oluğu bulurken onları dışarıda bırak
    hang = [w for w in words if NUMTOK.match(w['text']) and W * 0.40 < w['x0'] < W * 0.60]
    rest = [w for w in words if w not in hang]
    g = gutter(page, rest)
    if g is None:
        cols = [words]
    else:
        left = [w for w in rest if (w['x0'] + w['x1']) / 2 < g]
        right = [w for w in rest if (w['x0'] + w['x1']) / 2 >= g] + hang
        cols = [left, right]
    out = []
    for ci, ws in enumerate(cols):
        for L in lines_of(ws):
            if is_noise(L['text']):
                continue
            L.update(page=pno, col=ci, gx=g)
            out.append(L)
    return out, words


OPT = re.compile(r'(?:(?<=\s)|^)([A-E])\)\s?')


def split_opts(text):
    first_a = None
    for m in OPT.finditer(text):
        if m.group(1) == 'A':
            first_a = m
            break
    if not first_a:
        return None
    found = {}
    for m in OPT.finditer(text, first_a.start()):
        L = m.group(1)
        if L not in found:
            found[L] = m
    if len(found) < 5:
        return None
    order = sorted(found.values(), key=lambda m: m.start())
    stem = text[:first_a.start()].strip()
    opts = {}
    for i, m in enumerate(order):
        end = order[i + 1].start() if i + 1 < len(order) else len(text)
        opts[m.group(1)] = re.sub(r'\s+', ' ', text[m.end():end]).strip()
    return stem, [opts[L] for L in 'ABCDE']


def clean_stem(s):
    s = re.sub(r'-\n(?=[a-zçğıöşü])', '', s)  # satır sonu tirelemesi
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r' *\n *', '\n', s)
    return s.strip()


def read_keys(pdf):
    """Önce cevap anahtarlarını oku: (keyT, tcount, key_pages)."""
    keyT, tcount, kps, sect = {}, None, [], 'T'
    for i, page in enumerate(pdf.pages):
        txt = page.extract_text() or ''
        up = txt.upper()
        ms = [(int(n), a.upper().replace('İ', 'I')) for n, a in KEYRE.findall(txt)]
        if len(ms) < 25:
            if re.search(r'KTBT|KLİNİK TIP BİLİMLERİ TESTİ|KLİNİK BİLİMLER TESTİ', up):
                sect = 'K'
            continue
        kps.append(i + 1)
        hasT, hasK = 'TEMEL' in up, ('KLİNİK' in up or 'KLINIK' in up)
        mx = max(n for n, _ in ms)
        if hasT and hasK and mx > 150:          # birleşik: 1-120/121-240 ya da 1-100/101-200
            half = 120 if mx > 200 else 100
            tcount = half
            for n, a in ms:
                if n <= half:
                    keyT.setdefault(n, a)
        elif (hasT and not hasK) or (not hasT and not hasK and sect == 'T' and not keyT):
            for n, a in ms:
                keyT.setdefault(n, a)
            tcount = max(keyT)
        sect = 'K'
    return keyT, tcount, kps


def parse(pdf_path, exam):
    pdf = pdfplumber.open(pdf_path)
    keyT, tcount, kps = read_keys(pdf)
    sect, streams = 'T', []
    for i, page in enumerate(pdf.pages):
        if (i + 1) in kps:
            sect = 'K'
            continue
        bx0, bt, bx1, bb = page.bbox
        top_txt = (page.crop((bx0, bt, bx1, bt + (bb - bt) * 0.16)).extract_text() or '').upper()
        if re.search(r'KTBT|KLİNİK TIP BİLİMLERİ TESTİ|KLİNİK BİLİMLER TESTİ', top_txt):
            sect = 'K'
        if sect != 'T':
            continue
        st, words = page_stream(page, i + 1)
        imgs = [(im['x0'], im['top'], im['x1'], im['bottom']) for im in page.images
                if 25 < (im['x1'] - im['x0']) < float(page.width) * 0.8 and 25 < (im['bottom'] - im['top']) < float(page.height) * 0.8]
        streams.append((i + 1, st, imgs, float(page.width)))
    qs, cur, expect = [], None, 1
    lim = tcount or 120
    for pno, st, imgs, W in streams:
        for L in st:
            m = re.match(r'^(\d{1,3})\s*\.\s*(.*)$', L['text'])
            if m and expect <= lim:
                k = m.group(1)
                ok = int(k) == expect or (len(k) >= 2 and str(expect).endswith(k) and int(k) != expect - 1)
                if not ok and int(k) == expect + 1 and cur is not None and len(set(re.findall(r'(?:(?<=\s)|^)([A-E])\)', '\n'.join(cur['lines'])))) == 5:
                    expect += 1      # bir soru numarası kayıp: atla
                    ok = True
                if ok:
                    m = (m, None)
            if m and isinstance(m, tuple) and expect <= lim:
                m = m[0]
                cur = dict(n=expect, lines=[m.group(2)] if m.group(2).strip() else [], loc=[])
                qs.append(cur)
                expect += 1
            elif cur is None:
                continue
            elif m and int(m.group(1)) == expect and expect > lim:
                cur = None
                continue
            else:
                cur['lines'].append(L['text'])
            cur['loc'].append([L['page'], L['col'], round(L['top'], 1), round(L['bottom'], 1)])
    out = []
    for q in qs:
        text = clean_stem('\n'.join(q['lines']))
        so = split_opts(text)
        regs = {}
        for p, c, t, b in q['loc']:
            regs.setdefault((p, c), [t, b])
            regs[(p, c)][0] = min(regs[(p, c)][0], t)
            regs[(p, c)][1] = max(regs[(p, c)][1], b)
        img = False
        for pno, st, imgs, W in streams:
            for (p, c), (t, b) in regs.items():
                if p != pno:
                    continue
                gx = next((L['gx'] for L in st if L['col'] == c), None)
                for (x0, y0, x1, y1) in imgs:
                    cx = (x0 + x1) / 2
                    in_col = gx is None or (cx < gx if c == 0 else cx >= gx)
                    if in_col and y0 < b + 30 and y1 > t - 5:
                        img = True
        rec = dict(exam=exam, n=q['n'], regs=[[p, c, t, b] for (p, c), (t, b) in regs.items()], img=img)
        rec['stem'], rec['o'] = so if so else (text, [])
        a = keyT.get(q['n'])
        rec['a'] = 'IPTAL' if a and a.startswith('IPTAL') else a
        out.append(rec)
    return out, kps


if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    exam = re.sub(r'\.pdf$', '', src.split('/')[-1])
    qs, kp = parse(src, exam)
    json.dump(qs, open(dst, 'w'), ensure_ascii=False, indent=0)
    nop = sum(1 for q in qs if len(q['o']) != 5)
    noa = sum(1 for q in qs if not q['a'])
    print(f"{exam}: {len(qs)} soru, şıksız {nop}, anahtarsız {noa}, görselli {sum(q['img'] for q in qs)}, anahtar sayfaları {kp}")
