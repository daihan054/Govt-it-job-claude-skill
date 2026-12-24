#!/usr/bin/env python3
"""Build a practice exam from real previous-year questions, with the topic mix of a chosen exam, and an answer key.

Examples
  python3 scripts/practice_exam.py --like "Bangladesh Bank" --n 70 --minutes 60
  python3 scripts/practice_exam.py --like "Combined Bank" --n 80 --written 5 --seed 7
  python3 scripts/practice_exam.py --quota "database=10,computer-networks=10,operating-system=5" --minutes 25
  python3 scripts/practice_exam.py --like BPSC --it-only --n 50 --year 2020-2026
The filters of search.py (--topic, --exam, --taker, --year, --it-only, ...) limit the pool the questions come from.
With --like, questions asked by the same employer family are used first; other papers only fill topics that run dry.
Records with data warnings (a missing figure, no answer, broken options) are left out unless --keep-flagged is given.
"""
import collections, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import qbank  # noqa: E402


def scale(counts, total):
    s = sum(counts.values())
    if not s:
        return {}
    raw = {k: v * total / s for k, v in counts.items()}
    out = {k: int(v) for k, v in raw.items()}
    for k in sorted(raw, key=lambda k: raw[k] - out[k], reverse=True)[:total - sum(out.values())]:
        out[k] += 1
    return {k: v for k, v in out.items() if v}


def main():
    ap = qbank.parser(__doc__.splitlines()[0])
    ap.add_argument("--like", help="copy the topic mix of exams whose name or family contains this text")
    ap.add_argument("--quota", help="explicit topic counts, e.g. 'database=8,computer-networks=7'")
    ap.add_argument("--n", type=int, default=50, help="number of MCQs (ignored with --quota)")
    ap.add_argument("--written", type=int, default=0, help="also add this many written questions")
    ap.add_argument("--minutes", type=int, help="time limit to print (default: about 0.8 min per MCQ)")
    ap.add_argument("--correct", type=float, default=1.0)
    ap.add_argument("--wrong", type=float, default=0.25, help="marks cut per wrong MCQ answer")
    ap.add_argument("--title", default="Practice exam")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--keep-flagged", action="store_true",
                    help="keep records with data warnings (missing figure, no answer, broken options); left out by default")
    args = ap.parse_args()

    pool = qbank.select("mcq", args)
    if not args.keep_flagged:
        pool = [q for q in pool if not q.get("issues")]
    near = set()
    if args.quota:
        quota = {k.strip(): int(v) for k, v in (p.split("=") for p in args.quota.split(","))}
    else:
        if args.like:
            fam = {e["name"]: e["family"] for e in qbank.exams()}
            like = args.like.lower()
            ref = [q for q in qbank.load("mcq") if q["src"] == "previous"
                   and any(like in e["n"].lower() or like in fam.get(e["n"], "").lower() for e in q["ex"])]
            if args.it_only:
                ref = [q for q in ref if q["topic"] not in qbank.GENERAL]
            if not ref:
                print(f"No previous MCQ matches --like {args.like!r}; try a shorter text (see stats.py --list-exams).", file=sys.stderr)
                return 1
            mix = collections.Counter(q["topic"] for q in ref)
            fams = {fam.get(e["n"], "") for q in ref for e in q["ex"] if like in e["n"].lower() or like in fam.get(e["n"], "").lower()}
            near = {q["id"] for q in pool if any(fam.get(e["n"], "") in fams for e in q["ex"])}
        else:
            mix = collections.Counter(q["topic"] for q in pool)
        quota = scale(mix, args.n)

    by_topic = collections.defaultdict(list)
    for q in pool:
        by_topic[q["topic"]].append(q)
    picked, short = [], 0
    for t, n in quota.items():
        cand = by_topic.get(t, [])
        if near:   # with --like, questions from the same employer family come first
            cand = qbank.sample([q for q in cand if q["id"] in near], 0, args.seed) + \
                qbank.sample([q for q in cand if q["id"] not in near], 0, args.seed)
            got = cand[:n]
        else:
            got = qbank.sample(cand, n, args.seed)
        short += n - len(got)
        picked += got
    if short:   # a topic ran dry: fill from the rest of the pool
        rest = [q for q in pool if q not in picked]
        picked += qbank.sample(rest, short, args.seed)
    picked = qbank.sample(picked, 0, args.seed)

    wpool = qbank.select("written", args)
    if args.like:
        like = args.like.lower()
        near = [q for q in wpool if any(like in e["n"].lower() for e in q["ex"])]
        wpool = near or wpool
    written = sorted(qbank.sample(wpool, 0, args.seed), key=lambda q: -q.get("asked", 0))[:args.written] if args.written else []

    minutes = args.minutes or max(10, round(len(picked) * 0.8))
    full = len(picked) * args.correct
    print(f"# {args.title}\n")
    print(f"MCQ: {len(picked)} · Full marks: {full:g} · Time: {minutes} minutes · "
          f"+{args.correct:g} for a right answer, −{args.wrong:g} for a wrong one, 0 if left blank\n")
    mix = collections.Counter(q["topic"] for q in picked)
    print("Topic mix: " + ", ".join(f"{t} {n}" for t, n in mix.most_common()) + "\n")
    for i, q in enumerate(picked, 1):
        print(f"**{i}.** {q['q'].strip()}\n")
        for j, o in enumerate(q["o"]):
            print(f"- ({qbank.LETTERS[j]}) {o}")
        print()
    if written:
        print("## Written part\n")
        for i, q in enumerate(written, 1):
            print(f"**W{i}.** {q['q'].strip()}\n")
    print("---\n\n## Answer key\n")
    print("| # | Answer | Topic / subtopic | Asked in |\n|---|---|---|---|")
    for i, q in enumerate(picked, 1):
        a = q.get("a")
        ans = f"({qbank.LETTERS[a]}) {q['o'][a]}" if a is not None and a < len(q["o"]) else (q.get("at") or "?")
        asked = "; ".join(e["n"] for e in q["ex"][:2]) + (" …" if len(q["ex"]) > 2 else "")
        flag = " ⚠ verify" if q.get("conflict") else ""
        print(f"| {i} | {ans.replace('|', '/')}{flag} | {q['topic']} / {q['sub']} | {asked.replace('|', '/')} |")
    if written:
        print("\n### Written: where the model answers are\n")
        for i, q in enumerate(written, 1):
            print(f"- W{i}: {q['file']} ({q['topic']} / {q['sub']}; asked in {q.get('asked', 0)} exams)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
