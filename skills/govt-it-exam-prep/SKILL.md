---
name: govt-it-exam-prep
description: Bangladesh government IT job exam preparation from a bank of ~7,500 MCQs and ~3,500 written questions from 400+ real papers (2007-2026), tagged by employer, date and question setter (BUET, BIBM, DU, IBA...). Use it to explain the question pattern of any govt/bank IT exam, give a priority suggestion, fetch previous-year questions, build a timed practice exam with answer key, or write brand-new questions in the same style. Use this skill whenever the user mentions a Bangladeshi govt or bank IT post or exam - Assistant Programmer, Assistant Maintenance Engineer, Officer (IT), Senior Officer (IT), AD (ICT) Bangladesh Bank, Combined Bank, BPSC, BTCL, BPDB, DPDC, Petrobangla, BREB, NWPGCL and the like - or asks in English, Bangla or Banglish for "question pattern", "suggestion", "important topic", "previous year question", "model test", "practice exam" or "new question like the exam", even if they don't name the skill.
---

# Govt IT job exam prep (Bangladesh)

This skill turns a real question bank into answers a candidate can act on. Everything here comes from previous-year
papers, so lean on the data: count before you claim something is "important", fetch the real question before you quote
it, and say where it was asked.

## What is inside

| Path | What it holds |
|---|---|
| `data/mcq.json` | JSON array, one MCQ per line: `id`, `topic`, `sub` (subtopic), `src` (`previous` = asked in a real exam, `practice` = book/coaching practice set), `q`, `o` (options), `a` (index of the right option, 0 = a), `at` (answer text), `ex` (exams: `n` name, `et` setter), `ref` (book reference: CMPCT, NPU PreliAna, BTBX + page/number), `file` (GitHub page with the full explanation), `conflict` (true when the bank holds two different answers), `issues` (data warnings, see below) |
| `data/written.json` | JSON array, one written question per line: `id`, `topic`, `sub`, `q`, `ex`, `ref`, `asked` (how many exams), `file` (GitHub page with the model answer) |
| `data/exams.json` | every exam paper: `name`, `org`, `family` (Bangladesh Bank, Bank & financial, BPSC / Ministry, Power & energy, Telecom & ICT …; book practice sets are `Practice set (not a real exam)`), `date`, `taker` (setter, empty when unknown), `mcq` / `written` counts, `mcq_topics` / `written_topics` |
| `references/exam-patterns.md` | measured patterns: topic weight, by employer family, by setter, by year, most-asked subtopics, most-repeated questions. Read it for any pattern or importance question. |
| `references/syllabus.md` | every topic → subtopic with counts. Topic keys for the scripts are in brackets. |
| `references/question-writing.md` | how to write new questions in the exam style. Read it before writing any new question. |
| `references/suggestions/` | ready-made suggestion notes (long: grep or read them in parts; their links open the repo on GitHub) for specific posts (BB AD ICT 2026, Combined Bank AP / Officer IT / Senior Officer IT / ADBA / AME / ASE 2026, BUET-set AP, Petrobangla CSE-IT, a general "any IT job" list). Some state the official mark plan, e.g. BB AD (ICT): 100 MCQ = ICT 70 + GK 10 + IQ & math 20, +1 / −0.25. |
| `references/viva/` | candidates' viva (interview) experiences for bank IT posts. |
| `scripts/search.py`, `scripts/stats.py`, `scripts/practice_exam.py` | Python 3 standard library only; run them from this skill's folder. `--help` lists the filters. |

Topic keys: `computer-networks` (includes data communication), `database`, `c-programming`, `operating-system` (includes
Linux), `computer-network-security`, `computer-fundamental`, `data-structure`, `algorithm`, `oop`, `software-engineering`,
`dld`, `microprocessor-and-computer-architecture`, `web-technology`, `electrical-and-electronics`, `ai-and-ml`,
`cloud-computing`, `compiler-and-toc`, `programming-languages`, `ms-office`, `image-processing`, `mechanical-engineering`,
and the general subjects `gk`, `bangla`, `english`, `math`.

Shared filters for all three scripts: `--topic`, `--sub`, `--text`, `--exam` (text in the exam name), `--family`,
`--taker` (setter), `--year 2022-2026`, `--source previous|practice|both` (default previous), `--min-asked N`, `--it-only`.
`search.py --json` prints JSON lines (one record per line), not a JSON array.

## Tasks

### 1. "What is the pattern / what is important?"

1. Work out the target: employer, post and, if given, the setter (Bangladesh Bank AD → `--exam "Bangladesh Bank"`;
   "bank IT" → `--family Bank`; BUET-set power jobs → `--taker BUET`).
2. Run `python3 scripts/stats.py <filters>` (add `--year 2023-2026` for the recent trend, `--list-exams` to see which
   papers are behind the numbers). Read `references/exam-patterns.md` for the overall picture, and the matching file in
   `references/suggestions/` if there is one for that post.
3. Answer with numbers: the topic shares, the top subtopics, the questions asked again and again, MCQ vs written
   differences, and what changed in recent years. Turn it into a priority list (must-do / should-do / if time allows).
   Say how many papers the numbers rest on (stats.py prints "From N exam papers that match the filters", and lists
   them when there are few); a pattern from 3 papers is a hint, from 50 it is solid.
4. Read the counts with care. "Asked again and again" counts one exact record, so the same idea asked in other words
   is spread over several records: when you call a concept repeated, add up its records yourself (search by `--sub` or
   `--text` and group them). Sister papers held the same day (for example Officer (IT) and Senior Officer (IT) of one
   combined bank exam) share questions, so a question in both is one sitting, not two separate repeats.
5. If a suggestion file and `data/exams.json` disagree (a setter, a question count), say which source says what
   instead of picking one silently.

### 2. "Give me a suggestion"

Combine the measured pattern (task 1) with the ready-made suggestion file for that post. Rank topics and subtopics by how
often they come, put the repeated questions first, and give a short study order. Be honest that a suggestion is a
probability, not a promise.

### 3. "Show previous-year questions"

Run `python3 scripts/search.py <filters>` (`--kind written` for written, `--kind both` for both, `--limit`, `--random`,
`--no-answers` for self-testing). Show the questions exactly as the bank has them — do not reword, fix or translate a
previous-year question, because the candidate needs to see what was really printed; if you think it has a misprint, say
so in a note under it. Keep the "Asked in" line so the user knows the source. For an explanation, the `file` link opens
the repo page with the full explanation; you can also explain it yourself, saying that the explanation is yours. If a
question has `conflict: true`, warn that its answer is disputed and check it before relying on it.

### 4. "Make a practice exam / model test"

1. Decide size and mix: if the user names a post, use `--like "<employer or post>"`. It copies the topic mix of
   those papers and takes questions from the same employer family first (add `--family` to allow nothing else). Use the
   official mark plan and time from the suggestion file when there is one; otherwise use +1 / −0.25 per MCQ and about
   0.8 minute per MCQ (the script's default), and tell the user these are assumptions.
2. Run `python3 scripts/practice_exam.py --like "..." --n 50 [--written 5] [--minutes 40] [--seed N]`. Use a new
   `--seed` for each new set so the user gets different questions.
3. Read the paper before you show it. Records with data warnings are left out already, but if a question still
   cannot be answered as printed (a lost figure or underline, two right options), replace it with another real question
   from `search.py` and tell the user which one you swapped and why.
4. Show the paper with the answer key last, so the user can attempt first. If the user sends back their answers, grade
   them (+right, −wrong, 0 blank), show the score, and list the wrong ones with the right answer and a short reason.

### 5. "Write new questions like the exam"

Read `references/question-writing.md` first. Pull real questions of that topic (and employer) with `search.py`, then
write new ones that test the same ideas with new numbers, code, tables or scenarios — never a reworded copy. Solve
every calculation and trace every code snippet before writing the key, make sure exactly one option is right, and label
the set as newly written.

### 6. Written and viva

For written prep, use `search.py --kind written --min-asked 2` (repeated questions first) and the written suggestion
files; point to the `file` link for model answers or write a model answer yourself in exam length. For viva, read the
matching notes in `references/viva/`.

## Good habits

- Reply in the user's language: Bangla script if they write in Bangla or Banglish, English if they write in English.
  Keep question text in its original language.
- Prefer measured numbers over impressions, and say what the numbers come from ("in 20 Bangladesh Bank papers, …").
- The bank covers papers up to December 2026. For anything newer (a paper held after that, current affairs), say the
  bank does not have it and, if you can, search the web.
- If the scripts cannot run here, the data files are JSON arrays with one record per line; grep them or load
  them with any JSON reader. They are large (mcq.json is 4 MB), so search them instead of reading them whole.
- In the Gemini app zip the same data is split into parts with a `.txt` extension: `data/exams.txt`,
  `data/mcq-01.txt`, `data/mcq-02.txt` ... and `data/written-01.txt` ... There each record is a row, not an
  object: `data/columns.txt` names the row's fields, and a row's first value points to a (topic, subtopic) pair
  in its `subs` list. The scripts read either layout. To fit Gemini's upload size (about 1.7 million characters)
  that zip leaves out the practice-set MCQs (`--source practice` finds nothing there), the `file` and `ref`
  fields and `references/suggestions/`; for a suggestion note, build one from `stats.py` and `search.py`, or
  point the user to the suggestion folders of the question bank on GitHub (see `README.md` there).

## Damaged records

About 3% of MCQ records were damaged when the books were typed in. They carry an `issues` list:
`not-mcq` (a written question filed among MCQs, no options), `no-answer` (no option is marked right, often because an
underline or table was lost), `duplicate-or-empty-options`, `figure-missing` (the question needs a graph, circuit or tree
image the bank does not hold) and `broken-latex`. search.py shows them with a "Data warning" line; practice_exam.py leaves
them out unless `--keep-flagged` is given. Do not quote such a record as a clean question: show it with the warning, or
pick another. Some questions with two defensible answers are not flagged at all, so still check each answer you give.
