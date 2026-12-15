# Changelog

All notable changes to Kiln are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.1] - 2026-12-15

### Added

- `rules/no-ai-tells.md` gains rules 18 to 30: stated themes, the ending tripod, the regeneration test, backstory briefings, embodied emotion on repeat, weather and scent on autopilot, filter words, slot-fill phrases, negation chains, mannered prose, over-connected casts, and polish that strips the human register. Credits to Nanako0129/sepia and conorbronsdon/avoid-ai-writing (both MIT; ideas paraphrased, no text copied).
- `scripts/scan_ai_tells.py` also counts ozone, petrichor, gossamer, "barely above a whisper", "despite herself", "watched as", "a sense of ...", "a mix of X and Y" and "no X, no Y" chains. They still only report when tells cluster.

## [1.1.0] - 2026-12-15

### Added

- **Kiln learns your style as you write.** It learns from your hand edits to its scenes (in any editor), from scenes you write yourself, and from the changes you ask for in chat. At the end of each chapter it proposes what it noticed as style rules, and you keep or drop each one. Kept rules go in a `learned` section of `style-profile.json`, and every later scene, rewrite, edit and voice review follows them.
- `scripts/style_learning.py`: `snapshot`, `harvest`, `note` and `summary`. The hooks run it in Claude Code and Codex; AGENTS.md says when to run it by hand anywhere else.

### Fixed

- `/kiln:kiln-rewrite` looked for the style profile at `draft/style-profile.md`. It now reads `style-profile.json` at the project root.

## [1.0.3] - 2026-12-15

### Added

- The README covers `npx skills add jynite/kiln` for a skills-only install.

### Removed

- The `npx kiln-novel` installer and its `package.json`, until the package can be published to npm.

## [1.0.2] - 2026-12-15

### Fixed

- Claude Code loaded none of Kiln's four skills: the marketplace entry pointed at each `SKILL.md` instead of its folder. A test now checks that every manifest path loads.
- `bump_version.py` lists every file it updates.

### Changed

- The README install guide covers every host. Its terminal commands for Claude Code, Codex and git were run before release.

## [1.0.1] - 2026-12-15

Kiln now runs outside Claude Code.

### Added

- **Codex plugin.** `.codex-plugin/plugin.json` and `.agents/plugins/marketplace.json` let Codex install Kiln with `codex plugin marketplace add`. Each skill has an `agents/openai.yaml` card.
- **Cursor manifest.** `.cursor-plugin/plugin.json`.
- **`AGENTS.md`** for any agent that reads files and runs Python. It maps each request to the right playbook and says what to do in place of `AskUserQuestion`, `Task(...)` reviews, hooks and slash commands. Every skill links it.
- **`chat/kiln-prompt.md`**, one file for chat-only assistants (ChatGPT, Claude.ai, Gemini, local models). Rebuild it with `python scripts/build_prompt_bundle.py`.

### Fixed

- Kiln's save hooks read Codex edits. Codex fires them for `apply_patch` with the patch text instead of a file path, so all four edit hooks now find the changed files in the patch, and a patch that touches several files backs up each one. Tested with Codex's payload format; not yet run in a live Codex session.
- Command `argument-hint` lines are quoted YAML strings. Codex skipped commands whose hints did not parse.
- `bump_version.py` updates every manifest, including the marketplace entry it used to miss.

## [1.0.0] - 2026-12-15

First release of Kiln.

### Added

- **Planning** - `/kiln-plan` asks for your premise, genre and the vibe you're
  going for, in your own words, then writes nine planning documents built on the Kiln Structure: 36 beats, three strands (Quest,
  Fire, Bonds), four Firing Points plus the Climax, and the Mercy Engine.
- **Outlining** - `/kiln-outline` turns the planning documents into a master
  outline and chapter-by-chapter outlines, with a foreshadowing tracker.
- **Writing** - `/kiln-write` and `/kiln-resume` draft scene by scene against
  a captured style profile. Every scene sets craft anchors first (sensory entry,
  POV interiority, emotional temperature, rhythm, a story-specific detail), and a
  prose checklist runs at the end of each chapter.
- **Revising** - `/kiln-rewrite` rewrites one passage, picked by `chapter`,
  `chapter.scene` or description, with a chosen intent (tighten, intensify, slow
  down, fix voice, raise stakes, sharpen sensory, de-AI) and continuity locked.
- **Editing** - `/kiln-edit` runs developmental, line, copy and polish passes and
  writes a diff report.
- **Reviews** - `/kiln-check` and an automatic review every two chapters, using
  six checker agents: continuity, outline, prose, AI tells, timeline and voice.
- **Story bible** - characters, locations, relationships, inventory and mercy
  acts tracked as the draft grows.
- **Anti-hallucination** - drafts are checked against the planning documents,
  and anything invented is marked `[INVENTED: ...]` for review.
- **No AI tells** - `rules/no-ai-tells.md` lists the habits that make prose read
  as machine-written (staged reveals, scene-ending morals, stock phrases, stock
  body language, rhythm on autopilot) and how to fix them without touching story
  facts. Every skill reads it. A scanner runs after every save inside a Kiln
  project and asks Claude to fix a passage when tells cluster; single hits are
  ignored. Run it by hand with `python scripts/scan_ai_tells.py <file.md>`.
- **Backups** - automatic backups on every write, plus `/kiln-restore`.
- **Status** - `/kiln-status` shows where a project stands.
- **Hooks** - pre-write validation, session context load, post-write backup and
  invented-marker extraction, the AI-tell scan, and a Stop hook that enforces pending reviews.
- **Docs** - the full Kiln Structure guide with worksheets, and a ten-chapter
  example project.
- **Tests** - `tests/test_invariants.py` checks that manifests, hooks, `kiln:`
  references, versions, agent counts and planner keys stay in agreement, that
  every text file is read and written as UTF-8, and that the AI-tell scanner
  reports clusters but never single hits. Run it with
  `python -m unittest discover -s tests -v`.
