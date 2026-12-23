# -*- coding: utf-8 -*-
"""TTS (Tüm TUS Soruları) OCR çıktısından soru çıkarır → qb/all_tt.json
TTS formatı: soru kökünde "(İlkbahar 2012)" veya "(Sonbahar 2003)" gibi sınav etiketi,
"Doğru cevap: X" cevap satırı, A)..E) şıklar."""
import os, re, sys, json, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "bin"))

EXAM_RE = re.compile(
    r"\(?\s*(?:TUS\s+)?([İi]lkbahar|[Ss]onbahar|[12]\.\s*[Dd]önem)\s+(\d{4})\s*\)?|"
    r"\(?\s*(\d{4})\s*[-–]\s*(?:TUS\s+)?([İi]lkbahar|[Ss]onbahar|[12]\.\s*[Dd]önem)\s*\)?|"
    r"\(?\s*(?:TUS\s+)?(\d{4})\s+(Nisan|Eylül|Ekim|Mart|Mayıs|Haziran|Temmuz|Ağustos|Kasım|Aralık)\s*\)?",
    re.I)
ANS_RE = re.compile(r"Do[gğ]ru\s+cevap\s*[:：;]?\s*([A-E])", re.I)
QST_RE = re.compile(r"^\s*(\d{1,4})\s*[\.\)]\s+(\S.*)$")
OPT_RE = re.compile(r"^\s*\(?([A-EGÇ©])\s*[\)\.]\s*(.*)$")

SEASON_MAP = {
    "ilkbahar": "ilkbahar", "İlkbahar": "ilkbahar",
    "sonbahar": "sonbahar", "Sonbahar": "sonbahar",
    "1. dönem": "ilkbahar", "1. Dönem": "ilkbahar",
    "2. dönem": "sonbahar", "2. Dönem": "sonbahar",
    "nisan": "ilkbahar", "Nisan": "ilkbahar",
    "eylül": "sonbahar", "Eylül": "sonbahar",
    "ekim": "sonbahar", "Ekim": "sonbahar",
    "mart": "ilkbahar", "Mart": "ilkbahar",
    "mayıs": "ilkbahar", "Mayıs": "ilkbahar",
}


def normalize_exam(m):
    if m.group(1):
        season, year = m.group(1), m.group(2)
    elif m.group(3):
        year, season = m.group(3), m.group(4)
    else:
        year, season = m.group(5), m.group(6)
    s = season.strip().lower().replace("İ", "i").replace("ı", "i")
    for k, v in SEASON_MAP.items():
        if s.startswith(k.lower()[:4]):
            return f"{year}_{v}"
    return f"{year}_{s}"


def read_ocr(ocrdir):
    lines, page_of = [], []
    for f in sorted(glob.glob(os.path.join(ocrdir, "*.txt"))):
        pg = int(os.path.basename(f)[:-4])
        for ln in open(f, encoding="utf-8", errors="ignore").read().splitlines():
            lines.append(ln)
            page_of.append(pg)
    return lines, page_of


def parse_tts(ocrdir, subj_tag):
    lines, page_of = read_ocr(ocrdir)
    qs = []
    cur = None
    cur_exam = None

    def flush():
        nonlocal cur
        if cur and len(cur["o"]) == 5 and cur["a"] and cur.get("exam"):
            cur["stem"] = re.sub(r"\s+", " ", cur["stem"]).strip()
            cur["o"] = [re.sub(r"\s+", " ", o).strip() for o in cur["o"]]
            cur.pop("state", None)
            qs.append(cur)
        cur = None

    for idx, ln in enumerate(lines):
        ln = ln.strip()
        if not ln:
            continue

        # Detect exam tag in any line
        em = EXAM_RE.search(ln)
        if em:
            cur_exam = normalize_exam(em)

        # Answer line
        am = ANS_RE.search(ln)
        if am and cur and cur["a"] is None:
            cur["a"] = am.group(1).upper()
            cur["state"] = "exp"
            continue

        # Option line
        om = OPT_RE.match(ln)
        letter = om.group(1).upper() if om else None
        if letter == "G":
            letter = "C"
        if letter and letter in "ABCDE" and cur and cur["state"] in ("stem", "opts"):
            expected = len(cur["o"])
            if "ABCDE".index(letter) == expected:
                cur["o"].append(om.group(2))
                cur["state"] = "opts"
                continue

        # Question start
        qm = QST_RE.match(ln)
        if qm:
            n = int(qm.group(1))
            rest = qm.group(2)
            looks_q = len(rest) > 10 or rest.endswith("?")
            if looks_q:
                flush()
                # Check if this line has exam tag
                exam = cur_exam
                em2 = EXAM_RE.search(rest)
                if em2:
                    exam = normalize_exam(em2)
                    rest = EXAM_RE.sub("", rest).strip()
                    rest = re.sub(r"\(DUS.{0,20}\)", "", rest).strip()
                cur = dict(n=n, stem=rest, o=[], a=None, exam=exam,
                           page=page_of[idx], state="stem", subj=subj_tag)
                continue

        # Continuation
        if cur is None:
            continue
        if cur["state"] == "stem":
            # Check for exam tag in stem continuation
            em3 = EXAM_RE.search(ln)
            if em3:
                cur["exam"] = normalize_exam(em3)
                cleaned = EXAM_RE.sub("", ln).strip()
                cleaned = re.sub(r"\(DUS.{0,20}\)", "", cleaned).strip()
                if cleaned:
                    cur["stem"] += " " + cleaned
            else:
                cur["stem"] += " " + ln
        elif cur["state"] == "opts" and cur["o"]:
            cur["o"][-1] += " " + ln
        # skip exp state

    flush()
    return qs


SUBJ_MAP = {"tts_an": "AN", "tts_fz": "FZ", "tts_bk": "BK"}


def main():
    all_qs = []
    for name in ["tts_an", "tts_fz", "tts_bk"]:
        ocrdir = os.path.join(ROOT, "qb/ocrb", name)
        if not os.path.isdir(ocrdir):
            print(f"SKIP {name}: no OCR dir")
            continue
        subj = SUBJ_MAP[name]
        qs = parse_tts(ocrdir, subj)
        # Assign IDs
        for q in qs:
            q["id"] = f"{q['exam']}#{q['n']}"
            q["ders"] = subj
            q["regs"] = []
            q["img"] = False
        print(f"{name}: {len(qs)} questions extracted")
        all_qs.extend(qs)

    # Also add 2026 sonbahar from q/temel.json
    temel = os.path.join(ROOT, "q/temel.json")
    if os.path.exists(temel):
        for q in json.load(open(temel)):
            if len(q.get("o", [])) == 5 and q.get("a"):
                all_qs.append(dict(
                    exam="2026_sonbahar", n=q["n"], id=f"2026_sonbahar#{q['n']}",
                    stem=q["q"], o=q["o"], a=q["a"], ders="X",
                    regs=[], img=False, page=0, subj="X"))

    # Dedupe by ID (keep first occurrence)
    seen = {}
    unique = []
    for q in all_qs:
        if q["id"] not in seen:
            seen[q["id"]] = q
            unique.append(q)
        else:
            # Keep the one with more complete data
            existing = seen[q["id"]]
            if len(q.get("stem", "")) > len(existing.get("stem", "")):
                seen[q["id"]] = q
                unique = [q if x["id"] == q["id"] else x for x in unique]

    # Assign ders using era-based heuristic from tt_gis
    ERA = {'A': (10, 20, 40), 'B': (14, 32, 54), 'C': (13, 28, 46)}

    def era(exam):
        parts = exam.split('_')
        if len(parts) < 2:
            return 'C'
        y = int(parts[0])
        s = parts[1]
        if y <= 2011:
            return 'A'
        if y < 2023 or (y == 2023 and s == 'ilkbahar'):
            return 'B'
        return 'C'

    def ders_of(exam, n):
        a, f, b = ERA[era(exam)]
        return 'AN' if n <= a else 'FHE' if n <= f else 'BK' if n <= b else 'X'

    for q in unique:
        if q.get("exam") and q.get("n"):
            q["ders"] = ders_of(q["exam"], q["n"])

    out = os.path.join(ROOT, "qb/all_tt.json")
    json.dump(unique, open(out, "w"), ensure_ascii=False)
    print(f"\nTotal: {len(unique)} unique questions → {out}")

    # Stats
    exams = set(q["exam"] for q in unique if q.get("exam"))
    print(f"Exams: {len(exams)} unique")
    for d in ["AN", "FHE", "BK", "X"]:
        cnt = sum(1 for q in unique if q.get("ders") == d)
        print(f"  {d}: {cnt}")


if __name__ == "__main__":
    main()
