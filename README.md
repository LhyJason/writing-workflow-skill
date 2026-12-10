# writing-workflow

English | [中文](README.zh-CN.md)

A writing skill for AI coding agents, for papers, reports and application documents. It follows the [Agent Skills](https://agentskills.io) format (a folder with a `SKILL.md`), so the same folder works in **Claude Code**, **OpenAI Codex** and **Google Antigravity**.

It addresses two problems:

1. **Quality of the text.** Less machine-sounding prose: nothing vague, nothing said twice, one term per concept throughout, and every number traceable to a source.
2. **Ownership of the judgments.** The conclusions and claims in a document must be the author's own, because the author answers for them. The agent reads numbers, lists candidate explanations, asks questions and reviews; it does not draw the conclusions for you.

## When it applies

Only when you invoke it explicitly:

| Tool | How to invoke |
|---|---|
| Claude Code | `/writing-workflow` |
| OpenAI Codex (CLI / IDE) | `$writing-workflow`, or pick it from `/skills` |
| Google Antigravity | `/writing-workflow`, or ask for the writing-workflow skill by name |

The agent is not supposed to start it on its own or apply its rules to a writing task in which you did not invoke it. How firmly that holds depends on the tool:

- **Claude Code**: enforced. `disable-model-invocation: true` in `SKILL.md` keeps the model from loading the skill by itself.
- **Codex**: enforced. `agents/openai.yaml` sets `allow_implicit_invocation: false`; `$writing-workflow` still works.
- **Antigravity**: not enforced. Antigravity has no switch for this, so the skill's description asks the agent to use it only when you name it. The agent may still pick it up when a prompt looks like a writing task.

Once invoked, the rules hold for that writing job until you say otherwise.

## The workflow

**Step 1: ask for two things.** Before drafting, the agent asks you for:

- **a glossary** for this piece of writing;
- **one or more reference articles** to calibrate the style against, and whether each is a reference for structure, expression or content;
- if there will be figures, whether there is **a figure style** of your own (colours, fonts, sizes); if not, it recommends one of the bundled palettes later.

The agent does not go looking for a glossary or make one up, because terms it invented would not be terms you chose. If you have no glossary yet, it can draft one from your materials for you to correct and approve.

**Step 2: set up before drafting.**

- **Outline**: one sentence per section, stating what that section has to establish.
- **Style notes**: the agent reads each reference article whole and writes down how the author makes a judgment, how they use qualifiers, and how they state a premise and its exception in one sentence. You review and correct the notes. The reference calibrates expression only; its content, claims and favourite phrases are not carried over.
- **Numbers ledger**: the key numbers, each with its definition and source file, in one table. Numbers in the text come only from the ledger, because earlier notes and conversations can hold values that were corrected later.

**Step 3: draft one section at a time.** The body is written section by section, and the agent stops for your review after each one. A full draft in one pass comes out even in depth, so the hard sections end up shallow, and an error in an early section gets built on later. Short pieces (an abstract, an email, a one-page statement) can be written in one pass.

While writing:

- long sentences that suit academic argument are kept; a sentence is split when it carries two independent judgments;
- few parallel constructions;
- nothing is said twice in different words;
- one term per concept, the one in the glossary, for the whole document.

After each section, a script checks the draft against the glossary for banned synonyms (see below).

## Who writes what

You write these parts, and the agent does not draft them:

- the conclusion;
- the discussion;
- the conclusion sentence(s) of the abstract;
- the contribution statement in the introduction.

In those parts the agent lists the results the conclusion has to answer, asks questions, reviews as a referee would (claims that go beyond the evidence, limitations left out), and edits the language after you have written it, marking every edit that changes how strong a claim is.

The same line holds everywhere else. The agent does not say for you what a figure or a dataset "shows" or "proves". It works in three levels:

| Level | Example | Who |
|---|---|---|
| Reading | recall rose from .30 to .82 | The agent, checked against the data |
| Explanation | why it rose, by what mechanism | The agent lists candidates with the evidence for and against each, labelled as candidates; you pick |
| Claim | what it proves, how far it generalises | You |

The agent asks for your reading first and gives its own afterwards, so that its reading does not anchor yours.

## Figures

- **Motivation figures and flowcharts**: delivered as editable vector graphics so you can adjust them and give the final approval. For now they are built from native PowerPoint shapes and text boxes (never a pasted picture) and exported to PDF for LaTeX.
- **Evidence figures** (result plots, screenshots, photos): never made with an image-generation model, and no data point is ever hand-drawn or altered. A result plot comes only from a plotting script run on the real data, and the script and data path are kept with the figure. Screenshots and photos come only from your uploads and go in unmodified.
- **Colours**: every colour comes from the project's figure style file, and the same concept has the same colour in every figure, plots and PPT schematics alike. The skill bundles three palettes, taken from published figures and checked for contrast on white and under colour-blindness simulation. The agent looks at the figures the document needs (how many groups, whether they are ordered, fills or lines), recommends one, and you choose; one document uses one palette. You can also bring your own colours instead.

  | Palette | Best for | Categorical colours |
  |---|---|---|
  | A, pink and blue (default) | up to four groups; figures mixing bars or violins with lines | fills `#8AB2D1` `#EBB3CF` `#F3E19C` `#A9D9BB`, lines `#337BAC` `#DF81A5` `#F09B00` `#005F73`, grey `#D5D1D1` / `#808080` |
  | B, NPG | five groups; one colour per group, dark enough for both fills and lines | `#E64B35` `#4DBBD5` `#3C5488` `#F39B7F` `#8491B4`, grey `#808080` |
  | C, high contrast | two or three overlapping lines; ordered series | `#016171` `#F09B00` `#AE2012`; ordered `#005F73` → `#9C2327` (six steps) |

  All three share the highlight (`#E9687A` against grey), sequential (`#D5E8F1` → `#337BAC`), diverging (`#5293C9` → white → `#DF81A5`) and schematic colours (`#FDF5F1` `#BBD1E7` `#6D8BC3` `#E9B6BE` `#F3E19C`). `assets/figure-style.mplstyle` applies the fonts, sizes and the chosen palette's line colours to matplotlib.

## When rules conflict

Other skills (for example ones that draft a conclusion or generate a schematic), project instruction files (CLAUDE.md, AGENTS.md, GEMINI.md), memory, or an instruction in the conversation may point the other way. The agent does not settle such a conflict itself in either direction. It stops on that point, tells you which two rules conflict and what each would have it do, and lets you decide, while it keeps working on the parts the conflict does not touch. Your decision holds for that writing job only.

## Installation

Copy the `skills/writing-workflow` folder into the skills directory of your tool. The folder name must stay `writing-workflow`.

| Tool | For all projects | For one project |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `<project>/.claude/skills/` |
| OpenAI Codex | `~/.agents/skills/` | `<repo>/.agents/skills/` |
| Google Antigravity | `~/.gemini/config/skills/` (older versions: `~/.gemini/antigravity/skills/`) | `<workspace>/.agents/skills/` |

Codex and Antigravity both read `<project>/.agents/skills/`, so one copy there serves both in that project.

macOS / Linux:

```bash
git clone https://github.com/LhyJason/writing-workflow-skill.git
cp -r writing-workflow-skill/skills/writing-workflow ~/.claude/skills/          # Claude Code
cp -r writing-workflow-skill/skills/writing-workflow ~/.agents/skills/          # Codex
cp -r writing-workflow-skill/skills/writing-workflow ~/.gemini/config/skills/   # Antigravity
```

Windows PowerShell:

```powershell
git clone https://github.com/LhyJason/writing-workflow-skill.git
foreach ($d in "$HOME\.claude\skills", "$HOME\.agents\skills", "$HOME\.gemini\config\skills") {
  New-Item -ItemType Directory -Force $d | Out-Null
  Copy-Item -Recurse -Force writing-workflow-skill\skills\writing-workflow $d
}
```

Keep only the lines for the tools you use. Restart the tool, or start a new conversation, after installing. In Antigravity the Customizations menu in the agent panel lists the skills it has found; if it does not show `writing-workflow`, try the older global path above. Skill locations change between versions of these tools; when one does not work, check the tool's own documentation: [Claude Code](https://docs.claude.com/en/docs/claude-code/skills), [Codex](https://developers.openai.com/codex/skills), [Antigravity](https://antigravity.google/docs/skills).

## Files

```
skills/writing-workflow/
├── SKILL.md                 # the workflow rules (what the agent reads)
├── agents/
│   └── openai.yaml          # Codex only: no automatic invocation
├── assets/
│   ├── figure-style.md      # figure style: three palettes, rules, sizes
│   ├── figure-style.mplstyle # fonts, sizes, colour cycles for matplotlib
│   ├── glossary.md          # glossary template
│   ├── numbers-ledger.md    # numbers ledger template
│   └── style-notes.md       # style notes template
└── scripts/
    └── check_terms.py       # finds banned synonyms in drafts
```

The skill's files are in English; the agent can still talk with you and write in any language.

### check_terms.py

Reads the `Term` and `Banned synonyms` columns of the glossary table (the headers may also be written as 术语 / 禁用…) and reports every banned synonym found in the drafts, with file and line. Separate several synonyms with `;`. A space in a synonym also matches a hyphen or several spaces, matching ignores case, and Chinese terms match too. Python 3, standard library only.

```bash
python skills/writing-workflow/scripts/check_terms.py glossary.md draft.md [more drafts...]
```

```
draft.md:1: "call market" -> use "continuous double auction"
draft.md:1: "batch-auction" -> use "continuous double auction"

2 banned synonym(s) found.
```

Exit codes: 0 = nothing found, 1 = banned synonyms found, 2 = usage or glossary error.

## License

[MIT](LICENSE)
