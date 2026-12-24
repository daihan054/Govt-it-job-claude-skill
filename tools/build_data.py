#!/usr/bin/env python3
"""Rebuild the skill's data and generated references from the question-bank repo.

    python3 tools/build_data.py --repo "../Govt-it-BD-question-bank-encyclopedia"

Reads the bank with the repo's own parser (live-it-mcq-website/bank.py), so questions, options,
answers, subtopics and exam tags are exactly what the repo holds. Writes:
  govt-it-exam-prep/data/mcq.json           JSON array, one MCQ per line
  govt-it-exam-prep/data/written.json       JSON array, one written question per line
  govt-it-exam-prep/data/exams.json         every exam: organisation, family, date, exam taker, topic mix
  govt-it-exam-prep/references/syllabus.md  topic -> subtopic tree with counts
  govt-it-exam-prep/references/exam-patterns.md   generated pattern statistics
  govt-it-exam-prep/references/suggestions/, references/viva/   copies of the repo's suggestion and viva notes
"""
import argparse, collections, json, re, shutil, sys
from pathlib import Path
from urllib.parse import quote, urljoin

HERE = Path(__file__).resolve().parent.parent
SKILL = HERE / "skills" / "govt-it-exam-prep"
REPO_URL = "https://github.com/daihan054/Govt-it-BD-question-bank-encyclopedia/blob/main/"

GENERAL = {"gk", "bangla", "english", "math"}
NAMES = {
    "ai-and-ml": "AI & ML", "algorithm": "Algorithm", "bangla": "Bangla", "c-programming": "C Programming",
    "cloud-computing": "Cloud Computing", "compiler-and-toc": "Compiler & TOC", "computer-fundamental": "Computer Fundamentals",
    "computer-network-security": "Network Security", "computer-networks": "Computer Networks (incl. Data Communication)",
    "data-structure": "Data Structure", "database": "Database", "dld": "Digital Logic Design",
    "electrical-and-electronics": "Electrical & Electronics", "english": "English", "gk": "General Knowledge",
    "image-processing": "Image Processing & Graphics", "math": "Math & Analytical", "mechanical-engineering": "Mechanical",
    "microprocessor-and-computer-architecture": "Microprocessor & Computer Architecture", "ms-office": "MS Office",
    "oop": "OOP (Java/C++)", "operating-system": "Operating System (incl. Linux)", "programming-languages": "Programming Languages",
    "software-engineering": "Software Engineering", "web-technology": "Web Technology",
}

FAMILIES = [   # first match wins
    ("Bangladesh Bank", r"\bBangladesh Bank\b|\bBB\b"),
    ("Bank & financial", r"\bBanks?\b|\bBKB\b|\bRAKUB\b|\bBDBL\b|\bBASIC\b|\bICB\b|\bSonali\b|\bJanata\b|\bAgrani\b|\bRupali\b|"
                         r"\bPKB\b|\bPalli Sanchay\b|\bBHBFC\b|\bInvestment\b|\bInsurance\b|\bSBC\b|\bJBC\b|\bIDRA\b|\bSEC\b|\bFinance\b"),
    ("BPSC / Ministry", r"\bBPSC\b|\bMinistry\b|\bBCS\b|\bPSC\b"),
    ("Power & energy", r"\bBPDB\b|\bDPDC\b|\bDESCO\b|\bNESCO\b|\bWZPDCL\b|\bNWPGCL\b|\bPGCB\b|\bBREB\b|\bREB\b|\bRPCL\b|\bEGCB\b|\bAPSCL\b|"
                       r"\bBR-?Powergen\b|\bPetrobangla\b|\bBGDCL\b|\bBakhrabad\b|\bTitas\b|\bKarnaphuli\b|\bKGDCL\b|\bJGTDSL\b|\bPGCL\b|\bSGCL\b|"
                       r"\bSGFL\b|\bBGFCL\b|\bBAPEX\b|\bGTCL\b|\bRPGCL\b|\bBCMCL\b|\bMPMCL\b|\bCPGCBL\b|\bCoal\b|\bNuclear\b|\bNPCBL\b|\bBPC\b|"
                       r"\bPower\b|\bGas\b|\bEnergy\b|\bElectric"),
    ("Telecom & ICT", r"\bBTCL\b|\bBTRC\b|\bTeletalk\b|\bBCC\b|\bICT Division\b|\bDoICT\b|\ba2i\b|\bBCSIR\b|\bBSCL\b|\bSatellite\b|\bPost\b|\bTSS\b"),
    ("Education & research", r"\bUniversity\b|\bBUET\b|\bDU\b|\bNU\b|\bBIDS\b|\bBARC\b|\bBANBEIS\b|\bNSDA\b|\bNCTB\b|\bEducation\b|\bInstitute\b|\bPolytechnic\b"),
]
ROLE = re.compile(r"\b(Assistant|Asst\.?|Senior|Sr\.?|Junior|Jr\.?|Deputy|Sub-?Assistant|Executive|Programmer|Officer|Engineer|Manager|"
                  r"Maintenance|Computer|System|Network|Data|Database|Lecturer|Instructor|AD|Director|Analyst|Operator|IT|ICT|Technical)\b")


NOT_EXAM = re.compile(r"Practice Set|current affairs|habib collection|Coaching|Model Test", re.I)


def family(name):
    if NOT_EXAM.search(name):
        return "Practice set (not a real exam)"
    for fam, rx in FAMILIES:
        if re.search(rx, name, re.I if fam == "Bank & financial" else 0):
            return fam
    if ROLE.match(name):
        return "Employer not named"
    return "Other govt / autonomous"


def exam_date(name):
    m = re.search(r"(\d{1,2})[.\-/](\d{1,2})[.\-/](\d{4}|\d{2})\b", name)
    if m:
        y = m.group(3) if len(m.group(3)) == 4 else "20" + m.group(3)
        return f"{y}-{int(m.group(2)):02d}-{int(m.group(1)):02d}"
    ys = re.findall(r"\b(20\d\d|19\d\d)\b", name)
    return ys[-1] if ys else ""


def org_of(name):
    base = re.sub(r"\s*\d{1,2}[.\-/]\d{1,2}[.\-/]\d{2,4}.*$", "", name)
    m = ROLE.search(base)
    if m and m.start() == 0:
        return ""                     # the name starts with the post: no employer given
    return (base[:m.start()].strip(" -,(") if m else base) or base


def parts(tag):
    """[(exam name, exam taker, book reference)] from a question's source tag."""
    out = []
    for part in re.split(r"\]\*?\s*,\s*\*?\[", tag or ""):
        part = part.strip()
        if not part:
            continue
        et = re.search(r"\(ET:\s*([^)]+)\)", part)
        ref = re.search(r"\b(CMPCT|NPU PreliAna|BTBX)\b\s*([^\s(\]]*(?:\s*[-,]\s*\d+)?)", part)
        name = re.split(r"\bNPU PreliAna\b|\bCMPCT\b|\bBTBX\b|\(ET\b", part)[0]
        name = re.sub(r"\s*:\s*(?=\d)|(?<=\))\s*-\s*(?=\d)", " ", name)   # "Programmer: 2019" == "Programmer 2019"
        name = re.sub(r"\s+", " ", name).strip(" ,;-:")
        if part.lower().startswith(("npu preliana", "coaching exam")):
            name = ""
        out.append((name, (et.group(1).strip() if et else ""), (ref.group(0).strip() if ref else "")))
    return out


CANON = {}


def name_key(name):
    return re.sub(r"[^a-z0-9.]", "", re.sub(r"[-/]", ".", name.lower()))


def set_canon(tags):
    """Spellings of one paper that differ only in punctuation or date separators get its most used spelling."""
    seen = collections.defaultdict(collections.Counter)
    for tag in tags:
        for n, _, _ in parts(tag):
            if n:
                seen[name_key(n)][n] += 1
    for spell in seen.values():
        best = spell.most_common(1)[0][0]
        for n in spell:
            CANON[n] = best


def uniq(ps):
    """One entry per exam name (a name can repeat when two books list the same question), keeping a known setter."""
    out = {}
    for n, et, _ in ps:
        n = CANON.get(n, n)
        if n and (n not in out or (not out[n] and et)):
            out[n] = et
    return [{"n": n, "et": et} for n, et in out.items()]


LEAKED = re.compile(r"\s*\n?\s*\*\*\s*(উত্তর|Answer)\s*:[^*]*\*\*\s*$")
TAIL = re.compile(r"\s*<details>.*$", re.S)
FIGURE = re.compile(r"\b(following|given|above|below)\s+(graph|figure|diagram|image|picture|circuit|chart|tree)\b|চিত্র", re.I)


def clean_mcq(q, options):
    """Return (question, options, issues). Only parser leftovers are removed; the printed wording is kept."""
    text = TAIL.sub("", q).rstrip()
    opts = [LEAKED.sub("", o).rstrip() for o in options]
    issues = []
    if len(opts) < 2:
        issues.append("not-mcq")
    elif any(not o.strip() for o in opts) or len({o.strip().lower() for o in opts}) < len(opts):
        issues.append("duplicate-or-empty-options")
    allt = text + "\n" + "\n".join(opts)
    if re.search(r"</?\s*(details|summary|blockquote)\b|\*\*\s*(উত্তর|Answer)\s*:", allt, re.I):
        issues.append("markup")
    if FIGURE.search(text) and "|" not in text and "```" not in text:
        issues.append("figure-missing")
    if re.search(r"\\\\|\\[{}]", allt):
        issues.append("broken-latex")
    return text, opts, issues


def write_records(path, recs):
    """A JSON array with one record per line: valid JSON for every tool, and still easy to grep."""
    path.write_text("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in recs) + "\n]\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, help="path of the Govt-it-question-bank repo")
    repo = Path(ap.parse_args().repo).resolve()
    sys.path.insert(0, str(repo / "live-it-mcq-website"))
    import bank  # noqa: E402  the repo's own parser
    mcq, written = bank.load(), bank.load_written()
    set_canon(q["tag"] for q in mcq + written)

    data = SKILL / "data"
    data.mkdir(parents=True, exist_ok=True)
    exams = {}

    def note(name, et, topic, kind):
        if not name:
            return
        e = exams.setdefault(name, {"name": name, "org": org_of(name), "family": family(name), "date": exam_date(name),
                                    "taker": "", "mcq": 0, "written": 0,
                                    "mcq_topics": collections.Counter(), "written_topics": collections.Counter()})
        if et and et != "N/A" and not e["taker"]:
            e["taker"] = et
        e[kind] += 1
        e[kind + "_topics"][topic] += 1

    src_file = {"previous": "1. All-previous-year-answer/mcq-answers/{}.md", "practice": "3. Practice-answer-only/mcq-answer/{}.md"}
    mrecs = []
    for q in mcq:
        if True:
            ps = parts(q["tag"])
            ex = uniq(ps)
            for e in ex:
                note(e["n"], e["et"], q["topic"], "mcq")
            text, opts, issues = clean_mcq(q["q"], q["options"])
            if q["answer"] is None and "not-mcq" not in issues:
                issues.append("no-answer")
            rec = {"id": q["id"], "topic": q["topic"], "sub": q["sub"], "src": q["source"], "q": text, "o": opts,
                   "a": q["answer"], "at": q.get("answerText") or "",
                   "ex": ex,
                   "ref": list(dict.fromkeys(r for _, _, r in ps if r)),
                   "file": REPO_URL + quote(src_file[q["source"]].format(q["topic"]))}
            if q.get("conflict"):
                rec["conflict"] = True
            if issues:
                rec["issues"] = issues
            mrecs.append(rec)
    write_records(data / "mcq.json", mrecs)
    wrecs = []
    for q in written:
        if True:
            ps = parts(q["tag"])
            ex = uniq(ps)
            for e in ex:
                note(e["n"], e["et"], q["topic"], "written")
            rec = {"id": q["id"], "topic": q["topic"], "sub": q["sub"], "q": TAIL.sub("", q["q"]).rstrip(),
                   "ex": ex, "ref": list(dict.fromkeys(r for _, _, r in ps if r)),
                   "asked": q.get("asked", 0),
                   "file": REPO_URL + quote(f"1. All-previous-year-answer/written-answers/{q['topic']}.md")}
            wrecs.append(rec)
    write_records(data / "written.json", wrecs)
    for old in ("mcq.jsonl", "written.jsonl"):
        (data / old).unlink(missing_ok=True)
    elist = sorted(exams.values(), key=lambda e: (e["date"], e["name"]), reverse=True)
    for e in elist:
        for k in ("mcq_topics", "written_topics"):
            e[k] = dict(e[k].most_common())
    (data / "exams.json").write_text(json.dumps(elist, ensure_ascii=False, indent=0), encoding="utf-8")

    write_syllabus(mcq, written)
    write_patterns(mcq, written, elist)
    copy_notes(repo)
    print(f"{len(mcq)} MCQ, {len(written)} written, {len(elist)} exams -> {SKILL}")


def write_syllabus(mcq, written):
    m, w = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
    for q in mcq:
        if q["source"] == "previous":
            m[q["topic"]][q["sub"]] += 1
    for q in written:
        w[q["topic"]][q["sub"]] += 1
    topics = sorted(set(m) | set(w), key=lambda t: -(sum(m[t].values()) + sum(w[t].values())))
    out = ["# Syllabus: topics and subtopics with previous-year question counts", "",
           "Generated from the question bank by tools/build_data.py. Counts are previous-year questions "
           "(MCQ from real exams, written from real exams). Bigger counts mean the subtopic is asked more often. "
           "Topic keys (in brackets) are what scripts/search.py takes for --topic.", ""]
    for t in topics:
        kind = "General" if t in GENERAL else "IT"
        out += [f"## {NAMES.get(t, t)} [`{t}`] ({kind}) — MCQ {sum(m[t].values())} · Written {sum(w[t].values())}", ""]
        if m[t]:
            out.append("- MCQ: " + "; ".join(f"{s} ({n})" for s, n in m[t].most_common()))
        if w[t]:
            out.append("- Written: " + "; ".join(f"{s} ({n})" for s, n in w[t].most_common()))
        out.append("")
    (SKILL / "references" / "syllabus.md").parent.mkdir(parents=True, exist_ok=True)
    (SKILL / "references" / "syllabus.md").write_text("\n".join(out), encoding="utf-8")


def table(rows, head):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return out


def write_patterns(mcq, written, elist):
    elist = [e for e in elist if not e["family"].startswith("Practice set")]
    prev = [q for q in mcq if q["source"] == "previous"]
    out = ["# Govt IT job exam patterns (generated)", "",
           "Generated by tools/build_data.py from every previous-year question in the bank. Use these numbers to "
           "judge what is important; they are measured, not guessed.", ""]
    out += [f"- Previous-year MCQ: {len(prev)} · practice MCQ (book/coaching sets): {len(mcq) - len(prev)} · written: {len(written)}",
            f"- Distinct exams tagged: {len(elist)}", ""]

    # topic weight overall, MCQ vs written
    tm, tw = collections.Counter(q["topic"] for q in prev), collections.Counter(q["topic"] for q in written)
    allt = sorted(set(tm) | set(tw), key=lambda t: -(tm[t] / max(1, len(prev)) + tw[t] / max(1, len(written))))
    out += ["## Topic weight (share of all previous-year questions)", ""]
    out += table([(NAMES.get(t, t), tm[t], f"{tm[t] / len(prev):.1%}", tw[t], f"{tw[t] / len(written):.1%}") for t in allt],
                 ["Topic", "MCQ", "MCQ share", "Written", "Written share"])
    out.append("")

    # by exam family
    fam_topics = collections.defaultdict(collections.Counter)
    fam_exams = collections.Counter()
    for e in elist:
        fam_exams[e["family"]] += 1
        fam_topics[e["family"]].update(e["mcq_topics"]); fam_topics[e["family"]].update(e["written_topics"])
    out += ["## By employer family", "",
            "Each family's top topics (MCQ + written together, general subjects included). Families are matched from the "
            "employer's name, so a few exams can land in the wrong row.", ""]
    rows = []
    for fam, n in fam_exams.most_common():
        tot = sum(fam_topics[fam].values())
        top = ", ".join(f"{NAMES.get(t, t)} {c / tot:.0%}" for t, c in fam_topics[fam].most_common(8))
        rows.append((fam, n, tot, top))
    out += table(rows, ["Family", "Exams", "Questions", "Top topics (share)"])
    out.append("")

    # exam takers
    taker_topics = collections.defaultdict(collections.Counter)
    taker_exams = collections.Counter()
    for e in elist:
        if e["taker"]:
            taker_exams[e["taker"]] += 1
            taker_topics[e["taker"]].update(e["mcq_topics"]); taker_topics[e["taker"]].update(e["written_topics"])
    out += ["## By exam taker (question setter)", "",
            "The `ET:` part of a tag says which body set the paper. The same setter tends to reuse its own style.", ""]
    rows = []
    for t, n in taker_exams.most_common(12):
        tot = sum(taker_topics[t].values())
        rows.append((t, n, ", ".join(f"{NAMES.get(k, k)} {c / tot:.0%}" for k, c in taker_topics[t].most_common(6))))
    out += table(rows, ["Exam taker", "Exams", "Top topics"])
    out.append("")

    # by year
    year_topics = collections.defaultdict(collections.Counter)
    for e in elist:
        y = e["date"][:4]
        if y.isdigit():
            year_topics[y].update(e["mcq_topics"]); year_topics[y].update(e["written_topics"])
    out += ["## By year (trend)", ""]
    rows = []
    for y in sorted(year_topics, reverse=True)[:8]:
        tot = sum(year_topics[y].values())
        rows.append((y, tot, ", ".join(f"{NAMES.get(k, k)} {c / tot:.0%}" for k, c in year_topics[y].most_common(6))))
    out += table(rows, ["Year", "Questions", "Top topics"])
    out.append("")

    # hottest subtopics
    sub = collections.Counter((q["topic"], q["sub"]) for q in prev)
    wsub = collections.Counter((q["topic"], q["sub"]) for q in written)
    out += ["## Most-asked MCQ subtopics", ""]
    out += table([(NAMES.get(t, t), s, n) for (t, s), n in sub.most_common(30)], ["Topic", "Subtopic", "MCQ"])
    out += ["", "## Most-asked written subtopics", ""]
    out += table([(NAMES.get(t, t), s, n) for (t, s), n in wsub.most_common(30)], ["Topic", "Subtopic", "Written"])
    out.append("")

    # repeats
    rep = sorted(written, key=lambda q: -q.get("asked", 0))
    out += ["## Written questions asked in the most exams", "",
            "A question asked again and again is the safest bet for the next paper.", ""]
    out += table([(q.get("asked", 0), NAMES.get(q["topic"], q["topic"]), re.sub(r"\s+", " ", q["q"])[:110].replace("|", "/"))
                  for q in rep[:25]], ["Exams", "Topic", "Question"])
    mrep = sorted(prev, key=lambda q: -len(q["exams"]))
    out += ["", "## MCQs asked in the most exams", ""]
    out += table([(len(q["exams"]), NAMES.get(q["topic"], q["topic"]), re.sub(r"\s+", " ", q["q"])[:110].replace("|", "/"))
                  for q in mrep[:25]], ["Exams", "Topic", "Question"])
    out.append("")
    (SKILL / "references" / "exam-patterns.md").write_text("\n".join(out), encoding="utf-8")


def copy_notes(repo):
    for src, dst in ((repo / "Suggestion", SKILL / "references" / "suggestions"), (repo / "viva-experience", SKILL / "references" / "viva")):
        if dst.exists():
            shutil.rmtree(dst)
        for f in sorted(src.rglob("*.md")):
            rel = f.relative_to(src)
            name = re.sub(r"[^A-Za-z0-9._-]+", "-", str(rel).replace("/", "--")).strip("-").lower()
            (dst / name).parent.mkdir(parents=True, exist_ok=True)
            text = f.read_text(encoding="utf-8")
            text = re.sub(r"!\[[^\]]*\]\((?!https?:)[^)]*\)", "", text)   # local images are not shipped
            base = REPO_URL + quote(str(f.parent.relative_to(repo))) + "/"
            text = re.sub(r"\]\((?!https?:|#|mailto:)([^)\s]+)\)",
                          lambda m: "](" + urljoin(base, m.group(1)) + ")", text)   # repo links -> GitHub
            (dst / name).write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
