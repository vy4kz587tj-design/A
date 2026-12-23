# -*- coding: utf-8 -*-
"""Reverse parser: find "Doğru cevap" then walk backwards to find question.
TTS layout: Q stem (exam tag) → A)..E) → explanation → Doğru cevap: X
OCR interleaves columns but preserves these anchors."""
import os, re, sys, json, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EXAM_RE = re.compile(
    r"\(\s*(?:TUS\s+)?([İi]lkbahar|[Ss]onbahar|[12]\.\s*[Dd]önem)\s+(\d{4})\s*(?:Orijinal|BENZERİ)?\s*\)|"
    r"\(\s*(\d{4})\s*[-–]\s*(?:TUS\s+)?([İi]lkbahar|[Ss]onbahar)\s*\)|"
    r"\(\s*(?:TUS\s+)?(\d{4})\s+(Nisan|Eylül|Ekim|Mart)\s*\)")
ANS_RE = re.compile(r"Do[gğ]ru\s+cevap\s*[:：;]?\s*([A-E])", re.I)
QN_RE = re.compile(r"^\s*(\d{1,4})\s*[\.\)]\s+(\S.{8,})")
OPT_RE = re.compile(r"^\s*\(?([A-EGÇ©])\s*[\)\.]\s*(.+)")

SEASON_MAP = {"ilkbahar": "ilkbahar", "sonbahar": "sonbahar",
              "1. dönem": "ilkbahar", "2. dönem": "sonbahar",
              "nisan": "ilkbahar", "eylül": "sonbahar", "ekim": "sonbahar",
              "mart": "ilkbahar"}


def norm_exam(m):
    if m.group(1):
        season, year = m.group(1), m.group(2)
    elif m.group(3):
        year, season = m.group(3), m.group(4)
    else:
        year, season = m.group(5), m.group(6)
    import unicodedata
    s = unicodedata.normalize("NFC", season.strip())
    s = s.replace("İ","I").replace("ı","i").lower()
    s = unicodedata.normalize("NFC", s)
    for k,v in SEASON_MAP.items():
        if s.startswith(k[:4]):
            return f"{year}_{v}"
    return f"{year}_{s}"


def parse_book(ocrdir):
    """Read all OCR pages, find answers, work backwards to find questions."""
    lines = []
    for f in sorted(glob.glob(os.path.join(ocrdir, "*.txt"))):
        for ln in open(f, encoding="utf-8", errors="ignore").read().splitlines():
            lines.append(ln)

    # Find all answer positions
    ans_positions = []
    for i, ln in enumerate(lines):
        m = ANS_RE.search(ln.strip())
        if m:
            ans_positions.append((i, m.group(1).upper()))

    # Find all exam tag positions
    exam_positions = []
    for i, ln in enumerate(lines):
        m = EXAM_RE.search(ln)
        if m:
            tag = norm_exam(m)
            # Skip "BENZERİ" tagged questions
            if "BENZERİ" in ln:
                continue
            exam_positions.append((i, tag))

    # Find all question number positions
    qn_positions = []
    for i, ln in enumerate(lines):
        m = QN_RE.match(ln.strip())
        if m:
            qn_positions.append((i, int(m.group(1)), m.group(2)))

    # Find all option positions
    opt_positions = []
    for i, ln in enumerate(lines):
        m = OPT_RE.match(ln.strip())
        if m:
            letter = m.group(1).upper()
            if letter == "G": letter = "C"
            if letter == "Ç": letter = "C"
            if letter == "©": letter = "C"
            if letter in "ABCDE":
                opt_positions.append((i, letter, m.group(2)))

    qs = []

    # For each answer, look backwards to find the nearest question
    for ans_idx, ans_letter in ans_positions:
        # Find exam tag closest to (and before) this answer
        best_exam = None
        best_exam_line = -1
        for eline, etag in exam_positions:
            if eline < ans_idx and eline > best_exam_line:
                best_exam = etag
                best_exam_line = eline

        if not best_exam:
            continue

        # Find question number closest to exam tag (within 5 lines before or after)
        best_qn = None
        best_qn_line = -1
        best_qn_stem = ""
        for qline, qnum, qstem in qn_positions:
            if abs(qline - best_exam_line) <= 8 and qline < ans_idx:
                # Prefer the one closest to exam tag
                if best_qn_line == -1 or abs(qline - best_exam_line) < abs(best_qn_line - best_exam_line):
                    best_qn = qnum
                    best_qn_line = qline
                    best_qn_stem = qstem

        if best_qn is None:
            # Try wider range
            for qline, qnum, qstem in qn_positions:
                if qline < best_exam_line and best_exam_line - qline <= 3:
                    best_qn = qnum
                    best_qn_line = qline
                    best_qn_stem = qstem
                    break

        if best_qn is None:
            continue

        # Collect stem: from qn_line to first option or exam_tag, then to options
        stem_parts = [best_qn_stem]
        # Add lines between qn and first option
        search_start = best_qn_line + 1

        # Find options A-E between qn_line and ans_line
        q_opts = []
        seen_letters = set()
        for oline, oletter, otext in opt_positions:
            if oline > best_qn_line and oline < ans_idx:
                if oletter not in seen_letters:
                    # Check it's in sequence
                    expected = "ABCDE"[len(q_opts)] if len(q_opts) < 5 else None
                    if expected == oletter:
                        q_opts.append(otext)
                        seen_letters.add(oletter)
                        if not q_opts or len(q_opts) == 1:
                            # First option found, collect stem lines before it
                            for k in range(search_start, oline):
                                ln_k = lines[k].strip()
                                if ln_k and not ANS_RE.search(ln_k):
                                    em = EXAM_RE.search(ln_k)
                                    if em:
                                        ln_k = EXAM_RE.sub("", ln_k).strip()
                                        ln_k = re.sub(r"\(DUS.{0,25}\)", "", ln_k).strip()
                                    if ln_k and len(ln_k) > 2 and not OPT_RE.match(ln_k):
                                        stem_parts.append(ln_k)

        if len(q_opts) < 4:
            continue

        while len(q_opts) < 5:
            q_opts.append("")

        # Clean stem
        stem = " ".join(stem_parts)
        stem = EXAM_RE.sub("", stem)
        stem = re.sub(r"\(DUS.{0,25}\)", "", stem)
        stem = re.sub(r"\s+", " ", stem).strip()

        if len(stem) < 10:
            continue

        qid = f"{best_exam}#{best_qn}"
        q_opts = [re.sub(r"\s+", " ", o).strip() for o in q_opts]

        qs.append(dict(
            id=qid, exam=best_exam, n=best_qn,
            stem=stem, o=q_opts, a=ans_letter,
            regs=[], img=False, page=0
        ))

    return qs


def main():
    all_qs = []
    SUBJ = {"tts_an": "AN", "tts_fz": "FZ", "tts_bk": "BK"}

    for name in ["tts_an", "tts_fz", "tts_bk"]:
        ocrdir = os.path.join(ROOT, "qb/ocrb", name)
        if not os.path.isdir(ocrdir):
            print(f"SKIP {name}"); continue
        qs = parse_book(ocrdir)
        for q in qs:
            q["ders"] = SUBJ[name]
        print(f"{name}: {len(qs)} questions")
        all_qs.extend(qs)

    # Add temel.json
    temel = os.path.join(ROOT, "q/temel.json")
    if os.path.exists(temel):
        for q in json.load(open(temel)):
            if len(q.get("o",[])) == 5 and q.get("a"):
                all_qs.append(dict(exam="2026_sonbahar", n=q["n"],
                    id=f"2026_sonbahar#{q['n']}", stem=q["q"], o=q["o"],
                    a=q["a"], ders="X", regs=[], img=False, page=0))

    # Dedupe by ID, keep longer stem
    seen = {}
    for q in all_qs:
        qid = q["id"]
        if qid not in seen or len(q.get("stem","")) > len(seen[qid].get("stem","")):
            seen[qid] = q
    unique = list(seen.values())

    # Assign ders
    ERA = {'A': (10, 20, 40), 'B': (14, 32, 54), 'C': (13, 28, 46)}
    def era(exam):
        parts = exam.split('_')
        y = int(parts[0]) if parts[0].isdigit() else 2026
        s = parts[1] if len(parts) > 1 else 'sonbahar'
        return 'A' if y <= 2011 else ('B' if y < 2023 or (y == 2023 and s == 'ilkbahar') else 'C')
    for q in unique:
        a, f, b = ERA[era(q["exam"])]
        q["ders"] = 'AN' if q["n"] <= a else 'FHE' if q["n"] <= f else 'BK' if q["n"] <= b else 'X'

    out = os.path.join(ROOT, "qb/all_tt.json")
    json.dump(unique, open(out, "w"), ensure_ascii=False)
    print(f"\nTotal: {len(unique)} unique → {out}")

    # Coverage check
    import importlib.util
    sel_ids = set()
    for ln in open(os.path.join(ROOT, "sel/an.txt")).read().splitlines() + \
              open(os.path.join(ROOT, "sel/fz.txt")).read().splitlines() + \
              open(os.path.join(ROOT, "sel/bk.txt")).read().splitlines() + \
              open(os.path.join(ROOT, "sel/he.txt")).read().splitlines():
        for tok in ln.split('|')[-1].split():
            if '#' in tok and not tok.startswith(('an_','bk_','fz_','hi_','mb_','k3_')):
                sel_ids.add(tok)
    matched = sel_ids & set(seen.keys())
    missing = sel_ids - set(seen.keys())
    print(f"Sel coverage: {len(matched)}/{len(sel_ids)} ({100*len(matched)/max(1,len(sel_ids)):.0f}%)")
    print(f"Missing: {len(missing)}")
    if missing:
        # Show sample
        for m in sorted(missing)[:20]:
            print(f"  {m}")
        if len(missing) > 20:
            print(f"  ... and {len(missing)-20} more")


if __name__ == "__main__":
    main()
