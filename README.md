# govt-it-exam-prep: an AI skill for Bangladesh govt and bank IT job exams

This skill gives an AI assistant (Claude, Gemini, Antigravity and other agents) a question bank of real Bangladesh government and bank IT job exams:

- about 7,500 MCQs and 3,500 written questions
- from 420+ papers, 2007–2026
- each question tagged with its employer, date and question setter (BUET, BIBM, DU, IBA …)

With the skill installed, the AI can:

- **explain the question pattern** of any exam (topic share, top subtopics, repeated questions, recent trend), with real counts;
- **give a priority suggestion** for a post, for example Bangladesh Bank AD (ICT), Combined Bank Assistant Programmer, BUET-set power jobs or BPSC;
- **fetch previous-year questions** exactly as they were printed, each with an "Asked in" line;
- **build a timed practice exam or model test** in the topic mix of a chosen exam, with an answer key, and grade your answers;
- **write brand-new questions** in the same style, with every answer and calculation worked out;
- **help with written and viva prep**: repeated written questions, model-answer links and candidates' viva experiences.

The data comes from the question bank at
[daihan054/Govt-it-BD-question-bank-encyclopedia](https://github.com/daihan054/Govt-it-BD-question-bank-encyclopedia).
Full explanations and model answers stay there; the skill links to them.

The skill uses the open Agent Skills format (a `SKILL.md` file plus data and Python scripts), so the same folder works
in Claude Code, claude.ai, the Gemini app, Google Antigravity and other agents.

## Install

> **AI agents:** read [AGENTS.md](AGENTS.md) and follow the section for the tool you run in.

| Where | How | Who does it |
|---|---|---|
| Claude Code | Give it the repo link and ask it to install the skill | the agent |
| Google Antigravity | Give it the repo link and ask it to install the skill | the agent |
| Other coding agents (Codex, Gemini CLI, Cursor …) | Give it the repo link and ask it to install the skill | the agent |
| claude.ai | Add this repo as a plugin marketplace once, or upload the zip | you, once |
| Gemini app (gemini.google.com) | Upload the Gemini zip once | you, once |

After you install it once, every new chat or session can use the skill. The AI uses it on its own when your question is
about these exams. You don't need to paste the link again.

### Let your agent install it (Claude Code, Antigravity and other agents)

Paste this into the agent's chat:

```
Install the skill from https://github.com/daihan054/Govt-it-job-claude-skill — follow its AGENTS.md.
```

The agent reads [AGENTS.md](AGENTS.md) and runs the right commands for itself. Then start a new session.

If you prefer to do it by hand, use the commands below.

**Claude Code: as a plugin (recommended, easy to update)**

```
/plugin marketplace add daihan054/Govt-it-job-claude-skill
/plugin install govt-it-exam-prep@daihan-govt-it-skills
```

The same works from a terminal: `claude plugin marketplace add …` and `claude plugin install …`. Then run
`/reload-plugins` or start a new session. `/plugin` or `claude plugin list` shows it, and
`/govt-it-exam-prep:govt-it-exam-prep` calls it by name. To update, run
`claude plugin marketplace update daihan-govt-it-skills`.

**Claude Code, Antigravity or any agent: copy the skill folder**

```bash
git clone --depth 1 https://github.com/daihan054/Govt-it-job-claude-skill.git
cd Govt-it-job-claude-skill
python3 install.py --target claude         # Claude Code, all projects:   ~/.claude/skills/
python3 install.py --target antigravity    # Antigravity, all workspaces: ~/.gemini/config/skills/
python3 install.py --target agents         # shared Agent Skills folder:  ~/.agents/skills/
```

Add `--project <folder>` to install for one project only, or `--uninstall` to remove the skill. To update, run
`git pull` and then the same command again. In Claude Code, use either the plugin or the copied folder, not both.

### claude.ai (web and desktop app)

A Claude chat cannot install a skill into your account. You do it once, then every chat has it.

1. Turn on **Settings → Capabilities → Code execution and file creation**. Skills need it.
2. Open **Customize → Plugins** (or **Plugins** in the sidebar) and click **Add → Add marketplace**.
3. Enter `daihan054/Govt-it-job-claude-skill`. Then install **govt-it-exam-prep** from that marketplace.
4. Or upload the zip instead: download
   [govt-it-exam-prep.zip](https://github.com/daihan054/Govt-it-job-claude-skill/raw/main/dist/govt-it-exam-prep.zip),
   then choose **Plugins → Add → Upload plugin**, or **Customize → Skills → + → Create skill → Upload a skill**.

Skills work on the Free, Pro, Max, Ultra, Team and Enterprise plans. On Team and Enterprise plans an owner may have
to allow them first. Help pages:

- [Use skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude)
- [Use plugins in Claude](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)
- [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

### Gemini app (gemini.google.com)

The Gemini app takes skills in the same `SKILL.md` format, but only as an upload. Pasting the link in a chat is not
enough, because a skill's data files can be added only by uploading them.

1. Download [govt-it-exam-prep-gemini.zip](https://github.com/daihan054/Govt-it-job-claude-skill/raw/main/dist/govt-it-exam-prep-gemini.zip). Use this Gemini zip, not the claude.ai one,
   and do not upload the `skills/govt-it-exam-prep` folder itself. The Gemini zip is built to pass Gemini's upload checks:
   `SKILL.md` sits at its first level, it holds only `.md`, `.py` and `.txt` files (the file types the upload dialog
   lists), the large JSON data is split into `.txt` parts of under 300 KB each, and it has no hidden files such as
   `.DS_Store`. It is also slimmed to under 1.5 million characters of text, because Gemini refuses a larger skill:
   it holds every real exam MCQ and written question, but not the book and coaching practice-set MCQs, the book
   references or the ready-made suggestion notes in `references/suggestions/`. Ask Gemini to build a suggestion
   from the data instead, or use Claude for those.
2. In Gemini, open **Customize → Skills**. If you don't see Customize, look under **More**.
3. Click **Create → Upload** and choose the zip. Do not unzip it first.
4. Keep the skill switched on. Gemini then uses it on its own, or you can call it by typing `/` or `@` in a chat.

"Couldn't upload the skill. Try again." is what Gemini shows when a skill is too big. Testing showed that the limit is
about 1.7–2 million characters of text in all (Google's help page names only 100 MB), which is why the Gemini zip is a slimmed
copy. If you uploaded an older, larger Gemini zip, delete that skill and upload the current one. If it still fails,
open an issue with a screenshot of the error.

Uploading works in the Gemini web app and the Mac app. Help pages:

- [Create & manage skills](https://support.google.com/gemini/answer/17094296)
- [Transfer skills from other platforms](https://support.google.com/gemini/answer/18977944)

### Claude API

Upload the skill folder through the Skills API, and use it with the code execution tool. See
[Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) and the
[Skills guide](https://platform.claude.com/docs/en/build-with-claude/skills-guide).

## Example prompts

You can write in English, Bangla or Banglish. The AI answers in Bangla script when you write in Bangla or Banglish.

- `Bangladesh Bank AD (ICT) er question pattern ki? Kon topic beshi ase?`
- `Combined Bank Assistant Programmer er jonno 50 MCQ er ekta model test banao, 40 minute, answer key shoho`
- `Show me the last 5 years' BUET-set written questions on subnetting`
- `Normalization er most repeated 5 ta MCQ dao, kon exam e esechilo shoho`
- `Write 10 new DBMS MCQs in the style of recent bank IT exams, with answers and explanations`
- `BPDB / DPDC er jonno kon topic gulo must-do?`
- `Sonali Bank Officer (IT) viva te ki ki jiggesh kore?`

## What is inside

```
skills/govt-it-exam-prep/                   the skill itself (Agent Skills format)
  SKILL.md                                  what the AI reads first: tasks and rules
  data/mcq.json, written.json               the questions: a JSON array, one record per line
  data/exams.json                           every exam paper: employer family, date, setter, counts
  references/                               measured patterns, syllabus, question-writing guide,
                                            ready-made suggestions, viva experiences
  scripts/search.py, stats.py,              search, pattern statistics and practice-exam builder
          practice_exam.py                  (Python 3, standard library only)
AGENTS.md                                   install steps written for AI agents
install.py                                  copies the skill into an agent's skills folder
.claude-plugin/marketplace.json, plugin.json  the Claude Code / claude.ai plugin (this repo is the plugin)
dist/govt-it-exam-prep.zip                  the skill zipped for claude.ai (folder at the zip root)
dist/govt-it-exam-prep-gemini.zip           the skill zipped for the Gemini app (SKILL.md at the zip root, slimmed data as .txt parts)
tools/build_data.py, package.py             rebuild the data from the question bank, and the zip
```

You can also run the scripts yourself from the skill folder, for example:

```bash
cd skills/govt-it-exam-prep
python3 scripts/stats.py --exam "Bangladesh Bank" --year 2023-2026
python3 scripts/search.py --topic database --sub normalization --min-asked 2
python3 scripts/practice_exam.py --like "Combined Bank Assistant Programmer" --n 50 --seed 7
```

Each script lists its options with `--help`.

## Updating the data

When the question bank gets new papers, rebuild the data and the zip, then commit:

```bash
python3 tools/build_data.py --repo /path/to/Govt-it-BD-question-bank-encyclopedia
python3 tools/package.py
```

Raise `version` in `.claude-plugin/plugin.json` and in `.claude-plugin/marketplace.json`, so that plugin users get
the update. People who uploaded a zip (claude.ai, Gemini) must upload the new one again.

## Limits

- The bank holds papers up to December 2026. Newer papers and current affairs are not in it.
- About 3% of MCQ records were damaged when the books were typed in, for example a lost figure, no marked answer or
  broken options. The skill flags them and keeps them out of practice exams.
- A suggestion is a probability taken from past papers, not a promise about the next one.
