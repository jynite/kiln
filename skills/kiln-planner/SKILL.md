---
name: kiln-planner
# prettier-ignore
description: Interactive planning system for novels using the Kiln Structure—a 36-beat narrative framework with three interwoven story strands (Quest, Fire, Bonds), five Firing Points, and a Mercy Engine. Use when user wants to plan a fantasy novel, provides a story premise/synopsis, asks to "plan my fantasy book," wants to create planning documents for an epic fantasy, or mentions the Kiln Structure. Guides users through multi-choice questions to generate 7 planning document categories (14 files total) from a simple premise.
---

# Kiln Planner

Interactive planning system for novels using the Kiln Structure.

## Overview

Starting from a simple premise, guide users through multi-choice questions to build seven interconnected planning document categories (14 files total):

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
- `references/question-sequences.md` (complete question flows)
- `../../rules/no-ai-tells.md` — AI tells to keep out of everything you write here (stock phrases, staged reveals, scene-ending morals). Read it before writing; the style profile wins where they disagree.
- `../../AGENTS.md` — read this first if your host is not Claude Code (Codex, Cursor and others): it says what to do in place of `AskUserQuestion`, `Task(...)` reviews, hooks and `/kiln:` commands, and where `${CLAUDE_PLUGIN_ROOT}` points.

## Workflow

```
Phase 1: INTAKE → Accept premise, initialize state, confirm scope
Phase 2: QUESTIONING → 9 document cycles with multi-choice questions
Phase 3: COMPILATION → Generate documents, present package
```

## Phase 1: Intake

### Accept Premise

Extract from user input:
- Core concept (1-2 sentences)
- Protagonist sketch
- Central conflict hint

**If premise too vague, use AskUserQuestion:**
```json
{
  "questions": [
    {
      "header": "Protagonist",
      "question": "Who is your protagonist?",
      "options": [
        {"label": "Reluctant chosen one", "description": "A chosen one who doesn't want the role"},
        {"label": "Ordinary hero", "description": "An ordinary person thrust into extraordinary circumstances"},
        {"label": "Fallen power", "description": "A powerful figure who's lost everything"},
        {"label": "Seeking redemption", "description": "A morally gray character seeking redemption"}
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

### Confirm Scope

Use AskUserQuestion to confirm scope:
```json
{
  "questions": [
    {
      "header": "Novel Length",
      "question": "What is your target novel length?",
      "options": [
        {"label": "Standard", "description": "100-150K words, ~20-25 chapters"},
        {"label": "Epic", "description": "150-250K words, ~25-35 chapters"},
        {"label": "Extended/Series", "description": "250K+ words or multi-book series, 35+ chapters"}
      ],
      "multiSelect": false
    },
    {
      "header": "Complexity",
      "question": "What is your narrative complexity?",
      "options": [
        {"label": "Single POV", "description": "Single protagonist focus"},
        {"label": "Dual POV", "description": "Two protagonists sharing the story"},
        {"label": "Ensemble", "description": "Multiple POVs (3-5 characters)"}
      ],
      "multiSelect": false
    },
    {
      "header": "Genre",
      "question": "What genre is this book?",
      "options": [
        {"label": "Fantasy", "description": "Epic, cozy, dark, romantasy, cultivation"},
        {"label": "Thriller / mystery", "description": "Crime, suspense, horror"},
        {"label": "Romance", "description": "The relationship is the main plot"},
        {"label": "Sci-fi", "description": "Space, near-future, dystopia"}
      ],
      "multiSelect": false
    },
    {
      "header": "Vibe",
      "question": "What should reading it feel like?",
      "options": [
        {"label": "Dark and heavy", "description": "Grim stakes, real losses, hope has to be earned"},
        {"label": "Fun and fast", "description": "Banter, momentum, big set pieces"},
        {"label": "Cozy and warm", "description": "Low cruelty, found family, comfort"},
        {"label": "Tense and eerie", "description": "Dread, secrets, things just off"}
      ],
      "multiSelect": true
    }
  ]
}
```

Push past the options. If the author picks "Other" or answers loosely ("like Mistborn but meaner", "2am vibes"), keep their exact words: they describe the book better than any label. Ask one follow-up if the vibe is unclear: "Name a book, show or song that feels like this."

Save genre and vibe right away. They steer drafting, reviews and the AI-tell rules for the whole project:

```bash
python scripts/save_state.py "<project_path>" --set genre "<genre, in the author's words>"
python scripts/save_state.py "<project_path>" --set vibe "<vibe, in the author's words>"
```

## Phase 2: Document Generation

### Questioning Rules

1. **ALWAYS use AskUserQuestion tool** for all questions (provides interactive UI)
2. **Max 4 options per question** (tool limit) + "Other" is automatic
3. **Max 4 questions per AskUserQuestion call**
4. **Reference previous answers** to build coherence
5. **Save state IMMEDIATELY after EACH answer** (see Answer Persistence below)
6. **Verify before moving to next document**

### Answer Persistence Workflow

**CRITICAL: Save every answer immediately after receiving it with FULL CONTEXT.** This ensures progress is preserved if the session fails and answers can be understood later.

#### Save Command Format

Each answer is saved with the question text, selected answer, and description:

```bash
python scripts/save_state.py "<project_path>" --answer "<document>" "<state_key>" "<question_text>" "<answer>" "<description>"
```

**Parameters:**
1. `document` - The document key (e.g., "doc1_kiln_thesis")
2. `state_key` - The field name (e.g., "burden_type")
3. `question_text` - The full question that was asked
4. `answer` - The selected option label
5. `description` - The description of the selected option

#### Step-by-Step Workflow

1. **Ask the question using AskUserQuestion:**
   ```json
   {
     "questions": [{
       "header": "Burden",
       "question": "What form does the external burden take in your story?",
       "options": [
         {"label": "Physical object", "description": "An artifact that must be destroyed or protected"},
         {"label": "Person to save", "description": "Someone who must be rescued or kept alive"}
       ],
       "multiSelect": false
     }]
   }
   ```

2. **User selects:** "Physical object"

3. **IMMEDIATELY save with full context:**
   ```bash
   python scripts/save_state.py "./kiln-project" --answer "doc1_kiln_thesis" "burden_type" "What form does the external burden take in your story?" "Physical object" "An artifact that must be destroyed or protected"
   ```

4. **Verify save succeeded** (output shows question and answer)

5. **Ask next question**

#### What Gets Saved

Each answer is stored as:
```json
{
  "question": "What form does the external burden take in your story?",
  "answer": "Physical object",
  "description": "An artifact that must be destroyed or protected"
}
```

This provides full context when resuming or reviewing progress.

#### Example Save Commands

**Document 1 (Kiln Thesis):**
```bash
python scripts/save_state.py "./project" --answer "doc1_kiln_thesis" "burden_type" "What form does the burden take?" "Physical object" "An artifact to destroy or protect"
python scripts/save_state.py "./project" --answer "doc1_kiln_thesis" "fire_type" "What is the Fire's nature?" "Magical ability" "A power that corrupts with use"
```

**Nested Documents (Firing Points, Mercies):**
```bash
python scripts/save_state.py "./project" --answer "doc5_firing_points.fp0_spark" "quest_crisis" "What Quest crisis emerges?" "Artifact stolen" "Enemy takes the burden"
python scripts/save_state.py "./project" --answer "doc8_mercy_ledger.mercy_1" "recipient" "Who receives mercy?" "Enemy soldier" "A combatant who surrendered"
```

#### On Document Completion

After the verification question is confirmed:
```bash
python scripts/save_state.py "./kiln-project" --complete <doc_num>
```

This marks the document complete and advances progress to the next document.

#### Error Handling

If a save fails:
1. Retry once
2. If still failing, inform the user but continue (answer is in context)
3. User can manually recover using `/kiln-resume`

### Question Format

**CRITICAL: Use the AskUserQuestion tool, NOT plain text options.**

Example AskUserQuestion call:
```json
{
  "questions": [
    {
      "header": "Burden",
      "question": "What form does the external burden take in your story?",
      "options": [
        {"label": "Physical object", "description": "An artifact that must be destroyed or protected"},
        {"label": "Person to save", "description": "Someone who must be rescued or kept alive"},
        {"label": "Knowledge/truth", "description": "Information that must be revealed or protected"},
        {"label": "Mission/quest", "description": "A task that must be completed"}
      ],
      "multiSelect": false
    }
  ]
}
```

**Header examples** (max 12 chars): "Burden", "Fire Type", "Bond", "Antagonist", "Theme", "Sacrifice"

**For verification questions**, use multiSelect: true to allow checking multiple items.

### Document Sequence

See `references/question-sequences.md` for complete question banks.

**Document 1: Kiln Thesis (10 questions)**
- The Burden (external mission)
- The Fire (internal power/curse)
- Core Bonds Bond
- Shadow Connection
- Forging Question
- Antagonist's Truth
- The Surrender
- Theme
- Blade's Purpose
- Verification

**Document 2: Quest Strand Map (7 questions)**
- Burden's Origin
- Why This Protagonist
- Antagonist's Stake
- Quest Escalation
- Impossible Requirement
- Resolution Method
- Verification

**Document 3: Fire Strand Map (7 questions)**
- Fire Manifestation
- The Danger
- Cost of Use
- Mastery Path
- Hardening Phase
- Mastery Moment
- Verification

**Document 4: Bonds Strand Map (7 questions)**
- Faithful Companion
- The Sacrifice
- Betrayal Source
- Expansion
- Bond That Saves
- Bonds Fate
- Verification

**Document 5: Firing Point Blueprints (5 × 4 questions)**
For each Firing Point (Spark, First, Second, Third, Climax):
- Quest Crisis
- Fire Crisis  
- Bonds Crisis
- What is Sacrificed

**Document 6: Shadow Profile (9 questions)**
- Origin Parallel
- The Divergence
- Antagonist's Want
- Compelling Offer
- Why Tempting
- Hidden Cost
- Defeat Method
- Antagonist's End
- Verification

**Document 7: Cast Bible (12 questions)**
- Protagonist Profile
- Faithful Companion details
- Core Bond Character details
- Mentor/Catalyst
- Sacrifice Character
- Additional cast
- Verification

**Document 8: Mercy Ledger (4 × 4 questions)**
For each of 4 mercies:
- Recipient
- Merciful Act
- Immediate Cost
- Later Payoff

**Document 9: World Bible (9 questions)**
- World's Wound
- Power System Source
- Power Limitations
- Previous Wielders
- Key Locations
- World-Protagonist Mirror
- Magic Rules
- Timeline Framework
- Verification

---

### Phase 2 Complete

After completing Document 9 verification, Phase 2 is complete. All foundational planning documents have been created.

**Proceed to Phase 3** to compile the documents into the final planning structure by running compile_documents.py.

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
      "question": "What would you like to do next?",
      "options": [
        {"label": "Review documents", "description": "Review and adjust any planning document"},
        {"label": "Begin outline", "description": "Start creating chapter outlines from your plan"},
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
