# Kiln: a novel-writing tool for LLMs

**Works with Claude Code, Codex, Cursor, Gemini CLI, ChatGPT and any other LLM.**

Kiln takes a novel from a one-line premise to a finished first draft. It plans the story with you, outlines it chapter by chapter, drafts the prose scene by scene in your voice, then reviews and edits it. It runs as a native plugin in Claude Code and Codex, as a set of instructions any coding agent can follow, and as a single prompt for chat assistants.

It's built on the Kiln Structure, a 36-beat story framework with three strands that run through the whole book: the Quest (what the hero has to do), the Fire (what's changing inside them) and the Bonds (the people they could lose).

## What it does

1. **Plan.** `/kiln:kiln-plan` asks about your premise, your genre and the vibe you're going for, then writes nine planning documents: the core thesis, a map for each strand, the four Firing Points, the Shadow (your antagonist), the cast, the mercy ledger and the world.
2. **Outline.** `/kiln:kiln-outline` turns those documents into a master outline and one outline per chapter, with a tracker so every foreshadowed thing gets paid off.
3. **Write.** `/kiln:kiln-write` drafts scene by scene against a style profile taken from your own writing. Before each scene it sets craft anchors: the opening sensation, how deep into the POV character's head to go, the emotional temperature, the rhythm and one detail only your story would have. Each chapter ends with a prose checklist.
4. **Check.** Every two chapters, six agents read the new pages for continuity, outline drift, timeline errors, voice, prose quality and anything that sounds machine-written. Run `/kiln:kiln-check` to do it yourself whenever you like.
5. **Rewrite.** `/kiln:kiln-rewrite` reworks one scene or passage without touching anything else. Pick what you want: tighter, more intense, slower, truer to your voice, higher stakes, sharper on the senses, or stripped of AI tells.
6. **Edit.** `/kiln:kiln-edit` runs developmental, line, copy and polish passes and shows you a diff of what changed.

Three things run in the background the whole time:

- **No made-up facts.** The draft is checked against your planning documents. Anything Kiln has to invent is marked `[INVENTED: ...]` so you can keep it or cut it.
- **No AI tells.** After every save, a scanner looks for the habits that make prose read as machine-written: stock phrases like "a testament to", "It wasn't X. It was Y." reveals, a moral tacked onto the end of every scene, dashes everywhere. When they pile up, Claude fixes the passage before moving on. Your style profile always wins, and dialogue gets more slack than narration.
- **Backups.** Every write is backed up. `/kiln:kiln-restore` brings back any earlier version.

## Install

The quickest way, with Node.js 18 or newer:

```
npx kiln-novel
```

It installs the plugin into Claude Code and Codex, whichever it finds. Other options:

```
npx kiln-novel claude        # Claude Code only
npx kiln-novel codex         # Codex only
npx kiln-novel agents        # copy Kiln to ~/.kiln for Cursor, Gemini CLI, OpenCode and others
npx kiln-novel chat          # save kiln-prompt.md for ChatGPT, Claude.ai, Gemini
```

Every agent install needs Python 3.8 or newer on your PATH, because the hooks and helper scripts are Python. Chat assistants need nothing. To install by hand instead, follow the section for your tool below.

| You use | How Kiln runs | Checked on |
|---|---|---|
| Claude Code | Native plugin: slash commands, skills, review agents, hooks | Claude Code 2.1.334 |
| Codex | Native plugin: skills, five commands, hooks | Codex CLI 0.173 |
| Cursor, Gemini CLI, OpenCode, Copilot, Aider, others | The agent follows [AGENTS.md](AGENTS.md) | Not yet run in these tools |
| ChatGPT, Claude.ai, Gemini, local models | One prompt file | Not yet run |

### Claude Code

In a terminal:

```
claude plugin marketplace add jynite/kiln
claude plugin install kiln@kiln
```

Inside Claude Code, the same commands work as `/plugin marketplace add jynite/kiln` and `/plugin install kiln@kiln`. Restart Claude Code afterwards, then type `/kiln:` to see the commands.

### Codex

```
codex plugin marketplace add jynite/kiln
codex plugin add kiln@kiln
```

Start a new Codex session. You get the four skills (planner, outliner, writer, editor) and five commands (plan, outline, write, edit, status). Check, resume, rewrite and restore come through [AGENTS.md](AGENTS.md), which every skill links, so begin with a skill: "use $kiln-planner to plan my novel". If Codex asks you to trust Kiln's hooks, allow them; they back up your files and scan for AI tells after each save.

### Cursor, Gemini CLI, OpenCode, Copilot, Aider and other coding agents

```
npx kiln-novel agents
```

or `git clone https://github.com/jynite/kiln.git`.

Open your novel's folder in the agent and tell it: "Read `<path to kiln>/AGENTS.md` and follow it." That file maps each request ("plan my book", "write chapter 3") to the right playbook and says what to do where your tool has no Claude Code feature, such as running the save hooks by hand.

### Skills only, with the skills CLI

```
npx skills add jynite/kiln
```

This copies just the four skills into the agents you pick. You get no slash commands, review agents or hooks, and the skills can't open Kiln's shared rules or `AGENTS.md`. Use one of the installs above for the full workflow.

### ChatGPT, Claude.ai, Gemini and other chat assistants

Paste [chat/kiln-prompt.md](chat/kiln-prompt.md) in as the system prompt or custom instructions, or upload it as the first message. Chat has no scripts, so the assistant prints each finished document and you save it yourself.

## Quick start

Start with a premise:

```
/kiln:kiln-plan A young blacksmith discovers she can forge weapons that steal memories. When a memory-hunting cult burns her village, she has to master the gift to save the last people who remember the old ways.
```

Pick up where you left off, in any phase:

```
/kiln:kiln-resume
```

See where the project stands:

```
/kiln:kiln-status
```

## Commands

| Command | What it does |
|---------|--------------|
| `/kiln:kiln-plan [premise]` | Plan a new novel from a premise |
| `/kiln:kiln-outline [book#]` | Build the chapter outlines |
| `/kiln:kiln-write [chapter#]` | Draft prose scene by scene |
| `/kiln:kiln-rewrite [chapter.scene]` | Rewrite one scene or passage with a chosen intent |
| `/kiln:kiln-edit [chapter#\|all]` | Developmental, line, copy and polish edits |
| `/kiln:kiln-check [range]` | Run the six review agents now |
| `/kiln:kiln-resume` | Resume from wherever you stopped |
| `/kiln:kiln-status` | Show progress across all phases |
| `/kiln:kiln-restore [timestamp]` | Restore from a backup |

## The Kiln Structure

The book is treated like metal in a kiln: heat, pressure and hard choices shape the hero into something they weren't at the start.

### Three strands

- **Quest.** The outside mission, burden or goal.
- **Fire.** The change happening inside the hero: a flaw, a belief, a secret, a gift or a power.
- **Bonds.** The relationships that hold them up, or break.

### Six movements

| Movement | Name | Share of book | Job |
|----------|------|---------------|-----|
| I | Spark | 10% | Light the forge |
| II | First Tempering | 20% | Shape the hero through failure |
| III | Scattering | 25% | Widen the conflict, harden, fragment |
| IV | Brightest Burning | 25% | Master the power, gather allies, choose |
| V | Final Forging | 15% | Converge, fail, come through |
| Coda | Tempered Blade | 5% | Show what was made |

### Firing Points

Moments where all three strands hit a crisis at once:

| Firing Point | Where | What happens |
|--------------|-------|--------------|
| Spark Forge | ~10% (beat 6) | The way back is destroyed |
| First Firing | ~25% (beat 11) | Every strand in crisis, one gets sacrificed |
| Second Firing | ~50% (beat 21) | A harder choice with more at stake |
| Third Firing | ~75% (beat 28) | The deepest loss before the end |
| Willed Surrender | ~90% (beat 33) | The hero gives up the thing that matters most, by choice |

The **Mercy Engine** tracks every act of mercy the hero shows, so each one can pay off in the climax. The **Shadow** is an antagonist built as a dark version of the hero: same wound, opposite choice.

The full guide lives in [The-Kiln-Structure/](The-Kiln-Structure/), and you can use it without the plugin:

- [Quick start](The-Kiln-Structure/01-quick-start.md)
- [The three strands](The-Kiln-Structure/02-the-three-strands.md)
- [The 36 beats](The-Kiln-Structure/03-the-36-beats.md)
- [Firing Points](The-Kiln-Structure/05-firing-points.md)
- [The Mercy Engine](The-Kiln-Structure/06-the-mercy-engine.md)
- [The Shadow](The-Kiln-Structure/07-the-shadow.md)
- [Tutorial walkthrough](The-Kiln-Structure/13-tutorial-walkthrough.md)
- [Diagrams](The-Kiln-Structure/15-visual-diagrams.md)
- [FAQ](The-Kiln-Structure/14-faq-and-troubleshooting.md)
- [Printable worksheets](The-Kiln-Structure/worksheets/) and [filled-in examples](The-Kiln-Structure/worksheets/examples/)

[Example Project/](Example%20Project/) has a complete planned, outlined and drafted ten-chapter story you can read through.

## What a project looks like

```
your-novel/
├── CLAUDE.md               project memory
├── .kiln/state/            working state (keep private)
├── planning/
│   ├── strand-maps/
│   └── firing-points/
├── outline/
│   └── chapters/
├── draft/
│   └── chapters/
├── story-bible.json        characters, places, relationships, mercy acts
└── style-profile.json      your voice, captured from samples
```

`outline/` and `draft/` show up once you reach those phases.

## FAQ

**What genres does it work for?**
Any genre with an outside goal, an inner change and relationships under strain: thriller, romance, sci-fi, literary fiction, fantasy. Put your genre in the project's `CLAUDE.md` so drafting and reviews follow its conventions.

**How long a book is it built for?**
Full-length novels, from about 80,000 words up to 180,000 for an epic. The 36 beats spread over 25 to 50 chapters depending on length.

**Can I change the structure?**
Yes. Everything it generates is plain markdown. Move beats, merge them or cut them.

**I already have part of a draft.**
Run `/kiln:kiln-resume`. It works out what exists and starts from there.

## Troubleshooting

| Problem | Fix |
|---------|-----|
| Commands don't show up | Check the plugin installed, then restart Claude Code |
| Python scripts fail | Install Python 3.8+ and make sure it's on your PATH |
| Lost work | `/kiln:kiln-restore` |
| Review agents time out | Split very long chapters into smaller scenes |
| Planning seems stuck | `/kiln:kiln-status`, then `/kiln:kiln-resume` |

## Contributing

Bug reports and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

GPL-3.0. See [LICENSE](LICENSE).
