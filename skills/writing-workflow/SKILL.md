---
name: writing-workflow
description: "The user's own workflow for writing papers, reports and 文书 (section-by-section drafting, glossary, numbers ledger, the user writes the conclusions, figure rules). Use it ONLY when the user explicitly invokes it by name (/writing-workflow, $writing-workflow, or asks for the writing-workflow skill). Never start it on your own for other writing tasks."
disable-model-invocation: true
---

# Writing workflow

This is the user's workflow for writing work: papers, reports, application documents (文书).
Its purpose is twofold: better text, and keeping every judgment in the document the user's own,
because the user is the author who answers for it.

## When this applies

Only when the user explicitly invokes this skill: `/writing-workflow` in Claude Code or
Antigravity, `$writing-workflow` in Codex, or by asking for the writing-workflow skill by name.
Do not start it on your own, even when a task looks like writing, and do not apply its rules to
a writing task in which the user did not invoke it. Once invoked, it holds for that writing job
until the user says otherwise.

## Step 1: ask the user for two things

Before drafting anything, ask the user for:

1. **The glossary (术语库)** for this piece of writing.
2. **The reference article(s)** (参考文章) to calibrate against.

In the same message, ask what the reference is for (structure, expression, or content, since
each is used differently), and what is being written and for whom, if that is not already clear.
If the document will have figures, also ask whether it has a figure style of its own (colours,
fonts, sizes, for example from the venue or an earlier paper). If it has none, the palette is
chosen in step 2 from the three bundled in [assets/figure-style.md](assets/figure-style.md).

Wait for the answer. Do not go looking for a glossary or a reference yourself and do not make
one up: a glossary you invented would fix terms the user never chose. If the user has no
glossary yet, say so and offer to draft one from their materials with
[assets/glossary.md](assets/glossary.md) for them to correct and approve. If the user gives no
reference article, ask whether to go on without style calibration.

## When a rule here conflicts with something else

Other skills (for example ones that draft a conclusion or generate a schematic), project
instruction files (CLAUDE.md, AGENTS.md, GEMINI.md and the like), memory, or an instruction in
the conversation may point the other way. When that
happens, do not settle it yourself in either direction. Stop on that point, tell the user which
two rules conflict and what each would have you do, and let them decide. Keep working on the
parts the conflict does not touch. Apply the user's decision for the rest of this writing job
and do not treat it as a standing rule afterwards.

## Step 2: set up before drafting

- **Outline.** Agree with the user on an outline: one sentence per section stating what that
  section has to establish. Drafting by section drifts and repeats itself without one.
- **Style notes.** Read each reference article whole, because how it advances its argument and
  divides work between sections only shows at full length. Then write down what you observed
  using [assets/style-notes.md](assets/style-notes.md): how the author makes a judgment, how
  they use qualifiers, how they state a premise and its exception within one sentence. Show the
  notes to the user and correct them as told. The notes let the user see what you took from the
  sample, and they survive a long session.
- **Numbers ledger.** Keep a ledger of the key numbers with
  [assets/numbers-ledger.md](assets/numbers-ledger.md): the number, how it is defined, and the
  file it comes from. Take numbers for the text only from the ledger. Earlier notes and
  conversations can hold values that were corrected later.
- **Figure style.** Copy [assets/figure-style.md](assets/figure-style.md) and
  [assets/figure-style.mplstyle](assets/figure-style.mplstyle) into the project. If the user
  gave colours of their own, put them in place of the bundled palettes. Otherwise recommend one
  of the three bundled palettes (A pink and blue, B NPG, C high contrast) by the rules in the
  file's "Choosing a palette" section: say which one you recommend and why, in one line each for
  the candidates, and let the user choose. Record the choice at the top of the file and set the
  matching colour cycle in the `.mplstyle`. Then ask which concepts that recur across figures get
  which colour slot, and record that in the file's concept table.

Keep the glossary, style notes, ledger and figure style as files in the project, next to the
manuscript.

The reference article calibrates expression only. Do not carry over its content, its claims or
its favourite phrases.

## Step 3: draft one section at a time

Write the body section by section (小节), and stop for the user's review after each. A full
draft in one pass comes out even in depth, so the hard sections end up shallow, and an error in
an early section gets built on later. Short pieces (an abstract, an email, a one-page
statement) can be written in one pass because coherence matters more there.

Before each section, make sure you have its inputs: what it must establish, which numbers and
figures it uses, and what it must not claim. If one is missing, ask. Filling the gap with
general sentences is where machine-sounding prose comes from.

While writing:

- Long sentences that suit academic argument are fine. Split a sentence when it carries two
  independent judgments.
- Use few parallel constructions (排比).
- Do not say the same thing twice in different words.
- Use one term per concept, the one in the glossary, for the whole document.

After each section, check it against the glossary with the script bundled in this skill's
folder (the folder that holds this SKILL.md; give the script's full path when the working
directory is elsewhere):

```
python <this skill's folder>/scripts/check_terms.py <glossary.md> <draft file> [more draft files]
```

The script lists every banned synonym it finds with file and line. Fix them or ask the user.

## Who writes what

The user writes these parts, and you do not draft them:

- the conclusion section;
- the discussion section;
- the conclusion sentence(s) of the abstract;
- the contribution statement in the introduction.

Your role in those parts:

1. List the results the conclusion has to answer.
2. Ask questions.
3. Review as a referee would: claims that go beyond the evidence, limitations left out.
4. Edit the language after the user has written it, and mark every edit that changes how
   strong a claim is.

The same line holds everywhere else in the document. Do not state for the user what a figure
or a dataset "shows" or "proves". Work in three levels:

| Level | Example | Who |
|---|---|---|
| Reading | recall rose from .30 to .82 | You, checked against the data |
| Explanation | why it rose, by what mechanism | You list candidates with the evidence for and against each, labelled as candidates; the user picks |
| Claim | what it proves, how far it generalises | The user |

Ask the user for their reading first and respond afterwards. If you speak first, your reading
anchors theirs.

## Figures

- **Motivation figures and flowcharts** (激励图、流程图): deliver them as editable vector
  graphics so the user can adjust them and give the final approval. The user's tool for now is
  PowerPoint: build the figure from native PPTX shapes and text boxes (never a pasted picture),
  and export to PDF for LaTeX. Render it and check for overlaps and spacing before handing it
  over. Ask before using another format.
- **Evidence figures** (证据类图片: result plots, screenshots, photos): never produce one with
  an image-generation model, and never hand-draw or alter a data point. A result plot comes
  from a plotting script run on the real data files; keep the script and the data path with the
  figure so it can be reproduced. Screenshots and photos come only from the user's uploads and
  go in unmodified.
- **Colours** (配色), in both kinds of figure:
  - Take every colour from the project's figure style file; do not pick one yourself. If a
    figure needs a colour the file does not have, ask the user and add it to the file first.
  - The same concept has the same colour in every figure, plots and schematics alike, as the
    same concept has the same term in the text.
  - Follow the rules in the file's "Rules" section: no more categories than the chosen palette
    has, light colours for fills only, never colour as the only carrier of information.
  - One document uses one palette. Do not switch palettes between figures; if a figure does not
    fit the chosen palette, ask the user.
  - Before handing over a figure, check it in greyscale and point out anything that only colour
    separates.

## Bundled files

- [assets/glossary.md](assets/glossary.md): glossary template. Its table format is what
  `check_terms.py` reads.
- [assets/numbers-ledger.md](assets/numbers-ledger.md): numbers ledger template.
- [assets/style-notes.md](assets/style-notes.md): style notes template.
- [assets/figure-style.md](assets/figure-style.md): figure style template with three palettes to
  choose from (A pink and blue, the default; B NPG; C high contrast), rules for recommending one,
  shared highlight, sequential, diverging and schematic colours, colour rules and sizes.
- [assets/figure-style.mplstyle](assets/figure-style.mplstyle): fonts, sizes and export settings
  for matplotlib (`plt.style.use(...)`), with a colour cycle for each palette (A active).
- [scripts/check_terms.py](scripts/check_terms.py): finds banned synonyms in draft files.
- [agents/openai.yaml](agents/openai.yaml): tells Codex not to start this skill on its own
  (`allow_implicit_invocation: false`). Other tools ignore it.
