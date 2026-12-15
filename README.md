# Kiln: a novel-writing tool for LLMs

Kiln takes a novel from a one-line premise to a finished first draft. It plans the story with you, outlines it chapter by chapter, drafts it scene by scene in your voice, then reviews and edits it. It runs in Claude Code, Codex, Cursor, Gemini CLI, ChatGPT and any other LLM.

## Install

Agent installs need Python 3.8 or newer on your PATH. Chat assistants need nothing.

| You use | Install | What you get | Checked on |
|---|---|---|---|
| Claude Code | `claude plugin marketplace add jynite/kiln`<br>`claude plugin install kiln@kiln` | Everything: commands, skills, review agents, hooks | Claude Code 2.1.334 |
| Codex | `codex plugin marketplace add jynite/kiln`<br>`codex plugin add kiln@kiln` | Skills, five commands, hooks | Codex CLI 0.173 |
| Cursor, Gemini CLI, OpenCode, Copilot, Aider, others | `git clone https://github.com/jynite/kiln.git` | The full method, run by your agent | Not yet run |
| Any agent, skills only | `npx skills add jynite/kiln` | The four skills, no commands, agents or hooks | skills CLI 1.11 |
| ChatGPT, Claude.ai, Gemini, local models | Paste [chat/kiln-prompt.md](chat/kiln-prompt.md) as the system prompt | The method, without scripts | Not yet run |

**Claude Code.** Inside the app, use `/plugin marketplace add jynite/kiln` and `/plugin install kiln@kiln` instead. Restart, then type `/kiln:` to see the commands.

**Codex.** Start a new session. Check, resume, rewrite and restore aren't Codex commands, so begin with a skill ("use $kiln-planner to plan my novel") and it will route you. Allow Kiln's hooks when Codex asks; they back up your files and scan for AI tells.

**Other agents.** Open your novel's folder and tell the agent: "Read `<path to kiln>/AGENTS.md` and follow it." That file maps each request to its playbook and covers what your tool lacks, such as running the save hooks by hand.

**Chat assistants.** There are no scripts, so the assistant prints each finished document and you save it.

## Quick start

```
/kiln:kiln-plan A young blacksmith discovers she can forge weapons that steal memories. When a memory-hunting cult burns her village, she has to master the gift to save the last people who remember the old ways.
```

Outside Claude Code, say the same thing in words: "plan a novel: a young blacksmith…".

## How it works

| Step | Command | What happens |
|---|---|---|
| Plan | `/kiln:kiln-plan [premise]` | Asks about your premise, genre and vibe, then writes nine planning documents: the thesis, a map for each strand, the Firing Points, the Shadow, the cast, the mercy ledger and the world |
| Outline | `/kiln:kiln-outline [book#]` | A master outline, one outline per chapter, and a tracker so every setup pays off |
| Write | `/kiln:kiln-write [chapter#]` | Drafts scene by scene against a style profile taken from your own writing, and ends each chapter with a prose checklist |
| Check | `/kiln:kiln-check [range]` | Six agents review for continuity, outline drift, timeline, voice, prose quality and AI tells. Runs on its own every two chapters |
| Rewrite | `/kiln:kiln-rewrite [chapter.scene]` | Reworks one scene or passage: tighter, more intense, slower, truer to your voice, higher stakes, sharper senses, or free of AI tells |
| Edit | `/kiln:kiln-edit [chapter#\|all]` | Developmental, line, copy and polish passes, with a diff of what changed |

`/kiln:kiln-resume` picks up wherever you stopped, `/kiln:kiln-status` shows progress and `/kiln:kiln-restore [timestamp]` brings back any earlier version.

Three safeguards run after every save:

- **No made-up facts.** Prose is checked against your planning documents. Anything Kiln invents is marked `[INVENTED: ...]` for you to keep or cut.
- **No AI tells.** A scanner catches the habits of machine-written prose, such as "a testament to", "It wasn't X. It was Y." reveals and a moral at the end of every scene. When they cluster, the passage gets fixed. Your style profile wins, and dialogue gets more slack than narration.
- **Backups.** Every write is backed up.

## The Kiln Structure

A 36-beat framework that treats the book like metal in a kiln: heat, pressure and hard choices shape the hero into something new. Three strands run through the whole book:

- **Quest.** The outside mission, burden or goal.
- **Fire.** The change inside the hero: a flaw, a belief, a secret, a gift or a power.
- **Bonds.** The relationships that hold them up, or break.

| Movement | Name | Share | Job |
|----------|------|-------|-----|
| I | Spark | 10% | Light the forge |
| II | First Tempering | 20% | Shape the hero through failure |
| III | Scattering | 25% | Widen the conflict, harden, fragment |
| IV | Brightest Burning | 25% | Master the power, gather allies, choose |
| V | Final Forging | 15% | Converge, fail, come through |
| Coda | Tempered Blade | 5% | Show what was made |

**Firing Points** are the moments when all three strands hit a crisis at once:

| Firing Point | Where | What happens |
|--------------|-------|--------------|
| Spark Forge | ~10% (beat 6) | The way back is destroyed |
| First Firing | ~25% (beat 11) | Every strand in crisis, one gets sacrificed |
| Second Firing | ~50% (beat 21) | A harder choice with more at stake |
| Third Firing | ~75% (beat 28) | The deepest loss before the end |
| Willed Surrender | ~90% (beat 33) | The hero gives up what matters most, by choice |

The **Mercy Engine** tracks each act of mercy so it can pay off in the climax. The **Shadow** is an antagonist built as a dark version of the hero: same wound, opposite choice.

The full guide works without the plugin: [quick start](The-Kiln-Structure/01-quick-start.md), [three strands](The-Kiln-Structure/02-the-three-strands.md), [36 beats](The-Kiln-Structure/03-the-36-beats.md), [Firing Points](The-Kiln-Structure/05-firing-points.md), [Mercy Engine](The-Kiln-Structure/06-the-mercy-engine.md), [Shadow](The-Kiln-Structure/07-the-shadow.md), [tutorial](The-Kiln-Structure/13-tutorial-walkthrough.md), [diagrams](The-Kiln-Structure/15-visual-diagrams.md), [FAQ](The-Kiln-Structure/14-faq-and-troubleshooting.md) and [worksheets](The-Kiln-Structure/worksheets/). [Example Project/](Example%20Project/) is a complete ten-chapter story, planned, outlined and drafted.

## Project layout

```
your-novel/
├── CLAUDE.md               project memory
├── .kiln/state/            working state (keep private)
├── planning/               strand maps, Firing Points, cast, world
├── outline/chapters/       appears once you outline
├── draft/chapters/         appears once you write
├── story-bible.json        characters, places, relationships, mercy acts
└── style-profile.json      your voice, captured from samples
```

## FAQ

**Which genres?** Any with an outside goal, an inner change and relationships under strain: thriller, romance, sci-fi, literary, fantasy. The planner asks for your genre and vibe, and drafting follows them.

**How long a book?** About 80,000 to 180,000 words, with the 36 beats spread over 25 to 50 chapters.

**Can I change the structure?** Yes. Everything is plain Markdown. Move, merge or cut beats.

**I already have part of a draft.** Run `/kiln:kiln-resume`. It works out what exists and starts from there.

| Problem | Fix |
|---------|-----|
| Commands don't show up | Check the plugin installed, then restart Claude Code |
| Python scripts fail | Install Python 3.8+ and put it on your PATH |
| Review agents time out | Split very long chapters into smaller scenes |
| Planning seems stuck | `/kiln:kiln-status`, then `/kiln:kiln-resume` |

## Contributing

Bug reports and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Licensed under [GPL-3.0](LICENSE).
