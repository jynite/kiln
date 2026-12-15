---
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, AskUserQuestion
argument-hint: '[chapter] | [chapter.scene] | [chapter "passage description"]'
description: Surgically rewrite a single scene or passage with a chosen intent (tighten, intensify, slow down, fix voice, raise stakes, sharpen sensory) while preserving voice and continuity.
---

# /kiln-rewrite

Targeted, passage-level rewriting. This is the scalpel between drafting
(`/kiln-write`) and a full editing pass (`/kiln-edit`): you point at one
scene, name what you want changed, and the prose gets rewritten against your
style profile and craft anchors — nothing else in the manuscript is touched.

## Execution Instructions

**IMPORTANT:** When this command is invoked, you MUST:

1. **Locate the target passage** from the argument (see Targeting below). If the author said what they want changed, log it so Kiln learns from it: `python ${CLAUDE_PLUGIN_ROOT}/scripts/style_learning.py note "<their words>" <file>`.
2. **Load context for fidelity** — do NOT revise blind:
   - The style profile (`style-profile.json` at the project root), including its `learned` rules from the author's own edits
   - The relevant chapter outline (the scene's Goal / Conflict / Turn / beats)
   - The story bible (character states, established names, timeline) for continuity
   - Any bi-chapter review report flagging this passage
3. **Invoke the `kiln:kiln-editor` skill** for line-craft guidance,
   and apply the Prose Craft rules in `rules/writing-craft.md` (open on
   sensation, cut filter words, specific-beats-generic, vary cadence).
4. **Confirm the revision intent** with the author via `AskUserQuestion` (see
   Intents) unless the intent was already stated in the invocation.
5. **Rewrite ONLY the targeted passage.** Preserve the author's voice, POV,
   tense, and every plant/payoff and continuity fact the scene carries.
6. **Show a before/after** so the author can approve, tweak the intent, or revert.

## Targeting

Resolve the argument to a specific span of prose:

- `/kiln:kiln-rewrite 5` — the whole of chapter 5
- `/kiln:kiln-rewrite 5.2` — scene 2 of chapter 5 (scenes are the
  blocks between scene dividers in `draft/chapters/chapter-05.md`)
- `/kiln:kiln-rewrite 5 "the duel on the bridge"` — find the passage
  in chapter 5 that matches the description and confirm the span before editing

If the target is ambiguous (the description matches more than one span, or the
chapter has unmarked scenes), quote the candidate openings and ask the author to
pick before rewriting. **Never guess and rewrite the wrong passage.**

## Intents

Offer these via `AskUserQuestion` (multi-select allowed — they compose):

| Intent | What it does to the prose |
|--------|---------------------------|
| **Tighten** | Cut flab, filter words, redundancy; raise verb strength; same beats, fewer words |
| **Intensify** | Raise the emotional temperature and stakes-on-the-page; sharper conflict, higher charge |
| **Slow down / expand** | Add interiority, sensory grounding, and beat-by-beat pacing to a rushed moment |
| **Fix voice** | Re-align drift back to the style profile (cadence, diction, POV discipline) |
| **Raise stakes** | Make the cost and consequence felt in the scene, not just stated |
| **Sharpen sensory** | Replace generic description with specific, world-grounded particulars |
| **De-AI** | Strip AI tells per `rules/no-ai-tells.md` (stock phrases, staged reveals, scene-ending morals, rhythm on autopilot) without changing story facts |

The author can also type a freeform intent ("make the dialogue crueler",
"strip the purple prose"). Honor it.

## Guardrails (non-negotiable)

- **Continuity is locked.** Do not change established names, established facts,
  timeline, who-knows-what, or any outline beat the scene must hit. If a revision
  *requires* changing a fact, STOP and ask first.
- **No new canon.** If the rewrite tempts you to invent a detail, flag it with
  `[INVENTED: ...]` per the anti-hallucination rules rather than slipping it in.
- **Voice over cleverness.** A revision that reads better but doesn't sound like
  the author has failed. Match the style profile first.
- **One passage only.** Adjacent scenes are out of scope unless the author
  explicitly widens the target.

## Safety

A backup is taken automatically by the post-write hook before the file is
modified. If the author dislikes the result:
- Revert with `/kiln:kiln-restore` (selective, chapter scope), or
- Re-run `/kiln:kiln-rewrite` with a different intent — the original
  is preserved in the incremental backups.

## Prerequisites

Requires at least one drafted chapter in `draft/chapters/`. Works best with a
style profile and story bible present (for voice and continuity fidelity).

## What Happens Next

- Approve the rewrite, or re-run with a sharpened intent.
- Run `/kiln:kiln-edit` for a full multi-level pass when the whole
  manuscript is ready.
- Run `/kiln:kiln-check` to re-check the revised chapter against
  the five quality agents.
