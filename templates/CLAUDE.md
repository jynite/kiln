# Kiln Project Memory

## Project Info
- **Title**: [TITLE]
- **Series**: [SERIES NAME] Book [#]
- **Genre**: [your genre]
- **Vibe**: [what reading it should feel like]
- **Target**: [TARGET] words
- **Current**: [CURRENT] words

## Current Status
- **Phase**: [planning|outlining|writing|editing]
- **Chapter**: [#]
- **Scene**: [#]
- **Last Activity**: [DATE]

## Project Rules
- Never invent characters not in the Cast Bible
- Never create plot points not in the outline
- Always verify against story bible before writing
- Flag `[INVENTED: description]` for any invented details
- Save state after every scene

## Commands
- `/kiln:kiln-status` - Check progress
- `/kiln:kiln-resume` - Resume from any phase
- `/kiln:kiln-plan` - Start or continue planning
- `/kiln:kiln-outline` - Generate chapter outlines
- `/kiln:kiln-write` - Draft prose
- `/kiln:kiln-edit` - Revise manuscript
- `/kiln:kiln-check` - Trigger manual review
- `/kiln:kiln-restore` - Restore from backup

## Recent Decisions
- [Decision 1]
- [Decision 2]

## Open Questions
- [Question needing author input]

---

> **How Context Works**: This root CLAUDE.md loads at session start.
> Subdirectory CLAUDE.md files (in `planning/`, `outline/`, `draft/`) load
> lazily when Claude reads files in those directories. The story bible and
> style profile are queried on-demand, not auto-loaded. Use `/compact` during
> long sessions to reclaim context space.
