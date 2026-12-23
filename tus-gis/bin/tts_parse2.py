# -*- coding: utf-8 -*-
"""TTS (Tüm TUS Soruları) OCR çıktısından soru çıkarır — geliştirilmiş 2-sütun parser.
TTS kitapları 2 sütunlu: sol sütun soru + şıklar, sağ sütun açıklama.
OCR bu ikisini karıştırır. Strateji:
1) Tüm satırları tara, soru numarası + sınav etiketi + şık + cevap kalıplarını bul
2) Bunları en yakın soru numarasına ata
3) Her soruyu oluştur"""
import os, re, sys, json, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "bin"))

EXAM_RE = re.compile(
    r"\(\s*(?:TUS\s+)?([İi]lkbahar|[Ss]onbahar|[12]\.\s*[Dd]önem)\s+(\d{4})\s*\)|"
    r"\(\s*(\d{4})\s*[-–]\s*(?:TUS\s+)?([İi]lkbahar|[Ss]onbahar)\s*\)|"
    r"\(\s*(?:TUS\s+)?(\d{4})\s+(Nisan|Eylül|Ekim)\s*\)")
ANS_RE = re.compile(r"Do[gğ]ru\s+cevap\s*[:：;]?\s*([A-E])", re.I)
QN_RE = re.compile(r"^\s*(\d{1,4})\s*[\.\)]\s+(\S.*)")
OPT_RE = re.compile(r"^\s*\(?([A-E])\s*[\)\.]\s*(.+)")

SEASON_MAP = {"ilkbahar": "ilkbahar", "sonbahar": "sonbahar",
              "1. dönem": "ilkbahar", "2. dönem": "sonbahar",
              "nisan": "ilkbahar", "eylül": "sonbahar", "ekim": "sonbahar"}


def norm_exam(m):
    if m.group(1):
        season, year = m.group(1), m.group(2)
    elif m.group(3):
        year, season = m.group(3), m.group(4)
    else:
        year, season = m.group(5), m.group(6)
    s = season.strip().lower().replace("İ","i").replace("ı","i")
    for k,v in SEASON_MAP.items():
        if s.startswith(k[:4]):
            return f"{year}_{v}"
    return f"{year}_{s}"


def parse_tts(ocrdir):
    """İki geçişli parse: ilk geçişte soru parçalarını bul, ikinci geçişte birleştir."""
    lines = []
    for f in sorted(glob.glob(os.path.join(ocrdir, "*.txt"))):
        pg = int(os.path.basename(f)[:-4])
        for ln in open(f, encoding="utf-8", errors="ignore").read().splitlines():
            lines.append((pg, ln))

    # Pass 1: Find all structural elements
    elements = []  # (line_idx, type, data)
    for i, (pg, ln) in enumerate(lines):
        ln_s = ln.strip()
        if not ln_s:
            continue
        # Question number
        qm = QN_RE.match(ln_s)
        if qm:
            n = int(qm.group(1))
            rest = qm.group(2)
            # Check if it has exam tag
            em = EXAM_RE.search(rest)
            exam = norm_exam(em) if em else None
            if em:
                rest = EXAM_RE.sub("", rest).strip()
                rest = re.sub(r"\(DUS.{0,25}\)", "", rest).strip()
            if len(rest) > 8:
                elements.append((i, "Q", dict(n=n, stem=rest, exam=exam, pg=pg)))

        # Exam tag standalone
        em = EXAM_RE.search(ln_s)
        if em and not qm:
            elements.append((i, "EXAM", norm_exam(em)))

        # Option
        om = OPT_RE.match(ln_s)
        if om:
            letter = om.group(1)
            elements.append((i, "OPT", dict(letter=letter, text=om.group(2))))

        # Answer
        am = ANS_RE.search(ln_s)
        if am:
            elements.append((i, "ANS", am.group(1).upper()))

    # Pass 2: Build questions by grouping elements
    qs = []
    qi = 0
    while qi < len(elements):
        idx, tp, data = elements[qi]
        if tp != "Q":
            qi += 1
            continue

        q = dict(n=data["n"], stem=data["stem"], exam=data["exam"],
                 o=[], a=None, page=data["pg"])

        # Look forward for exam tag, options, answer within reasonable range
        # (before the next Q element)
        next_q_idx = None
        for j in range(qi + 1, len(elements)):
            if elements[j][1] == "Q":
                next_q_idx = elements[j][0]
                break
        if next_q_idx is None:
            next_q_idx = len(lines)

        # Collect stem lines (between Q and first option)
        first_opt_line = None
        for j in range(qi + 1, len(elements)):
            if elements[j][0] >= next_q_idx:
                break
            if elements[j][1] == "OPT":
                first_opt_line = elements[j][0]
                break

        if first_opt_line:
            # Add lines between Q and first option to stem
            for k in range(idx + 1, first_opt_line):
                pg_k, ln_k = lines[k]
                ln_k = ln_k.strip()
                if ln_k and not ANS_RE.search(ln_k):
                    em = EXAM_RE.search(ln_k)
                    if em:
                        q["exam"] = norm_exam(em)
                        ln_k = EXAM_RE.sub("", ln_k).strip()
                        ln_k = re.sub(r"\(DUS.{0,25}\)", "", ln_k).strip()
                    if ln_k and len(ln_k) > 2:
                        q["stem"] += " " + ln_k

        # Collect options and answer
        for j in range(qi + 1, len(elements)):
            if elements[j][0] >= next_q_idx:
                break
            jidx, jtp, jdata = elements[j]

            if jtp == "EXAM" and not q["exam"]:
                q["exam"] = jdata
            elif jtp == "OPT":
                expected = "ABCDE"[len(q["o"])] if len(q["o"]) < 5 else None
                if expected and jdata["letter"] == expected:
                    q["o"].append(jdata["text"])
                elif len(q["o"]) < 5 and jdata["letter"] in "ABCDE":
                    # Fill gaps
                    while len(q["o"]) < "ABCDE".index(jdata["letter"]):
                        q["o"].append("")
                    if len(q["o"]) < 5:
                        q["o"].append(jdata["text"])
            elif jtp == "ANS" and not q["a"]:
                q["a"] = jdata

        # Validate and save
        if len(q["o"]) >= 4 and q["a"] and q.get("exam"):
            while len(q["o"]) < 5:
                q["o"].append("")
            q["stem"] = re.sub(r"\s+", " ", q["stem"]).strip()
            q["o"] = [re.sub(r"\s+", " ", o).strip() for o in q["o"]]
            qs.append(q)

        qi += 1

    return qs


SUBJ_MAP = {"tts_an": "AN", "tts_fz": "FZ", "tts_bk": "BK"}


def main():
    all_qs = []
    for name in ["tts_an", "tts_fz", "tts_bk"]:
        ocrdir = os.path.join(ROOT, "qb/ocrb", name)
        if not os.path.isdir(ocrdir):
            print(f"SKIP {name}"); continue
        qs = parse_tts(ocrdir)
        subj = SUBJ_MAP[name]
        for q in qs:
            q["id"] = f"{q['exam']}#{q['n']}"
            q["ders"] = subj
            q["regs"] = []
            q["img"] = False
        print(f"{name}: {len(qs)} questions")
        all_qs.extend(qs)

    # Add 2026 sonbahar
    temel = os.path.join(ROOT, "q/temel.json")
    if os.path.exists(temel):
        for q in json.load(open(temel)):
            if len(q.get("o", [])) == 5 and q.get("a"):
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

    # Check coverage against sol files
    import importlib.util, glob as gl
    sol_ids = set()
    for f in sorted(gl.glob(os.path.join(ROOT, 'sol/*_tt*.py'))):
        spec = importlib.util.spec_from_file_location('m', f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        if hasattr(m, 'SOL'):
            for k in m.SOL:
                if '#' in k and not k.startswith(('an_','bk_','fz_','hi_','mb_','k3_')):
                    sol_ids.add(k)
    matched = sol_ids & set(seen.keys())
    missing = sol_ids - set(seen.keys())
    print(f"Sol coverage: {len(matched)}/{len(sol_ids)} ({100*len(matched)/len(sol_ids):.0f}%)")
    if missing:
        print(f"Missing: {len(missing)}")


if __name__ == "__main__":
    main()
