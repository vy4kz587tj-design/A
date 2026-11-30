# -*- coding: utf-8 -*-
"""Tipak/Beyinfırtınası soru bankası parser: her sayfada 1 soru + cevap slaytı formatı.
bk_tipak, tb_tipak, an_tipak, fz_tipak gibi kitaplar için."""
import os, re, sys, json
from pypdf import PdfReader
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTD = os.path.join(ROOT, "qb", "banks"); os.makedirs(OUTD, exist_ok=True)

OPT = re.compile(r"^\s*\(?([A-E])\s*[\)\.]\s*(.+)")
ANS_MARK = re.compile(r"\*\*?\s*([A-E])\s*[\)\.]\s*(.+)")


def parse_tipak(name):
    pdf_path = os.path.join(ROOT, "qb", name + ".pdf")
    ocrdir = os.path.join(ROOT, "qb/ocrb", name)

    pages = []
    if os.path.isdir(ocrdir) and len(os.listdir(ocrdir)) > 5:
        for f in sorted(os.path.join(ocrdir, x) for x in os.listdir(ocrdir) if x.endswith(".txt")):
            pg = int(os.path.basename(f)[:-4])
            text = open(f, encoding="utf-8", errors="ignore").read()
            pages.append((pg, text))
    else:
        try:
            r = PdfReader(pdf_path)
            for i, pg in enumerate(r.pages):
                text = pg.extract_text() or ""
                if text.strip():
                    pages.append((i + 1, text))
        except Exception as e:
            print(f"  {name}: PDF read error: {e}")
            return []

    qs = []
    for pg, text in pages:
        lines = text.splitlines()
        # Find question stem - look for "Aşağıdakilerden" or "hangisi" patterns
        stem_lines = []
        opts = []
        ans = None
        in_stem = False

        for ln in lines:
            ln = ln.strip()
            if not ln:
                continue

            # Skip header lines
            if re.match(r"^(Dr\.|TUS|BEYİN|FIRTINA|Yavuz|2026|BİYOKİMYA|ANATOMİ|FİZYOLOJİ|DAY )", ln):
                continue
            if re.match(r"^\d+$", ln):
                continue

            # Check for option
            om = OPT.match(ln)
            am = ANS_MARK.match(ln)

            if am:
                letter = am.group(1)
                opt_text = am.group(2).strip()
                if len(opts) < 5:
                    opts.append(opt_text)
                    ans = letter
                continue

            if om:
                letter = om.group(1)
                expected = "ABCDE"[len(opts)] if len(opts) < 5 else None
                if letter == expected or (len(opts) == 0 and letter == "A"):
                    if not stem_lines and not opts:
                        continue  # skip stray option before stem
                    opts.append(om.group(2).strip())
                    continue

            # If we have options started, this might be continuation
            if opts:
                if len(opts) < 5:
                    opts[-1] += " " + ln
                continue

            # Stem line
            stem_lines.append(ln)

        if not stem_lines or len(opts) < 4:
            continue

        while len(opts) < 5:
            opts.append("")

        stem = " ".join(stem_lines)
        stem = re.sub(r"\s+", " ", stem).strip()
        opts = [re.sub(r"\s+", " ", o).strip() for o in opts[:5]]

        if len(stem) < 10:
            continue

        # Try to find answer from next page (explanation page) if not marked
        if not ans:
            # Look for bold/starred option in original text
            for ln in lines:
                m = re.search(r"[✓✔★\*]+\s*([A-E])\s*[\)\.]\s*", ln)
                if m:
                    ans = m.group(1)
                    break

        qnum = len(qs) + 1
        qs.append(dict(bank=name, n=qnum, stem=stem, o=opts, a=ans or "?", exp="", page=pg))

    return qs


def main():
    for name in sys.argv[1:]:
        qs = parse_tipak(name)
        # Merge with existing
        existing_path = os.path.join(OUTD, name + ".json")
        existing = json.load(open(existing_path)) if os.path.exists(existing_path) else []
        exist_stems = {re.sub(r"\s+", " ", q["stem"])[:50] for q in existing}
        new = [q for q in qs if re.sub(r"\s+", " ", q["stem"])[:50] not in exist_stems]
        merged = existing + new
        json.dump(merged, open(existing_path, "w"), ensure_ascii=False)
        print(f"{name}: {len(qs)} parsed, {len(new)} new, total {len(merged)}", flush=True)


if __name__ == "__main__":
    main()
