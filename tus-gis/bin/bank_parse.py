# -*- coding: utf-8 -*-
"""Soru bankası PDF'lerinden (metin katmanlı ya da OCR klasörlü) soru blokları çıkarır → qb/banks/<ad>.json
Her kayıt: {bank, n, stem, o[5], a, exp, page}. Sütunları ayırır, 'Doğru cevap' / 'CEVAP:' kalıplarını tanır."""
import os, re, sys, json, glob
import pdfplumber
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QB = os.path.join(ROOT, "qb"); OUTD = os.path.join(QB, "banks"); os.makedirs(OUTD, exist_ok=True)

ANS = re.compile(r"^\s*(?:Do\S{1,4}ru\s*cevap|DO\S{1,4}RU\s*CEVAP|Cevap|CEVAP|Yan[ıi]t|YANIT)\s*[:：;]?\s*\(?\s*([A-E])\s*\)?", re.I)
QST = re.compile(r"^\s*(\d{1,3})\s*[\.\)]\s+(\S.*)$")
OPT = re.compile(r"^\s*\(?([A-E])\s*[\)\.]\s*(.*)$")


def page_lines(page):
    """sayfayı okuma sırasına göre satırlara çevir (iki sütunluysa sol, sonra sağ)"""
    try: page = page.dedupe_chars(tolerance=1.2)
    except Exception: pass
    words = [w for w in page.extract_words(keep_blank_chars=False, use_text_flow=False) if w["text"].strip()]
    if not words: return []
    W = float(page.width); mid = W / 2
    cross = sum(1 for w in words if w["x0"] < mid - 6 and w["x1"] > mid + 6)
    two = cross / max(1, len(words)) < 0.03 and sum(1 for w in words if w["x0"] > mid + 6) > 20
    cols = [(0, mid), (mid, W)] if two else [(0, W)]
    out = []
    for x0, x1 in cols:
        ws = [w for w in words if (w["x0"] + w["x1"]) / 2 >= x0 and (w["x0"] + w["x1"]) / 2 < x1]
        ws.sort(key=lambda w: (round(w["top"] / 3), w["x0"]))
        cur, ly = [], None
        for w in ws:
            if ly is not None and abs(w["top"] - ly) > 3.5:
                out.append(" ".join(t["text"] for t in cur)); cur = []
            cur.append(w); ly = w["top"] if not cur[:-1] else ly
        if cur: out.append(" ".join(t["text"] for t in cur))
    return out


def blocks_from_lines(lines, bank, page_of):
    qs, cur = [], None
    def flush():
        nonlocal cur
        if cur: qs.append(cur); cur = None
    for idx, ln in enumerate(lines):
        ln = ln.strip()
        ln = re.sub(r"^[∅θ√ØΘ☐□✓✔×x]\s*(?=\(?[A-E][\)\.])", "", ln)
        if re.fullmatch(r"[∅θ√ØΘ☐□✓✔×]+", ln): continue
        if not ln: continue
        pg = page_of[idx]
        m = QST.match(ln)
        a = ANS.match(ln)
        if m and not a and (cur is None or cur.get("state") in ("exp", "opts") or True):
            n = int(m.group(1))
            looks_q = len(m.group(2)) > 12 or m.group(2).endswith("?")
            if looks_q and (cur is None or cur["state"] != "stem" or True):
                if cur is None or n != cur["n"]:
                    flush(); cur = dict(bank=bank, n=n, stem=m.group(2), o=[], a=None, exp="", page=pg, state="stem"); continue
        if cur is None: continue
        if a and cur["a"] is None:
            cur["a"] = a.group(1).upper(); cur["state"] = "exp"
            rest = ANS.sub("", ln).strip(" :-")
            if rest: cur["exp"] += rest + " "
            continue
        o = OPT.match(ln)
        if cur["state"] in ("stem", "opts") and not o:
            tail = re.match(r"^(.*\S)\s+([A-E])\)\s*$", ln)          # "Zona orbicularis E)" — etiket satır sonunda
            if tail and "ABCDE".index(tail.group(2)) == len(cur["o"]) and cur["o"] is not None and len(cur["o"]) >= 1:
                cur["o"].append(tail.group(1)); cur["state"] = "opts"; continue
        if cur["state"] in ("stem", "opts") and o and "ABCDE".index(o.group(1)) == len(cur["o"]):
            cur["o"].append(o.group(2)); cur["state"] = "opts"; continue
        if cur["state"] == "stem": cur["stem"] += " " + ln
        elif cur["state"] == "opts":
            if cur["o"]: cur["o"][-1] += " " + ln
        else: cur["exp"] += ln + " "
    flush()
    ok = []
    for q in qs:
        if len(q["o"]) == 5 and q["a"]:
            q["stem"] = re.sub(r"\s+", " ", q["stem"]).strip(); q["exp"] = re.sub(r"\s+", " ", q["exp"]).strip()
            q["o"] = [re.sub(r"\s+", " ", o).strip() for o in q["o"]]; q.pop("state", None); ok.append(q)
    return ok


def parse_pdf(name):
    pdf_path = os.path.join(QB, name + ".pdf"); lines, page_of = [], []
    ocrd = os.path.join(QB, "ocrb", name)
    if os.path.isdir(ocrd) and glob.glob(ocrd + "/*.txt"):
        for f in sorted(glob.glob(ocrd + "/*.txt")):
            pg = int(os.path.basename(f)[:-4])
            for l in open(f, encoding="utf-8", errors="ignore").read().splitlines():
                lines.append(l); page_of.append(pg)
    else:
        with pdfplumber.open(pdf_path) as pdf:
            for i, pg in enumerate(pdf.pages, 1):
                try: ls = page_lines(pg)
                except Exception: ls = []
                lines += ls; page_of += [i] * len(ls)
    qs = blocks_from_lines(lines, name, page_of)
    json.dump(qs, open(os.path.join(OUTD, name + ".json"), "w"), ensure_ascii=False)
    return qs


if __name__ == "__main__":
    for n in sys.argv[1:]:
        q = parse_pdf(n); print(n, len(q), "soru", flush=True)
