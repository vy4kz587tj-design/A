# -*- coding: utf-8 -*-
"""Parser for clean question PDFs with answer key at end (Paranazal, Thorax, etc.)
Format: numbered questions 1-30, options A-E, answer key page, explanations."""
import os, re, sys, json
import pdfplumber
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QB = os.path.join(ROOT, "qb"); OUTD = os.path.join(QB, "banks"); os.makedirs(OUTD, exist_ok=True)

ANS_KEY = re.compile(r'(\d{1,3})\s*[\.\):–—-]?\s*(?:Cevap\s+)?([A-E])\b')
QST = re.compile(r'(?:^|\n)\s*(\d{1,3})\s*[\.\)]\s*')
OPT = re.compile(r'\n\s*([A-E])\s*[\)\.]\s*')


def parse_clean(name):
    pdf = pdfplumber.open(os.path.join(QB, name + ".pdf"))
    all_text = ""
    for pg in pdf.pages:
        t = pg.extract_text() or ""
        all_text += t + "\n"
    pdf.close()

    cevap_idx = None
    for m in re.finditer(r'(?i)cevap\s+anahtar\S*\s*\n', all_text):
        after = all_text[m.end():m.end()+200]
        if re.search(r'\b\d+[\.\s]+[A-E]\b', after):
            cevap_idx = m; break
    if not cevap_idx:
        tbl = re.search(r'\n\s*1\s+[A-E]\s+2\s+[A-E]\s+3\s+[A-E]', all_text)
        if tbl: cevap_idx = tbl
    if not cevap_idx:
        for m in re.finditer(r'(?i)açıklama(?:lı)?\s+(?:çözüm|cevap)', all_text):
            cevap_idx = m; break
    if not cevap_idx:
        print(f"{name}: no answer key found"); return []

    q_text = all_text[:cevap_idx.start()]
    ans_text = all_text[cevap_idx.start():]

    answers = {}
    for m in ANS_KEY.finditer(ans_text):
        n = int(m.group(1))
        if 1 <= n <= 300:
            answers[n] = m.group(2)

    exps = {}
    for m in re.finditer(r'(\d{1,3})\s*[\.\)]\s*(?:Cevap\s+)?([A-E])\s*[–—-]?\s*(.*?)(?=\n\s*\d{1,3}\s*[\.\)]\s*(?:Cevap\s+)?[A-E]|\Z)', ans_text, re.S):
        n = int(m.group(1))
        exps[n] = re.sub(r'\s+', ' ', m.group(3)).strip()[:600]

    parts = QST.split(q_text)
    qs = []
    i = 1
    while i < len(parts) - 1:
        n = int(parts[i])
        body = parts[i + 1]
        opt_parts = OPT.split(body)
        stem = re.sub(r'\s+', ' ', opt_parts[0]).strip()
        opts = []
        for j in range(1, len(opt_parts) - 1, 2):
            opts.append(re.sub(r'\s+', ' ', opt_parts[j + 1]).strip())
        if len(opts) >= 5:
            opts = opts[:5]
        a = answers.get(n)
        if len(opts) == 5 and a:
            exp = exps.get(n, "")
            ai = "ABCDE".index(a)
            oe = []
            for k in range(5):
                if k == ai:
                    oe.append(f"Doğru. {opts[k]}.")
                else:
                    oe.append(f"Yanlış. Doğru yanıt {a}) {opts[ai][:90]}.")
            qs.append(dict(bank=name, n=n, stem=stem, o=opts, a=a, exp=exp, oe=oe, page=n))
        i += 2

    json.dump(qs, open(os.path.join(OUTD, name + ".json"), "w"), ensure_ascii=False)
    return qs


if __name__ == "__main__":
    for n in sys.argv[1:]:
        q = parse_clean(n)
        print(f"{n}: {len(q)} soru")
