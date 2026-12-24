#!/usr/bin/env python3
"""Measure the question pattern of any slice of the bank: which topics and subtopics come, how often, from which setter.

Examples
  python3 scripts/stats.py --exam "Bangladesh Bank"                 # pattern of all Bangladesh Bank papers
  python3 scripts/stats.py --family Bank --year 2024-2026            # recent bank exams
  python3 scripts/stats.py --taker BUET --kind written               # BUET-set written papers
  python3 scripts/stats.py --exam "Assistant Programmer" --topic database
  python3 scripts/stats.py --list-exams --family Power               # the exams behind a slice
"""
import collections, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import qbank  # noqa: E402


def bar(share, width=20):
    return "█" * round(share * width)


def main():
    ap = qbank.parser(__doc__.splitlines()[0])
    ap.add_argument("--kind", default="both", choices=["mcq", "written", "both"])
    ap.add_argument("--top", type=int, default=15, help="how many subtopics / repeated questions to list")
    ap.add_argument("--list-exams", action="store_true", help="list the matching exams instead of the pattern")
    args = ap.parse_args()

    if args.list_exams:
        ys = qbank._years(args.year)
        for e in qbank.exams():
            if args.exam and args.exam.lower() not in e["name"].lower():
                continue
            if args.family and args.family.lower() not in e["family"].lower():
                continue
            if args.taker and args.taker.lower() != e["taker"].lower():
                continue
            if ys and not (e["date"][:4].isdigit() and ys[0] <= int(e["date"][:4]) <= ys[1]):
                continue
            if args.source == "previous" and e["family"].startswith("Practice set"):
                continue
            print(f"- {e['name']} · {e['family']} · setter: {e['taker'] or 'unknown'} · MCQ {e['mcq']} · written {e['written']}")
        return 0

    kinds = ["mcq", "written"] if args.kind == "both" else [args.kind]
    for kind in kinds:
        qs = qbank.select(kind, args)
        print(f"# {kind.upper()} pattern — {len(qs)} questions match\n")
        if not qs:
            continue
        fam_of = {e["name"]: e["family"] for e in qbank.exams()}
        own = [e for q in qs for e in q.get("ex", []) if not qbank.exam_filtered(args) or qbank.exam_ok(e, args, fam_of)]
        exams = collections.Counter(e["n"] for e in own)
        takers = collections.Counter(e["et"] for e in {(e["n"], e["et"]): e for e in own}.values() if e["et"] and e["et"] != "N/A")
        print(f"From {len(exams)} exam papers that match the filters"
              + (f"; setters (papers): " + ", ".join(f"{t} {n}" for t, n in takers.most_common(6)) if takers else "") + "\n")
        if qbank.exam_filtered(args) and len(exams) <= 12:
            print("Papers: " + "; ".join(f"{n} ({c} Q)" for n, c in sorted(exams.items())) + "\n")
        topics = collections.Counter(q["topic"] for q in qs)
        print("## Topics\n")
        for t, n in topics.most_common():
            print(f"- {t:42s} {n:5d}  {n / len(qs):5.1%} {bar(n / len(qs))}")
        subs = collections.Counter((q["topic"], q["sub"]) for q in qs)
        print(f"\n## Top {args.top} subtopics\n")
        for (t, s), n in subs.most_common(args.top):
            print(f"- {s} ({t}) — {n}")
        rep = sorted(qs, key=lambda q: -len(q.get("ex", [])))[:args.top]
        rep = [q for q in rep if len(q.get("ex", [])) > 1]
        if rep:
            print(f"\n## Asked again and again\n")
            for q in rep:
                print(f"- [{len(q['ex'])} exams overall] {' '.join(q['q'].split())[:140]}")
            print("\n(Counts are per exact record. The same idea asked in other words is a separate record, and"
                  " same-day sister papers count as separate exams; see SKILL.md.)")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
