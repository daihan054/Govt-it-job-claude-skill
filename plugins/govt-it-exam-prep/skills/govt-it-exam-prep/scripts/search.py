#!/usr/bin/env python3
"""Find previous-year (or practice) questions and print them as Markdown or JSON.

Examples
  python3 scripts/search.py --topic database --sub normalization --limit 10
  python3 scripts/search.py --exam "Bangladesh Bank" --year 2022-2026 --kind written
  python3 scripts/search.py --taker BUET --topic computer-networks --sub subnetting --kind written --limit 5
  python3 scripts/search.py --text "primary key" --limit 5 --no-answers
  python3 scripts/search.py --min-asked 3 --kind written            # questions repeated in 3+ exams
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import qbank  # noqa: E402


def main():
    ap = qbank.parser(__doc__.splitlines()[0])
    ap.add_argument("--kind", default="mcq", choices=["mcq", "written", "both"])
    ap.add_argument("--limit", type=int, default=20, help="0 = all")
    ap.add_argument("--random", action="store_true", help="random pick instead of most-repeated first")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--no-answers", action="store_true", help="hide MCQ answers (for self-testing)")
    ap.add_argument("--json", action="store_true", help="print raw records as JSON lines (one JSON object per line) instead of Markdown")
    args = ap.parse_args()

    kinds = ["mcq", "written"] if args.kind == "both" else [args.kind]
    for kind in kinds:
        found = qbank.select(kind, args)
        found = qbank.sample(found, 0, args.seed) if args.random else sorted(found, key=lambda q: -len(q.get("ex", [])))
        shown = found[:args.limit] if args.limit else found
        if args.json:
            for q in shown:
                print(json.dumps(q, ensure_ascii=False))
            continue
        print(f"## {kind.upper()}: {len(found)} found" + (f", showing {len(shown)}" if len(shown) < len(found) else ""), end="\n\n")
        for i, q in enumerate(shown, 1):
            print(qbank.mcq_md(q, i, not args.no_answers) if kind == "mcq" else qbank.written_md(q, i), end="\n\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
