# Installing govt-it-exam-prep (instructions for AI agents)

Follow this file when a user gives you the link to this repository and asks you to install or use the skill.
The skill helps with Bangladesh government and bank IT job exams. It uses a bank of real previous-year questions to
explain question patterns, give suggestions, fetch previous-year questions, build practice exams and write new
exam-style questions.

The skill is the folder [`skills/govt-it-exam-prep/`](skills/govt-it-exam-prep/). It follows the Agent Skills format:
a `SKILL.md` file with `name` and `description` frontmatter, plus `data/`, `references/` and `scripts/`. The scripts
need Python 3 and use only the standard library.

Pick the section for the tool you are running in. Your normal rules about running commands still apply. If your
tool asks the user to approve commands, ask before running them.

## Claude Code

Install it as a plugin, which also lets the user update it later:

```bash
claude plugin marketplace add daihan054/Govt-it-job-claude-skill
claude plugin install govt-it-exam-prep@daihan-govt-it-skills
```

Without the plugin system, copy the skill into the user's skills folder instead:

```bash
git clone --depth 1 https://github.com/daihan054/Govt-it-job-claude-skill.git
python3 Govt-it-job-claude-skill/install.py --target claude            # every project
python3 Govt-it-job-claude-skill/install.py --target claude --project .   # only the current project
```

Use one of the two ways, not both, because two copies give the user the same skill twice. Afterwards, tell the user
to start a new session or run `/reload-plugins` (plugin) or `/reload-skills` (copied skill). `claude plugin list` or
`/skills` should then list it.

## Google Antigravity

```bash
git clone --depth 1 https://github.com/daihan054/Govt-it-job-claude-skill.git
python3 Govt-it-job-claude-skill/install.py --target antigravity                     # all workspaces: ~/.gemini/config/skills/
python3 Govt-it-job-claude-skill/install.py --target antigravity --project <workspace>  # one workspace: <workspace>/.agents/skills/
```

Then tell the user to start a new conversation. The skill appears in the Customizations menu of the agent panel.

## Other agents that read Agent Skills (Codex, Gemini CLI, Cursor and others)

Copy `skills/govt-it-exam-prep/` into the folder where that agent looks for skills. `install.py --target agents`
copies it to `~/.agents/skills/`, the shared location several agents read. If you do not know your agent's skills
folder, tell the user, and do not guess.

## Chat apps: claude.ai and the Gemini app

From inside a chat you cannot install a skill into the user's account, so do not claim that you did. Give the user
these steps instead. They take about a minute.

- **claude.ai:**
  1. Open **Customize → Plugins** (or **Plugins** in the sidebar). Click **Add → Add marketplace**.
  2. Enter `daihan054/Govt-it-job-claude-skill` and install **govt-it-exam-prep**.
  3. If that is not available, download
     [the zip](https://github.com/daihan054/Govt-it-job-claude-skill/raw/main/dist/govt-it-exam-prep.zip) and
     upload it: **Plugins → Add → Upload plugin**, or **Customize → Skills → + → Create skill → Upload a skill**.

  Skills need **Settings → Capabilities → Code execution and file creation** to be on.
- **Gemini app (gemini.google.com):**
  1. Download [the Gemini zip](https://github.com/daihan054/Govt-it-job-claude-skill/raw/main/dist/govt-it-exam-prep-gemini.zip). It has `SKILL.md` at its first level, only `.md`, `.py` and `.txt`
     files and the data split into small `.txt` parts, which Gemini's upload needs. It is slimmed to under 1.5 million characters
     (without the practice-set MCQs and suggestion notes), because Gemini refuses larger skills. The claude.ai zip and the
     `skills/govt-it-exam-prep` folder do not work in Gemini.
  2. Open **Customize → Skills → Create → Upload** and choose that zip as it is.

After that, the skill is available in every new chat. The app uses it on its own when a question fits it.

## After installing

Check that `SKILL.md` exists in the destination folder. Then tell the user what they can ask, for example:

- "Bangladesh Bank AD (ICT) er question pattern ki?"
- "Combined Bank AP er 50 MCQ model test banao"
- "Normalization er most repeated MCQ dao"

To update later:

- **Plugin:** run `claude plugin marketplace update daihan-govt-it-skills`.
- **Copied skill:** run `git pull` in the clone, then run `install.py` again.
