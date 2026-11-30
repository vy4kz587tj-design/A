# -*- coding: utf-8 -*-
"""Agresif soru bankası parser: cevap satırı olmayan formatları da yakalar.
bank_parse.py'nin yakalayamadığı kitapları parse eder."""
import os, re, sys, json, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTD = os.path.join(ROOT, "qb", "banks"); os.makedirs(OUTD, exist_ok=True)

QST = re.compile(r"^\s*(\d{1,3})\s*[\.\)]\s+(\S.{8,})$")
OPT = re.compile(r"^\s*\(?([A-EGÇ©])\s*[\)\.]\s*(.+)")
ANS = re.compile(r"Do[gğ]ru\s+cevap\s*[:：;]?\s*([A-E])", re.I)
ANS2 = re.compile(r"(?:Cevap|CEVAP|Yan[ıi]t|YANIT)\s*[:：;]?\s*\(?\s*([A-E])\s*\)?", re.I)
MARKED = re.compile(r"[✓✔☑✅⊕⊗●◉★☆►]")


def load_lines(name):
    ocrdir = os.path.join(ROOT, "qb/ocrb", name)
    lines, page_of = [], []
    if os.path.isdir(ocrdir) and glob.glob(ocrdir + "/*.txt"):
        for f in sorted(glob.glob(ocrdir + "/*.txt")):
            pg = int(os.path.basename(f)[:-4])
            for l in open(f, encoding="utf-8", errors="ignore").read().splitlines():
                lines.append(l); page_of.append(pg)
    else:
        import pdfplumber
        pdf_path = os.path.join(ROOT, "qb", name + ".pdf")
        with pdfplumber.open(pdf_path) as pdf:
            for i, pg in enumerate(pdf.pages, 1):
                try:
                    words = pg.extract_words(keep_blank_chars=False, use_text_flow=False)
                    words.sort(key=lambda w: (round(w["top"] / 3), w["x0"]))
                    cur, ly = [], None
                    for w in words:
                        if ly is not None and abs(w["top"] - ly) > 3.5:
                            lines.append(" ".join(t["text"] for t in cur)); page_of.append(i); cur = []
                        cur.append(w); ly = w["top"]
                    if cur: lines.append(" ".join(t["text"] for t in cur)); page_of.append(i)
                except Exception:
                    pass
    return lines, page_of


def fix_opt_letter(raw, idx):
    letter = raw.upper()
    if letter == "G": letter = "C"
    if letter == "Ç": letter = "C"
    if letter == "©": letter = "C"
    expected = "ABCDE"[idx] if idx < 5 else None
    if letter == expected: return letter
    return None


def parse_aggressive(name):
    lines, page_of = load_lines(name)
    if not lines: return []

    qs = []
    i = 0
    while i < len(lines):
        ln = lines[i].strip()
        m = QST.match(ln)
        if not m:
            i += 1; continue

        qnum = int(m.group(1))
        stem = m.group(2)
        pg = page_of[i]
        i += 1

        # Collect stem continuation until first option
        while i < len(lines):
            ln2 = lines[i].strip()
            if not ln2: i += 1; continue
            om = OPT.match(ln2)
            if om and fix_opt_letter(om.group(1), 0) == "A":
                break
            if QST.match(ln2): break
            if ANS.search(ln2) or ANS2.search(ln2): break
            stem += " " + ln2
            i += 1

        # Collect options
        opts = []
        ans = None
        while i < len(lines) and len(opts) < 5:
            ln2 = lines[i].strip()
            if not ln2: i += 1; continue

            # Check for answer
            am = ANS.search(ln2)
            if am and len(opts) >= 4:
                ans = am.group(1).upper(); i += 1; break
            am2 = ANS2.search(ln2)
            if am2 and len(opts) >= 4:
                ans = am2.group(1).upper(); i += 1; break

            # Check for next question
            if QST.match(ln2) and len(opts) >= 3: break

            om = OPT.match(ln2)
            if om:
                letter = fix_opt_letter(om.group(1), len(opts))
                if letter:
                    opts.append(om.group(2).strip())
                    i += 1; continue

            # Option continuation
            if opts and len(opts) < 5:
                opts[-1] += " " + ln2
            i += 1

        # If no explicit answer, try to find marked answer in nearby lines
        if not ans and len(opts) >= 4:
            # Look back at option lines for marks
            # Sometimes answer is marked with special chars or bold indicators
            pass

        if len(opts) >= 4 and not ans:
            # Try to find answer from explanation text below
            for j in range(i, min(i + 15, len(lines))):
                ln3 = lines[j].strip()
                am = ANS.search(ln3) or ANS2.search(ln3)
                if am:
                    ans = am.group(1).upper()
                    break

        while len(opts) < 5:
            opts.append("")

        stem = re.sub(r"\s+", " ", stem).strip()
        opts = [re.sub(r"\s+", " ", o).strip() for o in opts[:5]]

        if len(stem) > 10 and any(len(o) > 1 for o in opts[:4]):
            exp = ""
            # Collect explanation
            if ans:
                for j in range(i, min(i + 20, len(lines))):
                    ln3 = lines[j].strip()
                    if QST.match(ln3): break
                    if ln3: exp += ln3 + " "
            qs.append(dict(bank=name, n=qnum, stem=stem, o=opts, a=ans or "?",
                          exp=re.sub(r"\s+", " ", exp).strip()[:500], page=pg))

    # Filter: need at least 4 non-empty options
    ok = [q for q in qs if sum(1 for o in q["o"][:5] if len(o) > 1) >= 4]
    return ok


def main():
    for name in sys.argv[1:]:
        qs = parse_aggressive(name)
        # Merge with existing
        existing_path = os.path.join(OUTD, name + ".json")
        existing = json.load(open(existing_path)) if os.path.exists(existing_path) else []
        exist_nums = {q["n"] for q in existing}
        new = [q for q in qs if q["n"] not in exist_nums]
        merged = existing + new
        json.dump(merged, open(existing_path, "w"), ensure_ascii=False)
        print(f"{name}: {len(qs)} parsed, {len(new)} new, total {len(merged)}", flush=True)


if __name__ == "__main__":
    main()
