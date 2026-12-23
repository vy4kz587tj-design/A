# -*- coding: utf-8 -*-
"""Targeted question hunter: for each missing sel ID, search OCR text for exact exam+number match."""
import os, re, sys, json, glob, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EXAM_PATTERNS = {}  # exam_tag -> list of regex patterns to search for

def make_patterns(exam):
    """Generate regex patterns for an exam tag like '2012_ilkbahar'."""
    year, season = exam.split('_')
    s_tr = season.replace('ilkbahar', 'İlkbahar').replace('sonbahar', 'Sonbahar')
    s_tr2 = season.capitalize()
    pats = [
        rf"\({s_tr}\s+{year}\)",          # (İlkbahar 2012)
        rf"\({year}\s*[-–]\s*(?:TUS\s+)?{s_tr}\)",  # (2012 - TUS İlkbahar)
        rf"\({year}\s*[-–]\s*{s_tr}\)",    # (2012 - İlkbahar)
        rf"{s_tr}\s+{year}",               # İlkbahar 2012  (without parens)
        rf"{year}\s+{s_tr}",               # 2012 İlkbahar
    ]
    # Also try with Nisan/Eylül mappings
    month_map = {'ilkbahar': ['Nisan','Mart'], 'sonbahar': ['Eylül','Ekim']}
    for m in month_map.get(season, []):
        pats.append(rf"\({year}\s+{m}\)")
        pats.append(rf"\({m}\s+{year}\)")
    # Dönem variants
    donem = '1. Dönem' if season == 'ilkbahar' else '2. Dönem'
    pats.append(rf"\({donem}\s+{year}\)")
    return [re.compile(p, re.I) for p in pats]


def load_ocr_pages(ocrdir):
    """Load all OCR pages into a dict: page_num -> text"""
    pages = {}
    for f in sorted(glob.glob(os.path.join(ocrdir, "*.txt"))):
        pg = int(os.path.basename(f)[:-4])
        pages[pg] = open(f, encoding="utf-8", errors="ignore").read()
    return pages


OPT_RE = re.compile(r"^\s*\(?([A-EGÇ©])\s*[\)\.]\s*(.+)", re.M)
ANS_RE = re.compile(r"Do[gğ]ru\s+cevap\s*[:：;]?\s*([A-E])", re.I)


def find_question(pages, exam, qnum):
    """Search OCR pages for a specific exam+number question."""
    if exam not in EXAM_PATTERNS:
        EXAM_PATTERNS[exam] = make_patterns(exam)
    pats = EXAM_PATTERNS[exam]

    # Find pages that contain the exam tag
    matching_pages = []
    for pg, text in pages.items():
        for pat in pats:
            if pat.search(text):
                matching_pages.append(pg)
                break

    if not matching_pages:
        return None

    # Search for question number near exam tag in matching pages
    qn_re = re.compile(rf"^\s*{qnum}\s*[\.\)]\s+(\S.{{8,}})", re.M)

    for pg in matching_pages:
        text = pages[pg]
        # Also check adjacent pages
        for check_pg in [pg-1, pg, pg+1]:
            if check_pg not in pages:
                continue
            check_text = pages[check_pg]

            # Find exam tag position
            tag_pos = None
            for pat in pats:
                m = pat.search(check_text)
                if m:
                    tag_pos = m.start()
                    break

            # Find question number
            for qm in qn_re.finditer(check_text):
                qn_pos = qm.start()
                # Question number should be near exam tag (within ~2000 chars)
                if tag_pos is not None and abs(qn_pos - tag_pos) > 2000:
                    # Also check if tag is in stem line itself
                    stem_line = check_text[qn_pos:qn_pos+500]
                    has_tag = any(p.search(stem_line) for p in pats)
                    if not has_tag:
                        continue

                # Found potential question. Extract stem + options
                stem = qm.group(1)
                # Remove exam tag from stem
                for pat in pats:
                    stem = pat.sub("", stem)
                stem = re.sub(r"\(DUS.{0,25}\)", "", stem)
                stem = re.sub(r"\(Orijinal\)", "", stem)

                # Look for options after question number
                rest = check_text[qm.end():]
                # Collect lines until we find A)
                lines_after = rest.split('\n')

                stem_extra = []
                opts = []
                found_a = False
                ans = None

                for ln in lines_after[:60]:  # Look at next 60 lines max
                    ln_s = ln.strip()
                    if not ln_s:
                        continue

                    # Check for answer
                    am = ANS_RE.search(ln_s)
                    if am and len(opts) >= 4:
                        ans = am.group(1).upper()
                        break

                    # Check for option
                    om = OPT_RE.match(ln_s)
                    if om:
                        letter = om.group(1).upper()
                        if letter == "G": letter = "C"
                        if letter == "Ç": letter = "C"
                        if letter == "©": letter = "C"
                        if letter in "ABCDE":
                            expected = "ABCDE"[len(opts)] if len(opts) < 5 else None
                            if expected == letter:
                                opts.append(om.group(2).strip())
                                found_a = True
                                continue

                    # Before first option, add to stem
                    if not found_a and not ANS_RE.search(ln_s):
                        # Skip if it looks like noise (too short, all caps header, etc)
                        if len(ln_s) > 3 and not ln_s.startswith("TÜM TUS") and not ln_s.startswith("ANATOMİ") and not ln_s.startswith("FİZYOLOJİ") and not ln_s.startswith("BİYOKİMYA"):
                            stem_extra.append(ln_s)

                if len(opts) >= 4 and ans:
                    while len(opts) < 5:
                        opts.append("")
                    full_stem = stem + " " + " ".join(stem_extra)
                    full_stem = re.sub(r"\s+", " ", full_stem).strip()
                    for pat in pats:
                        full_stem = pat.sub("", full_stem).strip()
                    full_stem = re.sub(r"\(DUS.{0,25}\)", "", full_stem).strip()

                    if len(full_stem) > 10:
                        return dict(
                            stem=full_stem,
                            o=[re.sub(r"\s+", " ", o).strip() for o in opts[:5]],
                            a=ans,
                            page=check_pg
                        )

    return None


def main():
    # Load existing all_tt.json
    tt_path = os.path.join(ROOT, "qb/all_tt.json")
    existing = {}
    if os.path.exists(tt_path):
        for q in json.load(open(tt_path)):
            existing[q["id"]] = q

    # Get sel IDs
    sel_ids = set()
    for f in ['sel/an.txt', 'sel/fz.txt', 'sel/bk.txt', 'sel/he.txt']:
        fp = os.path.join(ROOT, f)
        if not os.path.exists(fp): continue
        for ln in open(fp):
            if '|' not in ln: continue
            for tok in ln.strip().split('|')[-1].split():
                if '#' in tok and not any(tok.startswith(p) for p in ('an_','bk_','fz_','hi_','mb_','k3_')):
                    sel_ids.add(tok)

    missing = sorted(sel_ids - set(existing.keys()))
    print(f"Existing: {len(existing)}, Sel needs: {len(sel_ids)}, Missing: {len(missing)}")

    if not missing:
        print("All covered!")
        return

    # Load OCR pages for all TTS books
    ocr_data = {}
    for name in ["tts_an", "tts_fz", "tts_bk"]:
        ocrdir = os.path.join(ROOT, "qb/ocrb", name)
        if os.path.isdir(ocrdir):
            ocr_data[name] = load_ocr_pages(ocrdir)
            print(f"Loaded {name}: {len(ocr_data[name])} pages")

    # Hunt for each missing question
    found = 0
    still_missing = []
    for qid in missing:
        exam, qn = qid.split('#')
        qn = int(qn)

        result = None
        for name, pages in ocr_data.items():
            result = find_question(pages, exam, qn)
            if result:
                break

        if result:
            # Assign ders
            ERA = {'A': (10, 20, 40), 'B': (14, 32, 54), 'C': (13, 28, 46)}
            parts = exam.split('_')
            y = int(parts[0])
            s = parts[1]
            e = 'A' if y <= 2011 else ('B' if y < 2023 or (y == 2023 and s == 'ilkbahar') else 'C')
            a, f, b = ERA[e]
            ders = 'AN' if qn <= a else 'FHE' if qn <= f else 'BK' if qn <= b else 'X'

            existing[qid] = dict(
                id=qid, exam=exam, n=qn,
                stem=result["stem"], o=result["o"], a=result["a"],
                ders=ders, regs=[], img=False, page=result["page"]
            )
            found += 1
        else:
            still_missing.append(qid)

    print(f"\nFound: {found}, Still missing: {len(still_missing)}")

    # Save updated all_tt.json
    json.dump(list(existing.values()), open(tt_path, "w"), ensure_ascii=False)
    print(f"Updated {tt_path}: {len(existing)} questions")

    matched = sel_ids & set(existing.keys())
    print(f"Sel coverage: {len(matched)}/{len(sel_ids)} ({100*len(matched)/len(sel_ids):.0f}%)")

    if still_missing:
        from collections import Counter
        years = Counter(i.split('_')[0] for i in still_missing)
        print(f"\nStill missing by year:")
        for y, c in sorted(years.items()):
            print(f"  {y}: {c}")


if __name__ == "__main__":
    main()
