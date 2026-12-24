# Writing new questions in the Govt IT exam style

Read this before you write any brand-new question. The goal is a question a candidate could meet in the next
Bangladesh govt IT paper: same topics, same phrasing habits, same difficulty, but not a copy of an old one.

## Contents
1. Start from real questions
2. MCQ style
3. Written style
4. Language
5. Difficulty and traps
6. Checking your answer
7. Output format

## 1. Start from real questions

Before writing, pull 10–20 real questions of the same topic/subtopic (and the same employer or setter if the user named
one) with `scripts/search.py`. Read them for what is actually asked: which facts, which calculations, which code
patterns. Then write new questions that test the same idea from a different angle: change the numbers, the IP block,
the table, the code, the scenario, or ask the reverse fact. A new question that only swaps the option order or a word is
still a copy; don't present it as new.

Weight the topics the way the real papers do (see `exam-patterns.md`, or run `scripts/stats.py` for the employer the user
named). Inside a topic, prefer the subtopics with the biggest counts in `syllabus.md`.

## 2. MCQ style

What the real papers look like (measured over ~4,100 previous-year MCQs):
- Exactly four options in almost every question (a–d). Keep four.
- Short stems. Many are a phrase ending in a dash: "LTE means -", "Register circuit is not used in-".
  Many are fill-in-the-blank: "The ______ layer of the TCP/IP model is responsible for port binding."
- Common forms: definition / full form of an acronym; "Which of the following is NOT …"; which layer / port / command /
  normal form; a small calculation (subnet size, number base conversion, Big-O, binary/hex, data rate, probability);
  a C or Java code snippet with "Find the output"; statements (1)…(4) with combinations like "1, 3" as options.
- Distractors are near-misses of the right answer: the wrong expansion of the same acronym ("Long Term Evaluation" vs
  "Long Term Evolution"), the neighbouring layer, the off-by-one count, the common misconception. Avoid joke options.
- "None of the above" / "All of the above" appear but rarely; use them sparingly.
- Code: use fenced blocks (```c, ```java, ```sql). Keep snippets under ~15 lines and exam-realistic (macros, static
  variables, pointer arithmetic, post/pre increment, integer division, loops with break/continue, recursion).

## 3. Written style

Written papers (often set by BUET, BIBM, DU, IBA, AUST, MIST) mix these forms:
- "What is X? Explain with example/diagram." and "Difference between X and Y" (often two or three pairs, (i) (ii)).
- Calculations: subnetting from a given IP and mask (network, broadcast, usable range, number of hosts, the n-th subnet),
  CRC/checksum, Shannon/Nyquist capacity, page-replacement faults, CPU-scheduling Gantt charts with average waiting/TAT,
  K-map simplification, number-base conversion, FM/AM modulation numbers.
- Code: "Write a C program to …" (series sums, primes, factorial, Fibonacci, string reverse/palindrome, matrix, sorting),
  "Write the output of …" with a full program, SQL queries on a given table (create, insert, select with join / group by /
  having / subquery), Java OOP class design.
- Scenario questions (newer papers): a bank system, a security incident, a network to design; the candidate picks a
  model, a protocol, or a defence and justifies it.
- Where the bank records marks, a part is most often worth 5 (sometimes 2–4), and a whole question with sub-parts 10–20.
  Give marks when you write a set; if the user names an exam with a known mark plan (see the suggestion files), follow it.

## 4. Language

- IT questions are written in English (about 9 in 10). Keep IT questions in English even when you talk to the user in
  Bangla, unless they ask otherwise.
- GK, Bangla and many math/IQ questions are in Bangla, with Bangla digits in Bangla text (৩/৮, ৭/৮). Match that.
- Use the technical term as the papers do (TCP/IP, DBMS, BCNF), not a translated one.

## 5. Difficulty and traps

- Spread difficulty: about half direct recall, a third one-step application, the rest two-step reasoning or code tracing.
- Recent papers (2025–2026) lean on Networks, Security, OS and Math/analytical more than older ones; check
  `exam-patterns.md` → "By year".
- Ask only what is settled textbook knowledge or verifiable current fact. Avoid version-specific trivia that changes
  (latest software versions, "current" office holders) unless the user asks for current-affairs style and you can verify it.

## 6. Checking your answer

You are writing the answer key too, and a wrong key is worse than no question.
- Solve every calculation and trace every code snippet step by step before fixing the key. For code, if a tool to run
  code is available, run it.
- Make sure exactly one option is right; re-read each distractor and confirm it is wrong.
- For facts you are not sure of (dates, names, current affairs, standards numbers), check with web search if you can; if
  you cannot, leave that question out rather than guess.

## 7. Output format

Number the questions, give options as (a)–(d), and put the answer key after all the questions so the user can attempt
first. For each answer give a one- or two-line reason (the calculation, the trace, or the fact). Label the set clearly as
newly written questions, so nobody mistakes them for previous-year questions; when a question is modelled on a real one,
you can say which ("modelled on: BPDB Assistant Engineer 2023").
