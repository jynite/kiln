# Variable to State Key Mapping

Every planning variable in `question-sequences.md` and the command that saves it. Save each answer the moment it's set, whether the author gave it or Kiln filled it in.

## How to save

```bash
python scripts/save_state.py <project_path> --answer <document> <state_key> "<question_text>" "<answer>" "<description>" [--by kiln] [--words "<author's exact words>"]
```

- `question_text`: the question as you asked it (or would have asked it, when Kiln filled it in).
- `answer` and `description`: the option label and its line.
- `--by kiln`: Kiln inferred it, or the author said "you decide". Leave it off when the author chose.
- `--words`: whatever the author typed, word for word. The planning documents show these words in place of the option label.

Saving a variable again replaces it. That is how the author reopens one.

Project-level answers use `--set`:

| Variable | Save Command |
|---|---|
| `project.clearest_scene` | `--set clearest_scene "<their words>"` |
| `project.wanted_ending` | `--set wanted_ending "<their words>"` |
| `project.loved_book` | `--set loved_book "<their words>"` |
| `project.avoid_book` | `--set avoid_book "<their words>"` |
| `project.genre` | `--set genre "<their words>"` |
| `project.vibe` | `--set vibe "<their words>"` |
| `project.question_mode` | `--set question_mode full` (or `infer`, the default) |
| `scope.target_length`, `scope.complexity` | `--scope <standard|epic|extended> <single|dual|ensemble>` |

After the read-back is approved, mark each document done with `--complete <n>`.

---

## Document 1: Kiln Thesis

**Document key:** `doc1_kiln_thesis`

| Variable | State Key | Save Command |
|---|---|---|
| `thesis.burden_type` | `burden_type` | `--answer doc1_kiln_thesis burden_type` |
| `thesis.fire_type` | `fire_type` | `--answer doc1_kiln_thesis fire_type` |
| `thesis.core_bond_type` | `core_bond_type` | `--answer doc1_kiln_thesis core_bond_type` |
| `thesis.shadow_connection` | `shadow_connection` | `--answer doc1_kiln_thesis shadow_connection` |
| `thesis.forging_become` | `forging_become` | `--answer doc1_kiln_thesis forging_become` |
| `thesis.shadow_represents` | `shadow_represents` | `--answer doc1_kiln_thesis shadow_represents` |
| `thesis.antagonist_truth` | `antagonist_truth` | `--answer doc1_kiln_thesis antagonist_truth` |
| `thesis.surrender_type` | `surrender_type` | `--answer doc1_kiln_thesis surrender_type` |
| `thesis.theme` | `theme` | `--answer doc1_kiln_thesis theme` |
| `thesis.blade_purpose` | `blade_purpose` | `--answer doc1_kiln_thesis blade_purpose` |

---

## Document 2: Quest Strand Map

**Document key:** `doc2_quest_strand`

| Variable | State Key | Save Command |
|---|---|---|
| `quest.burden_origin` | `burden_origin` | `--answer doc2_quest_strand burden_origin` |
| `quest.why_protagonist` | `why_protagonist` | `--answer doc2_quest_strand why_protagonist` |
| `quest.antagonist_stake` | `antagonist_stake` | `--answer doc2_quest_strand antagonist_stake` |
| `quest.quest_escalation` | `quest_escalation` | `--answer doc2_quest_strand quest_escalation` |
| `quest.impossible_requirement` | `impossible_requirement` | `--answer doc2_quest_strand impossible_requirement` |
| `quest.resolution_method` | `resolution_method` | `--answer doc2_quest_strand resolution_method` |

---

## Document 3: Fire Strand Map

**Document key:** `doc3_fire_strand`

| Variable | State Key | Save Command |
|---|---|---|
| `fire.fire_manifestation` | `fire_manifestation` | `--answer doc3_fire_strand fire_manifestation` |
| `fire.fire_danger` | `fire_danger` | `--answer doc3_fire_strand fire_danger` |
| `fire.cost_of_use` | `cost_of_use` | `--answer doc3_fire_strand cost_of_use` |
| `fire.mastery_path` | `mastery_path` | `--answer doc3_fire_strand mastery_path` |
| `fire.hardening_line` | `hardening_line` | `--answer doc3_fire_strand hardening_line` |
| `fire.mastery_method` | `mastery_method` | `--answer doc3_fire_strand mastery_method` |

---

## Document 4: Bonds Strand Map

**Document key:** `doc4_bonds_strand`

| Variable | State Key | Save Command |
|---|---|---|
| `bonds.faithful_companion` | `faithful_companion` | `--answer doc4_bonds_strand faithful_companion` |
| `bonds.sacrifice_character` | `sacrifice_character` | `--answer doc4_bonds_strand sacrifice_character` |
| `bonds.betrayal_source` | `betrayal_source` | `--answer doc4_bonds_strand betrayal_source` |
| `bonds.bonds_expansion` | `bonds_expansion` | `--answer doc4_bonds_strand bonds_expansion` |
| `bonds.bond_that_saves` | `bond_that_saves` | `--answer doc4_bonds_strand bond_that_saves` |
| `bonds.bonds_fate` | `bonds_fate` | `--answer doc4_bonds_strand bonds_fate` |

---

## Document 5: Firing Point Blueprints

The same four keys for each point.

### Spark

**Document key:** `doc5_firing_points.fp0_spark`

| Variable | State Key | Save Command |
|---|---|---|
| `turns.fp0_spark.quest_crisis` | `quest_crisis` | `--answer doc5_firing_points.fp0_spark quest_crisis` |
| `turns.fp0_spark.fire_crisis` | `fire_crisis` | `--answer doc5_firing_points.fp0_spark fire_crisis` |
| `turns.fp0_spark.bonds_crisis` | `bonds_crisis` | `--answer doc5_firing_points.fp0_spark bonds_crisis` |
| `turns.fp0_spark.sacrifice` | `sacrifice` | `--answer doc5_firing_points.fp0_spark sacrifice` |

### First Firing

**Document key:** `doc5_firing_points.fp1_first`

| Variable | State Key | Save Command |
|---|---|---|
| `turns.fp1_first.quest_crisis` | `quest_crisis` | `--answer doc5_firing_points.fp1_first quest_crisis` |
| `turns.fp1_first.fire_crisis` | `fire_crisis` | `--answer doc5_firing_points.fp1_first fire_crisis` |
| `turns.fp1_first.bonds_crisis` | `bonds_crisis` | `--answer doc5_firing_points.fp1_first bonds_crisis` |
| `turns.fp1_first.sacrifice` | `sacrifice` | `--answer doc5_firing_points.fp1_first sacrifice` |

### Second Firing

**Document key:** `doc5_firing_points.fp2_second`

| Variable | State Key | Save Command |
|---|---|---|
| `turns.fp2_second.quest_crisis` | `quest_crisis` | `--answer doc5_firing_points.fp2_second quest_crisis` |
| `turns.fp2_second.fire_crisis` | `fire_crisis` | `--answer doc5_firing_points.fp2_second fire_crisis` |
| `turns.fp2_second.bonds_crisis` | `bonds_crisis` | `--answer doc5_firing_points.fp2_second bonds_crisis` |
| `turns.fp2_second.sacrifice` | `sacrifice` | `--answer doc5_firing_points.fp2_second sacrifice` |

### Third Firing

**Document key:** `doc5_firing_points.fp3_third`

| Variable | State Key | Save Command |
|---|---|---|
| `turns.fp3_third.quest_crisis` | `quest_crisis` | `--answer doc5_firing_points.fp3_third quest_crisis` |
| `turns.fp3_third.fire_crisis` | `fire_crisis` | `--answer doc5_firing_points.fp3_third fire_crisis` |
| `turns.fp3_third.bonds_crisis` | `bonds_crisis` | `--answer doc5_firing_points.fp3_third bonds_crisis` |
| `turns.fp3_third.sacrifice` | `sacrifice` | `--answer doc5_firing_points.fp3_third sacrifice` |

### Climax

**Document key:** `doc5_firing_points.climax`

| Variable | State Key | Save Command |
|---|---|---|
| `turns.climax.quest_crisis` | `quest_crisis` | `--answer doc5_firing_points.climax quest_crisis` |
| `turns.climax.fire_crisis` | `fire_crisis` | `--answer doc5_firing_points.climax fire_crisis` |
| `turns.climax.bonds_crisis` | `bonds_crisis` | `--answer doc5_firing_points.climax bonds_crisis` |
| `turns.climax.sacrifice` | `sacrifice` | `--answer doc5_firing_points.climax sacrifice` |

---

## Document 6: Shadow Profile

**Document key:** `doc6_shadow`

| Variable | State Key | Save Command |
|---|---|---|
| `shadow.origin_parallel` | `origin_parallel` | `--answer doc6_shadow origin_parallel` |
| `shadow.divergence` | `divergence` | `--answer doc6_shadow divergence` |
| `shadow.antagonist_want` | `antagonist_want` | `--answer doc6_shadow antagonist_want` |
| `shadow.compelling_offer` | `compelling_offer` | `--answer doc6_shadow compelling_offer` |
| `shadow.why_tempting` | `why_tempting` | `--answer doc6_shadow why_tempting` |
| `shadow.hidden_cost` | `hidden_cost` | `--answer doc6_shadow hidden_cost` |
| `shadow.defeat_method` | `defeat_method` | `--answer doc6_shadow defeat_method` |
| `shadow.antagonist_end` | `antagonist_end` | `--answer doc6_shadow antagonist_end` |

---

## Document 7: Cast Bible (protagonist)

**Document key:** `doc7_cast_bible.protagonist`

| Variable | State Key | Save Command |
|---|---|---|
| `cast.protagonist.unlit_state` | `unlit_state` | `--answer doc7_cast_bible.protagonist unlit_state` |
| `cast.protagonist.wound` | `wound` | `--answer doc7_cast_bible.protagonist wound` |
| `cast.protagonist.lie` | `lie` | `--answer doc7_cast_bible.protagonist lie` |

---

### Other characters

Save each character the author describes with the character's name as the document part: `--answer doc7_cast_bible.<name> role "..." "..." "..."`. Keep their description in `--words`.

---

## Document 8: Mercy Ledger

The same four keys for each mercy.

### Mercy 1

**Document key:** `doc8_mercy_ledger.mercy_1`

| Variable | State Key | Save Command |
|---|---|---|
| `mercy.mercy_1.recipient` | `recipient` | `--answer doc8_mercy_ledger.mercy_1 recipient` |
| `mercy.mercy_1.act` | `act` | `--answer doc8_mercy_ledger.mercy_1 act` |
| `mercy.mercy_1.cost` | `cost` | `--answer doc8_mercy_ledger.mercy_1 cost` |
| `mercy.mercy_1.payoff` | `payoff` | `--answer doc8_mercy_ledger.mercy_1 payoff` |

### Mercy 2

**Document key:** `doc8_mercy_ledger.mercy_2`

| Variable | State Key | Save Command |
|---|---|---|
| `mercy.mercy_2.recipient` | `recipient` | `--answer doc8_mercy_ledger.mercy_2 recipient` |
| `mercy.mercy_2.act` | `act` | `--answer doc8_mercy_ledger.mercy_2 act` |
| `mercy.mercy_2.cost` | `cost` | `--answer doc8_mercy_ledger.mercy_2 cost` |
| `mercy.mercy_2.payoff` | `payoff` | `--answer doc8_mercy_ledger.mercy_2 payoff` |

### Mercy 3

**Document key:** `doc8_mercy_ledger.mercy_3`

| Variable | State Key | Save Command |
|---|---|---|
| `mercy.mercy_3.recipient` | `recipient` | `--answer doc8_mercy_ledger.mercy_3 recipient` |
| `mercy.mercy_3.act` | `act` | `--answer doc8_mercy_ledger.mercy_3 act` |
| `mercy.mercy_3.cost` | `cost` | `--answer doc8_mercy_ledger.mercy_3 cost` |
| `mercy.mercy_3.payoff` | `payoff` | `--answer doc8_mercy_ledger.mercy_3 payoff` |

### Mercy 4

**Document key:** `doc8_mercy_ledger.mercy_4`

| Variable | State Key | Save Command |
|---|---|---|
| `mercy.mercy_4.recipient` | `recipient` | `--answer doc8_mercy_ledger.mercy_4 recipient` |
| `mercy.mercy_4.act` | `act` | `--answer doc8_mercy_ledger.mercy_4 act` |
| `mercy.mercy_4.cost` | `cost` | `--answer doc8_mercy_ledger.mercy_4 cost` |
| `mercy.mercy_4.payoff` | `payoff` | `--answer doc8_mercy_ledger.mercy_4 payoff` |

---

## Document 9: World Bible

**Document key:** `doc9_world_bible`

| Variable | State Key | Save Command |
|---|---|---|
| `world.world_wound` | `world_wound` | `--answer doc9_world_bible world_wound` |
| `world.power_source` | `power_source` | `--answer doc9_world_bible power_source` |
| `world.power_limitations` | `power_limitations` | `--answer doc9_world_bible power_limitations` |
| `world.previous_wielders` | `previous_wielders` | `--answer doc9_world_bible previous_wielders` |
| `world.key_locations` | `key_locations` | `--answer doc9_world_bible key_locations` |
| `world.world_mirror` | `world_mirror` | `--answer doc9_world_bible world_mirror` |
| `world.cultures` | `cultures` | `--answer doc9_world_bible cultures` |
| `world.history` | `history` | `--answer doc9_world_bible history` |

---

## Examples

```bash
# The author picked an option
python scripts/save_state.py "./kiln-project" --answer doc2_quest_strand burden_origin "How does Mara end up with the Ashkey?" "Taken from her teacher" "She pulls it from his hand as he dies"

# Kiln filled it in, or the author said "you decide"
python scripts/save_state.py "./kiln-project" --answer doc3_fire_strand cost_of_use "What does it cost her each time she uses it?" "A memory" "She loses a memory of her own" --by kiln

# The author typed their own answer
python scripts/save_state.py "./kiln-project" --answer doc1_kiln_thesis theme "What is the book arguing?" "Other" "In the author's words" --words "you can't outrun what you owe"

# Read back everything Kiln believes
python scripts/load_state.py "./kiln-project" --readback
```

**Stored format:**
```json
{
  "question": "What does it cost her each time she uses it?",
  "answer": "A memory",
  "description": "She loses a memory of her own",
  "set_by": "kiln"
}
```
