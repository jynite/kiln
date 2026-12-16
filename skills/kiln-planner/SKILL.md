---
name: kiln-planner
# prettier-ignore
description: Interactive planning system for novels using the Kiln Structure—a 36-beat narrative framework with three interwoven story strands (Quest, Fire, Bonds), five Firing Points, and a Mercy Engine. Use when user wants to plan a fantasy novel, provides a story premise/synopsis, asks to "plan my fantasy book," wants to create planning documents for an epic fantasy, or mentions the Kiln Structure. Starts from what the author already knows, fills the rest of the plan from the premise, and asks only where it matters, to generate 7 planning document categories (14 files total).
---

# Kiln Planner

Interactive planning system for novels using the Kiln Structure.

## Overview

Starting from a premise and what the author already knows, fill about 90 planning variables, asking the author only where it matters, and build seven interconnected planning document categories (14 files total):

1. **Kiln Thesis** — philosophical core
2. **Strand Maps** — Quest, Fire, Bonds (3 separate maps)
3. **Firing Point Blueprints** — five convergence crises
4. **Shadow Profile** — antagonist design
5. **Cast Bible** — character relationships
6. **Mercy Ledger** — mercy/payoff tracking
7. **World Bible** — world-building

## Before Starting

**Always read these references:**
- `references/kiln-structure.md` (the 36-beat structure)
- `references/question-sequences.md` (every planning variable and its question)
- `../../rules/no-ai-tells.md` — AI tells to keep out of everything you write here (stock phrases, staged reveals, scene-ending morals). Read it before writing; the style profile wins where they disagree.
- `../../AGENTS.md` — read this first if your host is not Claude Code (Codex, Cursor and others): it says what to do in place of `AskUserQuestion`, `Task(...)` reviews, hooks and `/kiln:` commands, and where `${CLAUDE_PLUGIN_ROOT}` points.

## Workflow

```
Phase 1: INTAKE → Accept premise, ask what the author already knows, confirm shape
Phase 2: FILLING → About 90 variables, mostly filled by Kiln, one read-back
Phase 3: COMPILATION → Generate documents, present package
```

## Phase 1: Intake

### Accept Premise

Take the premise in the author's words. Note the protagonist, what they want, and what stands in the way, if the premise says so.

If the premise is too thin to plan from (no person, or no problem), ask one plain question with options built from what they did write, plus **You decide**:

```json
{
  "questions": [
    {
      "header": "Who",
      "question": "Who is this story about, and what do they want?",
      "options": [
        {"label": "[a reading of the premise]", "description": "[one line in its terms]"},
        {"label": "[a second, different reading]", "description": "[one line]"},
        {"label": "[a third]", "description": "[one line]"},
        {"label": "You decide", "description": "Kiln picks the strongest reading; you can change it later"}
      ],
      "multiSelect": false
    }
  ]
}
```

### Initialize State

```bash
python scripts/init_project.py "./kiln-project" "Title" "Premise"
```

### Ask What the Author Already Knows

Before any structure, find out what the author has already seen. Ask these two together (Round 1 in `references/question-sequences.md`), as open questions:

- "Which scene do you already see most clearly? Describe it however it comes."
- "How do you want it to end? What should the last chapters earn?"

Then taste, by example (Round 2):

- "Name a book (or show, or film) you'd love this to sit next to, and what you love in it."
- "Name one you'd hate it to resemble, and why."

Save all four in the author's exact words:

```bash
python scripts/save_state.py "<project_path>" --set clearest_scene "<their words>"
python scripts/save_state.py "<project_path>" --set wanted_ending "<their words>"
python scripts/save_state.py "<project_path>" --set loved_book "<their words>"
python scripts/save_state.py "<project_path>" --set avoid_book "<their words>"
```

They go into the Kiln Thesis, where the writer and editor read them. Every later guess builds toward the clearest scene and the wanted ending.

### Confirm Shape

Round 3: genre, vibe, length and point of view. Fill genre and vibe yourself when the premise and the two books make them clear, and say what you picked. Ask the rest, two at a time:

```json
{
  "questions": [
    {
      "header": "Length",
      "question": "How long do you see it?",
      "options": [
        {"label": "Standard (Recommended)", "description": "100-150K words, about 20-25 chapters"},
        {"label": "Epic", "description": "150-250K words, about 25-35 chapters"},
        {"label": "Extended or series", "description": "250K+ words, or several books"},
        {"label": "You decide", "description": "Kiln picks from the premise and genre"}
      ],
      "multiSelect": false
    },
    {
      "header": "Narrator",
      "question": "Whose eyes do we see it through?",
      "options": [
        {"label": "One person", "description": "We stay with the protagonist"},
        {"label": "Two people", "description": "Two narrators take turns"},
        {"label": "A rotating group", "description": "Three to five narrators"},
        {"label": "You decide", "description": "Kiln picks from the premise"}
      ],
      "multiSelect": false
    }
  ]
}
```

If genre or vibe is unclear, ask them the same way (genre may take two answers for a blend). If the author picks "Other" or answers loosely ("like Mistborn but meaner", "2am vibes"), keep their exact words: they describe the book better than any label.

```bash
python scripts/save_state.py "<project_path>" --set genre "<genre, in the author's words>"
python scripts/save_state.py "<project_path>" --set vibe "<vibe, in the author's words>"
python scripts/save_state.py "<project_path>" --scope <standard|epic|extended> <single|dual|ensemble>
```

## Phase 2: Filling the Plan

The plan is about 90 named variables, listed in `references/question-sequences.md` with the plain question, what to fill it from, and whether to ask. None is skipped. Most are filled by Kiln; the author is asked only where it matters.

### Two modes

- **Infer (default).** Go through the variables in order. For each, make the best guess you can from the premise, the four opening answers and every earlier variable, and save it `--by kiln`. Ask the author only when the variable is marked **ask**, or when you can't make a guess that would hold up in a scene.
- **Full Q&A.** Ask every variable. Switch whenever the author says so ("ask me everything", "I want to answer these myself"), and save `--set question_mode full` so a resumed session keeps it. They can switch back the same way (`--set question_mode infer`).

Tell the author which mode they're in at the start, and that they can switch at any time.

### Questioning Rules

1. **Use AskUserQuestion** for every question.
2. **At most 4 questions per round, usually 2.** Concrete questions before abstract ones; theme comes last.
3. **Plain words.** Use the protagonist's name, not "the protagonist". Never show Kiln's labels (Burden, Fire, Bonds, Shadow, Firing Point, Mercy) in a question. "What is she afraid of using?", not "What is the Fire?".
4. **Options come from this book.** Write three options from the premise and earlier answers, one short line each, pointing in different directions (the "Options differ in" column). No stock trope lists.
5. **"You decide" on every question,** as the fourth option. Kiln picks, and the answer is saved `--by kiln`.
6. **Keep the author's words.** When they type their own answer, save it word for word with `--words`. The documents show their words, not the option label.
7. **"Not sure yet" is fine.** Leave it and come back after the read-back, or fill it `--by kiln` if a later step needs it.
8. **Save each answer the moment it's set,** by the author or by Kiln.

Example round:

```json
{
  "questions": [
    {
      "header": "Her power",
      "question": "What is Mara afraid of using?",
      "options": [
        {"label": "The memory-blade", "description": "Every cut steals a memory, and some of them are hers"},
        {"label": "Her mother's name", "description": "Saying it opens the cult's doors, and the cult hears"},
        {"label": "What the forge taught her", "description": "She can unmake anything she understands, people included"},
        {"label": "You decide", "description": "Kiln picks the one that fits your ending best"}
      ],
      "multiSelect": false
    },
    {
      "header": "Can't lose",
      "question": "Who is the one person Mara can't lose?",
      "options": [
        {"label": "Teo, her brother", "description": "The last person who remembers their village with her"},
        {"label": "Old Ines", "description": "The smith who took her in and lied to her for years"},
        {"label": "Kell", "description": "The cult hunter sent to bring her in"},
        {"label": "You decide", "description": "Kiln picks from what you've told it"}
      ],
      "multiSelect": false
    }
  ]
}
```

### Saving

```bash
# The author picked an option
python scripts/save_state.py "<project_path>" --answer "<document>" "<state_key>" "<question_text>" "<answer>" "<description>"

# Kiln filled it in, or the author said "you decide"
python scripts/save_state.py "<project_path>" --answer "<document>" "<state_key>" "<question_text>" "<answer>" "<description>" --by kiln

# The author typed their own answer
python scripts/save_state.py "<project_path>" --answer "<document>" "<state_key>" "<question_text>" "Other" "In the author's words" --words "<their exact words>"
```

`references/question-key-mapping.md` gives the document and key for every variable. Each answer is stored as:

```json
{
  "question": "What is Mara afraid of using?",
  "answer": "The memory-blade",
  "description": "Every cut steals a memory, and some of them are hers",
  "set_by": "author"
}
```

If a save fails, retry once. If it still fails, tell the author and carry on (the answer is in context); `/kiln-resume` can recover it.

### Reopening a Variable

The author can reopen any variable at any time by naming it ("change the cost of her power", "reopen quest.burden_origin"). Ask that one question, save the new answer (it replaces the old one), and check whether answers that were filled from it still hold. Re-fill the ones Kiln set; ask before changing any the author set.

### The Read-Back

No per-document check questions. When every variable has an answer or has been left open on purpose, run:

```bash
python scripts/load_state.py "<project_path>" --readback
```

Show the result to the author in one pass, grouped by document, in plain words. Mark every answer Kiln chose. Ask one question:

```json
{
  "questions": [
    {
      "header": "Read-back",
      "question": "This is the whole plan as Kiln sees it. Approve it, or change some of it?",
      "options": [
        {"label": "Approve all (Recommended)", "description": "Lock it in and write the planning documents"},
        {"label": "Change some", "description": "Name the ones to change; Kiln reopens only those"},
        {"label": "Ask me the rest", "description": "Switch to full Q&A for the answers Kiln chose"}
      ],
      "multiSelect": false
    }
  ]
}
```

After approval, mark the nine documents complete (`--complete 1` through `--complete 9`) and go on to Phase 3.

---

## Phase 3: Compilation

### Generate Documents

```bash
python scripts/compile_documents.py "./kiln-project"
```

Creates:
```
planning/
├── kiln-thesis.md
├── strand-maps/
│   ├── quest-strand.md
│   ├── fire-strand.md
│   └── bonds-strand.md
├── firing-points/
│   ├── fp0-spark.md
│   ├── fp1-first-firing.md
│   ├── fp2-second-firing.md
│   ├── fp3-third-firing.md
│   └── climax-willed-surrender.md
├── shadow-profile.md
├── cast-bible.md
├── mercy-ledger.md
├── world-bible.md
└── kiln-summary.md
```

### Present to User

```
✅ **Kiln Planning Complete!**

📄 [View Kiln Thesis](computer:///path/planning/kiln-thesis.md)
📄 [View Strand Maps](computer:///path/planning/strand-maps/)
📄 [View Firing Points](computer:///path/planning/firing-points/)
📄 [View Shadow Profile](computer:///path/planning/shadow-profile.md)
📄 [View Cast Bible](computer:///path/planning/cast-bible.md)
📄 [View Mercy Ledger](computer:///path/planning/mercy-ledger.md)
📄 [View World Bible](computer:///path/planning/world-bible.md)
📋 [View Quick Reference](computer:///path/planning/kiln-summary.md)

After presenting the document links, use AskUserQuestion for next steps:
```json
{
  "questions": [
    {
      "header": "Next Steps",
      "question": "The plan is written. Outline the chapters next?",
      "options": [
        {"label": "Begin outline (Recommended)", "description": "Turn the plan into chapter outlines"},
        {"label": "Review documents", "description": "Read and adjust any planning document first"},
        {"label": "Start drafting", "description": "Jump straight into writing prose"}
      ],
      "multiSelect": false
    }
  ]
}
```

## State Management

Save after every question cluster:
```bash
python scripts/save_state.py "./kiln-project"
```

Resume interrupted session:
```bash
python scripts/load_state.py "./kiln-project"
```

## Bundled Resources

### references/
- `kiln-structure.md` — Complete 36-beat structure
- `question-sequences.md` — Full question bank by document
- `firing-point-rules.md` — Strand convergence mechanics
- `shadow-guide.md` — Antagonist design
- `mercy-engine-guide.md` — Mercy/payoff mechanics

### assets/templates/
- Document templates for generation

### scripts/
- `init_project.py` — Initialize project
- `save_state.py` — Save progress
- `load_state.py` — Load progress
- `compile_documents.py` — Generate all documents
