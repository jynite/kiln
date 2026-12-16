# Planning Variables

Kiln plans a book by filling about 90 named variables. None of them is cut. By default Kiln fills each one itself from the premise and the earlier answers, and asks the author only when it can't make a useful guess or when the variable is marked **ask**. The author can switch to full Q&A at any point, and can reopen any single variable later.

`SKILL.md` (Phase 2) has the workflow. This file is the list.

## How to read the tables

- **Variable:** the name to use with the author and in the read-back. `quest.burden_origin` is saved as document `doc2_quest_strand`, key `burden_origin`; `references/question-key-mapping.md` has every save command.
- **Ask in plain words:** the question as the author sees it. Swap `[Name]` for the protagonist's name and `[Villain]` for the antagonist's. The questions say "she" only as a placeholder; use the protagonist's own pronouns. Never show Kiln's labels (Burden, Fire, Bonds, Shadow, Firing Point, Mercy) in a question.
- **Fill from:** what Kiln reads to make its own guess.
- **Options differ in:** the direction the options spread across. Write the options from the premise and earlier answers, in the book's own names, one short line each. They must point different ways along this direction, not repeat one idea three times. Never offer a stock trope list.
- **Ask when:** `infer` means fill it, and ask only if no useful guess is possible. `ask` means a wrong guess would derail a later step (the outline, a death, the ending), so ask unless the author already answered it or said "you decide" for planning as a whole.

## Every question, every time

- Three options written from the premise, plus **You decide** (Kiln picks; save it `--by kiln`). The tool adds "Other" for the author's own words.
- When the author types their own answer, save it word for word with `--words`.
- At most 4 questions per round, usually 2. Concrete questions before abstract ones.
- "Not sure yet" is allowed. Leave the variable empty and come back to it after the read-back, or let Kiln fill it and mark it.

---

## Round 1: what the author already knows

Ask these first, together, before anything else.

| Variable | Ask in plain words | Saved with | Ask when |
|---|---|---|---|
| `project.clearest_scene` | Which scene do you already see most clearly? Describe it however it comes. | `--set clearest_scene` | ask |
| `project.wanted_ending` | How do you want it to end? What should the last chapters earn? | `--set wanted_ending` | ask |

Offer options here only if the premise suggests them; free text is the point. Everything after builds toward this scene and this ending.

## Round 2: taste by example

| Variable | Ask in plain words | Saved with | Ask when |
|---|---|---|---|
| `project.loved_book` | Name a book (or show, or film) you'd love this to sit next to, and what you love in it. | `--set loved_book` | ask |
| `project.avoid_book` | Name one you'd hate it to resemble, and why. | `--set avoid_book` | ask |

Save both in the author's words. The writer and editor read them from the Kiln Thesis.

## Round 3: shape of the book

| Variable | Ask in plain words | Fill from | Options differ in | Ask when |
|---|---|---|---|---|
| `project.genre` | What kind of book is this? | Premise, loved book | Genre (pick up to two for a blend) | infer |
| `project.vibe` | What should reading it feel like? | Premise, both books | Mood: dark, fun, cozy, eerie | infer |
| `scope.target_length` | How long do you see it? | Genre | Standard (100-150K), Epic (150-250K), Extended or series | ask |
| `scope.complexity` | Whose eyes do we see it through? | Premise | One narrator, two, or a rotating group | ask |

Genre and vibe are saved with `--set`; length and complexity with `--scope`. The phase 1 section of `SKILL.md` has the exact commands.

---

## The thesis (`doc1_kiln_thesis`)

| Variable | Ask in plain words | Fill from | Options differ in | Ask when |
|---|---|---|---|---|
| `thesis.burden_type` | By the end, what does [Name] have to do, get, protect or stop? | Premise, wanted ending | What the goal is: a thing, a person, a truth, a role | ask |
| `thesis.fire_type` | What is [Name] afraid of using, the power or pull inside her that could ruin her? | Premise, genre | Where the danger lives: a gift, a bloodline, knowledge, a change in her | infer |
| `thesis.core_bond_type` | Who is the one person [Name] can't lose? | Premise, clearest scene | The kind of tie: love, family, friend, teacher, former enemy | infer |
| `thesis.shadow_connection` | How is [Villain] a version of [Name]? | Premise | What they share: a power, a teacher, a wound, a goal | infer |
| `thesis.forging_become` | Who does [Name] have to become to win? | Wanted ending, fire_type | The change: leader, master of her power, someone who trusts again | infer |
| `thesis.shadow_represents` | What must [Name] not turn into on the way? | shadow_connection, forging_become | The failure: [Villain]'s path, a tyrant, someone hollow | infer |
| `thesis.antagonist_truth` | What does [Villain] believe that's partly right? | shadow_connection, premise | Their argument, written as one line [Villain] would say | infer |
| `thesis.surrender_type` | At the end, what does [Name] give up to win? | Wanted ending, fire_type, core_bond_type | What's lost: the power, a belief, revenge, a role, a person | ask |
| `thesis.theme` | What is the book arguing? | All thesis answers above | Three one-line arguments drawn from her change and her loss | infer, ask last |
| `thesis.blade_purpose` | After it's over, who is [Name] and what does she do with what she learned? | Wanted ending, surrender_type | Where she ends: guarding, teaching, healing, leading, gone | infer |

## The goal's path (`doc2_quest_strand`)

| Variable | Ask in plain words | Fill from | Options differ in | Ask when |
|---|---|---|---|---|
| `quest.burden_origin` | How does [Name] end up with this? | Premise, clearest scene | How willing she was | infer |
| `quest.why_protagonist` | Why does it have to be [Name] and not someone else? | Premise, fire_type | What only she has: a power, a position, survival, a choice | infer |
| `quest.antagonist_stake` | Why does [Villain] want to stop her? | antagonist_truth | What [Villain] loses if she wins | infer |
| `quest.quest_escalation` | How does it grow from [Name]'s problem into everyone's? | Premise, world | What widens it: a conspiracy, a bigger threat, people following her | infer |
| `quest.impossible_requirement` | What makes it look impossible? | Premise, world | The obstacle: place, price, enemy, time, lost knowledge | infer |
| `quest.resolution_method` | When it's done, what has happened to the goal? | Wanted ending, surrender_type | Destroyed, changed, handed on, returned, sealed | infer |

## Her power or pull (`doc3_fire_strand`)

| Variable | Ask in plain words | Fill from | Options differ in | Ask when |
|---|---|---|---|---|
| `fire.fire_manifestation` | How does it first show itself? | Clearest scene, fire_type | All at once in a crisis, slowly, set off by something, always there but hidden | infer |
| `fire.fire_danger` | What happens if [Name] loses control of it? | fire_type, shadow_represents | Who pays: her mind, her body, the people near her | infer |
| `fire.cost_of_use` | What does it cost her each time she uses it? (Her personal price; the world's rules come later.) | fire_type, genre | Body, feelings, memory, attention from enemies | infer |
| `fire.mastery_path` | What does [Name] have to accept about herself to control it? | forging_become, lie | The inner truth she's avoiding | infer |
| `fire.hardening_line` | Partway through, what line does she cross that she swore she wouldn't? | fire_danger, core_bond_type | Who it hurts: strangers, allies, someone she loves | infer |
| `fire.mastery_method` | What event finally lets her control it? | mastery_path, wanted ending | What brings it: nearly dying, help from someone unlikely, protecting someone, understanding [Villain] | infer |

## The people around her (`doc4_bonds_strand`)

| Variable | Ask in plain words | Fill from | Options differ in | Ask when |
|---|---|---|---|---|
| `bonds.faithful_companion` | Who stays with [Name] when she can't go on? | Clearest scene, characters named so far | Who: an old friend, a guard, an unlikely ally, family | infer |
| `bonds.sacrifice_character` | Does someone close to her die or leave for good? If so, who? | surrender_type, characters named so far | Yes and who, or nobody | ask |
| `bonds.betrayal_source` | Which relationship breaks under the pressure? | core_bond_type, hardening_line | Which tie and what breaks it | infer |
| `bonds.bonds_expansion` | Who joins her side in the second half? | World, quest_escalation | Who: people with power, fighters, specialists, ordinary people, defectors | infer |
| `bonds.bond_that_saves` | In her worst moment, who pulls her back? | core_bond_type, faithful_companion | Characters already named | infer |
| `bonds.bonds_fate` | Where do these people end up after the ending? | Wanted ending, blade_purpose | Together, scattered, some of each | infer |

## The five turning points (`doc5_firing_points`)

Ask these four for each point. In questions call them by what happens, not by number:

| Point | Plain name |
|---|---|
| `fp0_spark` | the event that ends [Name]'s normal life |
| `fp1_first` | the first real test, which she isn't ready for |
| `fp2_second` | the midpoint failure, caused by how she has changed |
| `fp3_third` | the darkest point, just before the final push |
| `climax` | the final choice |

| Variable | Ask in plain words | Fill from | Options differ in | Ask when |
|---|---|---|---|---|
| `turns.<point>.quest_crisis` | At [point], what goes wrong with the goal? | The quest answers, the turning point before | The setback | infer |
| `turns.<point>.fire_crisis` | At [point], what goes wrong with her power or pull? | The fire answers | The danger | infer |
| `turns.<point>.bonds_crisis` | At [point], what happens between her and the people she loves? | The bonds answers | Who is strained or lost | infer |
| `turns.<point>.sacrifice` | To get through [point], what does she let slip? | The three crises above | The goal, her control, or a person | infer |

That is 20 variables. The climax ones follow from `thesis.surrender_type` and `project.wanted_ending`; never contradict them.

## The antagonist (`doc6_shadow`)

| Variable | Ask in plain words | Fill from | Options differ in | Ask when |
|---|---|---|---|---|
| `shadow.origin_parallel` | What do [Name] and [Villain] share in their past? (The history; `thesis.shadow_connection` is what it means.) | shadow_connection | Home, teacher, power, a shared loss, the same first goal | infer |
| `shadow.divergence` | What moment sent them different ways? | origin_parallel, antagonist_truth | The choice each made | infer |
| `shadow.antagonist_want` | What does [Villain] think they're fighting for? | antagonist_truth | Protecting someone, justice, a better order, getting something back | infer |
| `shadow.compelling_offer` | Late in the book, what does [Villain] offer her? | antagonist_want, core_bond_type | An alliance, shared power, safety for someone she loves | infer |
| `shadow.why_tempting` | Why would she almost say yes? | compelling_offer, fire_danger | What she'd gain | infer |
| `shadow.hidden_cost` | What would saying yes cost her? | shadow_represents | What she'd lose | infer |
| `shadow.defeat_method` | How is [Villain] beaten? | Wanted ending, surrender_type | By her choice, by an old mercy coming back, by their own belief | infer |
| `shadow.antagonist_end` | What happens to [Villain] after? | defeat_method, vibe | Dies, redeemed, locked away, escapes, spared | infer |

## The protagonist (`doc7_cast_bible.protagonist`)

| Variable | Ask in plain words | Fill from | Options differ in | Ask when |
|---|---|---|---|---|
| `cast.protagonist.unlit_state` | Who is [Name] when the book opens? | Premise, clearest scene | Restless, content, withdrawn, blocked | infer |
| `cast.protagonist.wound` | What still hurts from before the book starts? | Premise | A loss, a failure, a betrayal, guilt | infer |
| `cast.protagonist.lie` | What does [Name] believe about herself that isn't true? | wound, mastery_path | The belief, as one line she'd say | infer |

Then ask once: "Is there anyone else you already see clearly? Tell me about them." Save each character the author describes (`doc7_cast_bible.<name>`), in their words.

## The mercies (`doc8_mercy_ledger`)

Four times, `mercy_1` to `mercy_4`, spread across the book. 16 variables.

| Variable | Ask in plain words | Fill from | Options differ in | Ask when |
|---|---|---|---|---|
| `mercy.<n>.recipient` | Who does [Name] spare or help when she didn't have to? | Characters, turning points | An enemy, a traitor, a monster, a rival | infer |
| `mercy.<n>.act` | What exactly does she do for them? | recipient | Spares, forgives, helps, tells the truth | infer |
| `mercy.<n>.cost` | What does it cost her right away? | act, the nearest turning point | Ground lost, time, an ally in danger, her friends' trust | infer |
| `mercy.<n>.payoff` | How does it come back to help her later? | defeat_method, the turning points | Information, an ally at the right moment, a defection, a way in | infer |

## The world (`doc9_world_bible`)

| Variable | Ask in plain words | Fill from | Options differ in | Ask when |
|---|---|---|---|---|
| `world.world_wound` | What's broken in the world that the story fixes or ends? | Premise, quest_escalation | Something returning, something failing, something ending | infer |
| `world.power_source` | Where does power come from here? (Magic, or money, family, status.) | Genre, fire_type | Blood, outside forces, study, gods, nature, machines | infer |
| `world.power_limitations` | What rules or limits apply to everyone who uses it? | power_source | Price, scarcity, narrowness, conditions | infer |
| `world.previous_wielders` | What happened to the last people who had it? | fire_danger | All fell, one succeeded, sealed away, caused this | infer |
| `world.key_locations` | Which four or five places does the story need? | Clearest scene, turning points | Places already named in the premise and answers | infer |
| `world.world_mirror` | Does the world change with [Name]? How? | fire_type, vibe | Weather, land, people, nothing at all | infer |
| `world.cultures` | Which groups or peoples matter to the plot? | Premise, bonds_expansion | One, two in conflict, many | infer |
| `world.history` | What from the past still shapes the present? | previous_wielders, world_wound | A war, a lost age, a cycle, a hidden truth | infer |

---

## The read-back

There are no per-document check questions. When every variable has an answer (or the author has left it open), show one read-back:

```bash
python scripts/load_state.py "<project_path>" --readback
```

Show it grouped by document, in plain words, with Kiln's choices marked. Ask one question: approve it all, or name what to change. Reopen only the variables the author names, then mark the documents complete.
