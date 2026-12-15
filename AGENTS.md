# Kiln for any AI agent

Kiln helps an author take a novel from a premise to a finished first draft: plan, outline, write, check, rewrite, edit. It was built as a Claude Code plugin, but the method lives in plain Markdown and small Python scripts, so any agent that can read files and run Python can use it: Codex, Cursor, OpenCode, Gemini CLI, GitHub Copilot, Aider, Goose, and others.

Claude Code gets slash commands, hooks and subagents automatically. Everywhere else, follow this file instead.

## Where everything is

| What | Where |
|---|---|
| The workflow for each phase | `skills/kiln-planner/`, `skills/kiln-outliner/`, `skills/kiln-writer/`, `skills/kiln-editor/` (start with each `SKILL.md`) |
| Step-by-step playbooks | `commands/*.md` |
| Review checklists | `agents/*.md` |
| Rules for every word Kiln writes | `rules/no-ai-tells.md`, `rules/writing-craft.md`, `rules/anti-hallucination.md` |
| The story method itself | `The-Kiln-Structure/` |
| Helper scripts | `scripts/` and `skills/*/scripts/` (Python 3.8+, standard library only) |

Paths inside a `SKILL.md` are relative to that skill's folder. `scripts/x.py` in `skills/kiln-writer/SKILL.md` means `skills/kiln-writer/scripts/x.py`.

## What the author says, what you do

| The author asks to... | Read and follow |
|---|---|
| plan a book / start Kiln | `commands/kiln-plan.md`, then `skills/kiln-planner/SKILL.md` |
| outline it | `commands/kiln-outline.md`, then `skills/kiln-outliner/SKILL.md` |
| write / draft chapters | `commands/kiln-write.md`, then `skills/kiln-writer/SKILL.md` |
| pick up where they left off | `commands/kiln-resume.md` |
| review chapters | `commands/kiln-check.md` |
| rewrite one scene or passage | `commands/kiln-rewrite.md` |
| edit the manuscript | `commands/kiln-edit.md`, then `skills/kiln-editor/SKILL.md` |
| see progress | `commands/kiln-status.md` |
| restore a backup | `commands/kiln-restore.md` |

When a file says `/kiln:kiln-plan` or another slash command, it means the matching row above.

## Claude Code features and what to do instead

**`AskUserQuestion`.** Ask the same question in chat as a numbered list of the options, with each option's description, plus "or tell me in your own words". Wait for the answer before going on. Ask at most four questions at a time.

**`Task(subagent_type="kiln:...")` reviews.** Each name matches a file in `agents/`. If your host can run sub-agents, give each one its file as instructions. If it can't, run the checks one after another yourself: read the agent file, review the chapters against it, write its report, then move to the next file. Merge the reports at the end the way `commands/kiln-check.md` describes.

**`${CLAUDE_PLUGIN_ROOT}`.** The folder this file is in. Below it is written `<kiln>`.

**Hooks.** Claude Code runs these after every save. Codex can run them too once you allow Kiln's hooks there (Codex asks you to trust a plugin's hooks). Anywhere else, or if they don't fire, run them yourself:

| When | Run |
|---|---|
| After writing or editing a chapter, planning or outline file | `python <kiln>/scripts/scan_ai_tells.py <file>`, then fix what it reports using `<kiln>/rules/no-ai-tells.md` |
| Before a big rewrite or edit pass | `python <kiln>/scripts/backup_project.py <project folder>` |
| At the start of a session | `python <kiln>/scripts/load_project_context.py`, run from the project folder |
| After writing a draft file | `python <kiln>/scripts/style_learning.py snapshot <file>`, so the author's later edits can be learned from |
| Before writing over a draft file the author may have edited | `python <kiln>/scripts/style_learning.py harvest <file>` |
| When the author asks for a prose change in chat | `python <kiln>/scripts/style_learning.py note "<their words>" [<file>]`, before making it |
| At the start of a session, after the context loader | `python <kiln>/scripts/style_learning.py harvest`, to learn from edits and scenes the author wrote |
| At the end of each chapter | `python <kiln>/scripts/style_learning.py summary`, then propose its patterns as learned style rules (see `skills/kiln-writer/references/style-capture.md`) |
| Every two finished chapters | the review in `commands/kiln-check.md`, before writing more |

## Rules that always apply

- **No made-up facts.** Check prose against the planning documents. Mark anything you invent as `[INVENTED: ...]` so the author can keep or cut it. See `rules/anti-hallucination.md`.
- **No AI tells.** Follow `rules/no-ai-tells.md` in chapters, planning documents and outlines. The author's style profile wins where they disagree.
- **The author's voice and choices win.** Ask when unsure. Never overwrite the author's text without showing the change first.

## Chat-only assistants

ChatGPT, Claude.ai, Gemini, and local models with no file access can still use Kiln's method. Give them `chat/kiln-prompt.md` as a system prompt or the first message. It holds the workflow and the rules in one file, but no scripts, so the assistant keeps state in the conversation and you save the documents yourself.

Rebuild it after changing any skill or rule: `python scripts/build_prompt_bundle.py`.
