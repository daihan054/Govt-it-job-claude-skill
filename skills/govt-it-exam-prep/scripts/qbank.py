"""Shared loader and filters for the question bank in ../data (Python 3 standard library only)."""
import argparse, json, random, re
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
LETTERS = "abcdefgh"
GENERAL = {"gk", "bangla", "english", "math"}
ANSWERS = "https://github.com/daihan054/Govt-it-BD-question-bank-encyclopedia/blob/main/1.%20All-previous-year-answer/"


def _read(stem):
    """data/<stem>.json, or the Gemini zip's data/<stem>.txt / data/<stem>-01.txt, -02.txt ... parts (each a JSON array)."""
    for f in (DATA / f"{stem}.json", DATA / f"{stem}.txt"):
        if f.exists():
            return json.loads(f.read_text(encoding="utf-8"))
    parts = sorted(DATA.glob(f"{stem}-[0-9][0-9].txt"))
    if not parts:
        raise FileNotFoundError(f"no {stem}.json, {stem}.txt or {stem}-NN.txt in {DATA}")
    return [r for p in parts for r in json.loads(p.read_text(encoding="utf-8"))]


def load(kind):
    """kind: 'mcq' or 'written' -> list of dicts (see SKILL.md for the fields).
    The Gemini package stores each record as a row (field names in data/columns.txt, topic and subtopic as one
    index), leaves out `file` where it follows from the topic, and keeps `ex` as an index into exams or
    [index, taker]; this rebuilds the usual dicts."""
    qs = _read(kind)
    if qs and isinstance(qs[0], list):
        cols = _read("columns")
        fields, subs = cols[kind], cols["subs"]
        rows, qs = qs, []
        for row in rows:
            q = {"topic": subs[row[0]][0], "sub": subs[row[0]][1], "src": "previous"}
            q.update((f, v) for f, v in zip(fields, row[1:]) if v is not None)
            if kind == "mcq":
                q.setdefault("a", None)
            qs.append(q)
    names = None
    for q in qs:
        q.setdefault("file", f"{ANSWERS}{kind}-answers/{q['topic']}.md")
        if q.get("ex") and not isinstance(q["ex"][0], dict):
            if names is None:
                names = [e["name"] for e in exams()]
            q["ex"] = [{"n": names[e[0]], "et": e[1]} if isinstance(e, list) else {"n": names[e], "et": ""}
                       for e in q["ex"]]
    return qs


def exams():
    return _read("exams")


def add_filters(ap):
    ap.add_argument("--topic", help="topic key(s), comma separated, e.g. database,computer-networks (see references/syllabus.md)")
    ap.add_argument("--sub", help="text inside the subtopic name, e.g. 'normalization'")
    ap.add_argument("--text", help="words that must all appear in the question or its options")
    ap.add_argument("--exam", help="text inside an exam name, e.g. 'Bangladesh Bank', 'BPSC', 'Combined Bank', '2025'")
    ap.add_argument("--family", help="text inside the employer family, e.g. 'Bank', 'Power', 'BPSC' (from data/exams.json)")
    ap.add_argument("--taker", help="exam taker / question setter, e.g. BUET, BIBM, IBA, DU, AUST, MIST")
    ap.add_argument("--year", help="year or range: 2025 or 2022-2026")
    ap.add_argument("--source", default="previous", choices=["previous", "practice", "both"],
                    help="MCQ only: real previous-year questions (default), book/coaching practice sets, or both")
    ap.add_argument("--min-asked", type=int, default=0, help="only questions asked in at least this many exams")
    ap.add_argument("--it-only", action="store_true", help="leave out GK, Bangla, English and Math")


def _years(spec):
    if not spec:
        return None
    a, _, b = spec.partition("-")
    return int(a), int(b or a)


def exam_filtered(args):
    return bool(args.exam or args.family or args.taker or args.year)


def exam_year(name):
    m = re.findall(r"\b(20\d\d|19\d\d)\b", re.sub(r"(\d{1,2})[.\-/](\d{1,2})[.\-/](\d{2})\b", r"\1.\2.20\3", name))
    return int(m[-1]) if m else None


def exam_ok(e, args, fam_of):
    """Does one exam entry {n, et} pass the --exam/--family/--taker/--year filters?"""
    if args.exam and args.exam.lower() not in e["n"].lower():
        return False
    if args.family and args.family.lower() not in fam_of.get(e["n"], "").lower():
        return False
    if args.taker and args.taker.lower() != e["et"].lower():
        return False
    ys = _years(args.year)
    if ys:
        y = exam_year(e["n"])
        if y is None or not ys[0] <= y <= ys[1]:
            return False
    return True


def matches(q, args, fam_of):
    if args.topic and q["topic"] not in {t.strip() for t in args.topic.split(",")}:
        return False
    if args.it_only and q["topic"] in GENERAL:
        return False
    if args.sub and args.sub.lower() not in q["sub"].lower():
        return False
    if getattr(args, "source", "both") != "both" and "src" in q and q["src"] != args.source:
        return False
    if args.text:
        hay = (q["q"] + " " + " ".join(q.get("o", []))).lower()
        if not all(w in hay for w in args.text.lower().split()):
            return False
    ex = q.get("ex", [])
    if args.min_asked and len(ex) < args.min_asked:
        return False
    if exam_filtered(args) and not any(exam_ok(e, args, fam_of) for e in ex):
        return False
    return True


def select(kind, args):
    fam_of = {e["name"]: e["family"] for e in exams()}
    return [q for q in load(kind) if matches(q, args, fam_of)]


def sample(items, n, seed=None):
    r = random.Random(seed)
    items = items[:]
    r.shuffle(items)
    return items[:n] if n else items


def source_line(q):
    names = [e["n"] + (f" (set by {e['et']})" if e["et"] and e["et"] != "N/A" else "") for e in q.get("ex", [])]
    bits = []
    if names:
        bits.append("Asked in: " + "; ".join(names))
    if q.get("ref"):
        bits.append("Book ref: " + "; ".join(q["ref"]))
    return " · ".join(bits)


def mcq_md(q, n, answer=True):
    out = [f"**{n}.** {q['q'].strip()}", ""]
    for i, o in enumerate(q["o"]):
        out.append(f"- ({LETTERS[i]}) {o}")
    if answer:
        a = q.get("a")
        out += ["", f"Answer: **({LETTERS[a]}) {q['o'][a]}**" if a is not None and a < len(q["o"]) else f"Answer: {q.get('at') or 'not given'}"]
        if q.get("conflict"):
            out.append("Note: the bank lists two different answers for this question in different places; verify before trusting it.")
    if q.get("issues"):
        out.append(f"Data warning: {', '.join(q['issues'])} (see SKILL.md, 'Damaged records').")
    src = source_line(q)
    if src:
        out.append(f"<sub>{src} · topic: {q['topic']} / {q['sub']} · id {q['id']}</sub>")
    return "\n".join(out)


def written_md(q, n):
    out = [f"**{n}.** {q['q'].strip()}", ""]
    src = source_line(q)
    out.append(f"<sub>{src + ' · ' if src else ''}topic: {q['topic']} / {q['sub']} · model answer: {q['file']}</sub>")
    return "\n".join(out)


def parser(desc):
    ap = argparse.ArgumentParser(description=desc)
    add_filters(ap)
    return ap
