---
paths: draft/**/*.md, manuscript/**/*.md, planning/**/*.md, outline/**/*.md
---

# No AI Tells

Readers spot machine-written fiction by its habits, not its grammar. These rules keep everything Kiln writes from sounding generated: chapters, planning documents and outlines. They apply automatically. A scanner (`scripts/scan_ai_tells.py`) runs after every save and asks for fixes when tells cluster, the `tell-checker` agent joins every bi-chapter review, and `/kiln-rewrite` has a De-AI intent. Planning and outline documents keep their headings and lists.

## What always wins over these rules

- **The author's style profile.** If the sample uses dashes, fragments or triplets on purpose, keep them. The profile sets the voice; this list only catches habits the author never chose.
- **The project's genre and vibe.** A cozy romance and a grimdark war novel break different rules on purpose. Read the genre and vibe from the Kiln Thesis before judging.
- **Story facts.** Never change a plot event, a plant or payoff, a name, a timeline fact or what a character knows while removing a tell.
- **Dialogue in character.** A character can talk in clichés, hedge, or repeat themselves if that's who they are. Judge narration harder than speech.
- **One hit proves nothing.** Most of these are only a problem when they cluster or repeat across a chapter. A single "quietly" is fine.

## Staging instead of telling the story

1. **Not X, but Y.** "It wasn't fear. It was something older." Cut the denied half when nobody claimed it. Say the real thing directly. Keep a contrast when both halves carry information ("He didn't lose the sword. He sold it.").
2. **The moral at the end of the scene.** A one-line paragraph that names what the scene already showed: "Some debts can't be repaid." "And that was the problem." If the reader can infer it, cut it and end on the last concrete beat. Don't replace it with a different moral.
3. **Drawn-out fragments.** "She waited. And waited. Nothing." used to fake tension. Use it once in a book on purpose, not every chapter.
4. **Fake-deep sayings.** "At its core, loyalty is a kind of debt." If a line sounds like a poster, replace it with what the character does or wants.
5. **The run-up.** "Here's the thing about Mara:", "What she didn't know was". Get to the thing.

## Rhythm on autopilot

6. **Triplets everywhere.** Three adjectives, three sensory details, three short clauses, paragraph after paragraph. Keep a list of three only when each item does different work. Use one or two strong details instead.
7. **Same sentence shape in a row.** "He drew his blade. He stepped forward. He swung." Vary it unless the repetition is a deliberate beat.
8. **Dashes as glue.** Em dashes joining every second clause. Use a comma, a period, or "and". Keep a dash for a real interruption or a cut-off line of dialogue.
9. **Hedged description.** "Something like anger", "almost a smile", "a sort of", "seemed to" stacked on each other. Commit to what the POV character sees.

## Stock phrases and inflation

10. **The AI word list.** In narration, watch for clusters of: tapestry, testament, intricate, palpable, visceral, unspoken, a dance of, the weight of, delve, myriad, ethereal, symphony, kaleidoscope, beacon, ministrations. Replace with a concrete detail from this world.
11. **Body-language clichés.** A breath they didn't know they were holding. A jaw that tightened. Eyes that darkened. Something shifted in his chest. A smile that didn't reach her eyes. Find the gesture only this character would make.
12. **Inflated stakes.** Everything is "everything", every choice "changed everything", every silence "deafening". Save the big words for the few moments that earned them.
13. **-ing tails that explain.** "She closed the door, signaling the end of the conversation." The action already said it. Cut the tail.
14. **Characters who talk about their feelings like a therapy session.** "I feel like you never let me in, and it makes me feel invisible." People dodge, deflect and say the wrong thing. Let subtext carry it.

## Leftovers that should never reach the page

15. **Chatbot residue.** Notes like "Here is the revised scene", "I hope this captures the tone", or a summary of changes inside a chapter file.
16. **Bold, headings or bullet points inside the story text.** Scene headings and the end-of-chapter checklist are fine; formatting in the middle of a scene is not.
17. **Explaining what the reader just saw.** A recap paragraph after a fight or reveal. Trust the scene.

## How to fix a passage

1. Read the whole scene first. Find what it is for, and notice repeated moves across paragraphs, not just single words.
2. Rewrite only the passages that need it. You can merge, split or reorder sentences. If a spot needs a concrete detail, take it from the world bible, cast bible or earlier chapters. If nothing fits, simplify instead of inventing; new facts follow `anti-hallucination.md`.
3. Read the rewrite against this list again. Fixing one tell often creates another (a cut moral becomes a new dramatic fragment).
4. Compare with the original. Every story fact, the meaning of every line of dialogue, and every plant must still be there. If the rewrite lost the author's voice, put the original phrasing back.
