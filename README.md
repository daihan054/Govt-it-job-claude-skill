# govt-it-exam-prep: a Claude skill for Bangladesh govt and bank IT job exams

This skill gives Claude a question bank of real Bangladesh government and bank IT job exams:

- about 7,500 MCQs and 3,500 written questions
- from 420+ papers, 2007–2026
- each question tagged with its employer, date and question setter (BUET, BIBM, DU, IBA …)

With the skill installed, Claude can:

- **explain the question pattern** of any exam (topic share, top subtopics, repeated questions, recent trend), with real counts;
- **give a priority suggestion** for a post, for example Bangladesh Bank AD (ICT), Combined Bank Assistant Programmer, BUET-set power jobs or BPSC;
- **fetch previous-year questions** exactly as they were printed, each with an "Asked in" line;
- **build a timed practice exam or model test** in the topic mix of a chosen exam, with an answer key, and grade your answers;
- **write brand-new questions** in the same style, with every answer and calculation worked out;
- **help with written and viva prep**: repeated written questions, model-answer links and candidates' viva experiences.

The data comes from the question bank at
[daihan054/Govt-it-question-bank-last-16-years-compact-it](https://github.com/daihan054/Govt-it-question-bank-last-16-years-compact-it).
Full explanations and model answers stay there; the skill links to them.

## Install

### Claude Code: as a plugin (recommended)

Inside Claude Code, run:

```
/plugin marketplace add daihan054/Govt-it-job-claude-skill
/plugin install govt-it-exam-prep@daihan-govt-it-skills
```

Or from a terminal:

```bash
claude plugin marketplace add daihan054/Govt-it-job-claude-skill
claude plugin install govt-it-exam-prep@daihan-govt-it-skills
```

Then start a new session, or run `/reload-plugins` in the open one. To check that the plugin is there, run `/plugin` or
`claude plugin list`. Claude uses the skill on its own when you ask about these exams. You can also call it by name with
`/govt-it-exam-prep:govt-it-exam-prep`.

To get a newer version later, run:

```
/plugin marketplace update daihan-govt-it-skills
```

### Claude Code: as a plain skill (no plugin)

Copy the skill folder into your personal skills folder:

```bash
git clone https://github.com/daihan054/Govt-it-job-claude-skill.git
mkdir -p ~/.claude/skills
cp -R Govt-it-job-claude-skill/plugins/govt-it-exam-prep/skills/govt-it-exam-prep ~/.claude/skills/
```

The skill is then available in every project. To use it in one project only, copy the folder to that project's
`.claude/skills/` folder instead. `/skills` lists the installed skills; if this one is missing, run `/reload-skills`.

### claude.ai (web and desktop app)

1. Download [`dist/govt-it-exam-prep.zip`](dist/govt-it-exam-prep.zip). On its GitHub page, press the download button.
2. In Claude, open **Settings → Capabilities** and turn on **Code execution and file creation**. Skills need it.
3. Open **Customize → Skills**, press **+**, choose **Create skill → Upload a skill**, and select the zip.
4. Make sure the skill is switched on, then start a new chat.

The zip holds the `govt-it-exam-prep/` folder at its root, as claude.ai expects. Skills work on the Free, Pro, Max, Ultra,
Team and Enterprise plans. On Team and Enterprise plans, an owner may have to allow skills first.

Help pages: [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude) and
[How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills).

### Claude API

Upload the skill folder through the Skills API and attach it to your requests with the code execution tool. See
[Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) and the
[Skills guide](https://platform.claude.com/docs/en/build-with-claude/skills-guide).

## Example prompts

You can write in English, Bangla or Banglish. Claude answers in Bangla script when you write in Bangla or Banglish.

- `Bangladesh Bank AD (ICT) er question pattern ki? Kon topic beshi ase?`
- `Combined Bank Assistant Programmer er jonno 50 MCQ er ekta model test banao, 40 minute, answer key shoho`
- `Show me the last 5 years' BUET-set written questions on subnetting`
- `Normalization er most repeated 5 ta MCQ dao, kon exam e esechilo shoho`
- `Write 10 new DBMS MCQs in the style of recent bank IT exams, with answers and explanations`
- `BPDB / DPDC er jonno kon topic gulo must-do?`
- `Sonali Bank Officer (IT) viva te ki ki jiggesh kore?`

## What is inside

```
.claude-plugin/marketplace.json             the plugin marketplace (name: daihan-govt-it-skills)
plugins/govt-it-exam-prep/
  .claude-plugin/plugin.json                the plugin
  skills/govt-it-exam-prep/                 the skill itself
    SKILL.md                                what Claude reads first: tasks and rules
    data/mcq.jsonl, written.jsonl           the questions, one JSON record per line
    data/exams.json                         every exam paper: employer family, date, setter, counts
    references/                             measured patterns, syllabus, question-writing guide,
                                            ready-made suggestions, viva experiences
    scripts/search.py, stats.py,            search, pattern statistics and practice-exam builder
            practice_exam.py                (Python 3, standard library only)
dist/govt-it-exam-prep.zip                  the skill zipped for claude.ai upload
tools/build_data.py, package.py             rebuild the data from the question bank, and the zip
```

You can also run the scripts yourself from the skill folder, for example:

```bash
cd plugins/govt-it-exam-prep/skills/govt-it-exam-prep
python3 scripts/stats.py --exam "Bangladesh Bank" --year 2023-2026
python3 scripts/search.py --topic database --sub normalization --min-asked 2
python3 scripts/practice_exam.py --like "Combined Bank Assistant Programmer" --n 50 --seed 7
```

Each script lists its options with `--help`.

## Updating the data

When the question bank gets new papers, rebuild the data and the zip, then commit:

```bash
python3 tools/build_data.py --repo /path/to/Govt-it-question-bank-last-16-years-compact-it
python3 tools/package.py
```

Raise `version` in `plugins/govt-it-exam-prep/.claude-plugin/plugin.json` and in `.claude-plugin/marketplace.json`, so that
plugin users get the update. claude.ai users must upload the new zip again.

## Limits

- The bank holds papers up to December 2026. Newer papers and current affairs are not in it.
- About 3% of MCQ records were damaged when the books were typed in, for example a lost figure, no marked answer or
  broken options. The skill flags them and keeps them out of practice exams.
- A suggestion is a probability taken from past papers, not a promise about the next one.
