#!/usr/bin/env python3
"""
Compile all planning documents from collected answers.

Usage:
    python compile_documents.py <project_path>

Generates all 9 planning documents plus a summary card.

Answer format support:
    Handles both old format (string values) and new format (dict with question/answer/description).
"""

import json
import os
import sys
from datetime import datetime


def load_state(project_path: str) -> dict:
    """Load state from project directory, checking new location first."""
    # New location: .kiln/state/planning-state.json
    new_path = os.path.join(project_path, ".kiln", "state", "planning-state.json")
    if os.path.exists(new_path):
        with open(new_path, 'r', encoding="utf-8") as f:
            return json.load(f)

    # Legacy location: state.json at project root
    legacy_path = os.path.join(project_path, "state.json")
    if os.path.exists(legacy_path):
        with open(legacy_path, 'r', encoding="utf-8") as f:
            return json.load(f)

    raise FileNotFoundError(
        f"No state file found. Checked:\n"
        f"  - {new_path}\n"
        f"  - {legacy_path}"
    )


def get_answer(answers: dict, key: str, default: str = '') -> str:
    """
    Extract answer value from answers dict.

    Handles both formats:
    - Old format: answers[key] is a string
    - New format: answers[key] is {"question": "...", "answer": "...", "description": "..."}

    Args:
        answers: The answers dict for a document
        key: The answer key to look up
        default: Default value if key not found

    Returns:
        The answer string value
    """
    value = answers.get(key)
    if value is None:
        return default
    if isinstance(value, dict):
        # The author's exact words win over the option label they picked
        return value.get('author_words') or value.get('answer', default)
    return value


def generate_kiln_thesis(state: dict, output_dir: str) -> str:
    """Generate the Kiln Thesis document."""
    answers = state["answers"]["doc1_kiln_thesis"]
    project = state["project"]

    content = f"""# Kiln Thesis: {project['title']}

## Genre and Vibe

**Genre:** {project.get('genre') or '[genre]'}
**Vibe:** {project.get('vibe') or '[what reading it should feel like]'}
**A book they love:** {project.get('loved_book') or '[not given]'}
**A book it must not resemble:** {project.get('avoid_book') or '[not given]'}
**The scene they see most clearly:** {project.get('clearest_scene') or '[not given]'}
**The ending they want to earn:** {project.get('wanted_ending') or '[not given]'}

Drafting, editing, reviews and the AI-tell rules read these, in the author's words. A cozy book and a grim one break different rules on purpose.

---

## The Forging Question

> Can the protagonist become {get_answer(answers, 'forging_become', '[what they must become]')} without becoming {get_answer(answers, 'shadow_represents', '[what the shadow represents]')}?

---

## The Three Strands

### The Burden (Quest Strand)
**Nature:** {get_answer(answers, 'burden_type', '[burden type]')}

The external weight that must be carried toward resolution.

### The Fire (Fire Strand)
**Nature:** {get_answer(answers, 'fire_type', '[fire type]')}

The internal power that threatens to consume.

### The Core Bond (Bonds Strand)
**Bond Type:** {get_answer(answers, 'core_bond_type', '[bond type]')}

The anchor that cannot break.

---

## The Shadow

**Connection:** {get_answer(answers, 'shadow_connection', '[connection]')}
**Their Truth:** "{get_answer(answers, 'antagonist_truth', '[antagonist philosophy]')}"

What the protagonist could become if the forging fails.

---

## The Theme

> {get_answer(answers, 'theme', '[theme statement]')}

---

## The Surrender

At the Climax, the protagonist must willingly surrender: **{get_answer(answers, 'surrender_type', '[surrender]')}**

---

## The Blade's Purpose

After the forging, the protagonist becomes: **{get_answer(answers, 'blade_purpose', '[purpose]')}**

---

## Original Premise

{project['premise']}
"""
    
    filepath = os.path.join(output_dir, "kiln-thesis.md")
    with open(filepath, 'w', encoding="utf-8") as f:
        f.write(content)
    
    return filepath


def generate_quest_strand(state: dict, output_dir: str) -> str:
    """Generate the Quest Strand Map."""
    answers = state["answers"]["doc2_quest_strand"]
    project = state["project"]

    content = f"""# Quest Strand Map: {project['title']}

## The Burden

**Origin:** {get_answer(answers, 'burden_origin', '[origin]')}
**Why This Protagonist:** {get_answer(answers, 'why_protagonist', '[reason]')}

---

## Quest Arc by Movement

### Movement I — Discovery
The burden is discovered/received.

### Movement II — First Attempt
First significant obstacle; first failure.

### Movement III — Expansion
Quest scope expands: {get_answer(answers, 'quest_escalation', '[escalation]')}

### Movement IV — Convergence
All threads converging toward resolution.

### Movement V — Resolution
The burden ends: {get_answer(answers, 'resolution_method', '[resolution]')}

---

## The Antagonist's Stake

**Why They Oppose:** {get_answer(answers, 'antagonist_stake', '[stake]')}

---

## The Impossible Element

**What Makes It Hopeless:** {get_answer(answers, 'impossible_requirement', '[requirement]')}
"""
    
    filepath = os.path.join(output_dir, "strand-maps", "quest-strand.md")
    with open(filepath, 'w', encoding="utf-8") as f:
        f.write(content)
    
    return filepath


def generate_fire_strand(state: dict, output_dir: str) -> str:
    """Generate the Fire Strand Map."""
    answers = state["answers"]["doc3_fire_strand"]
    project = state["project"]

    content = f"""# Fire Strand Map: {project['title']}

## The Fire

**Manifestation:** {get_answer(answers, 'fire_manifestation', '[manifestation]')}

---

## The Danger

**If Unmastered:** {get_answer(answers, 'fire_danger', '[danger]')}

---

## The Cost

**Each Use Costs:** {get_answer(answers, 'cost_of_use', '[cost]')}

---

## Fire Arc by Movement

### Movement I — Awakening
The Fire first manifests.

### Movement II — Instability
Control is partial/unreliable.

### Movement III — Hardening
**The Line Crossed:** {get_answer(answers, 'hardening_line', '[line]')}

### Movement IV — Mastery
**How Achieved:** {get_answer(answers, 'mastery_method', '[method]')}

### Movement V — Surrender/Transformation
The Fire is transformed or surrendered at the Climax.

---

## Mastery Requirements

**What Mastery Requires:** {get_answer(answers, 'mastery_path', '[requirements]')}
"""
    
    filepath = os.path.join(output_dir, "strand-maps", "fire-strand.md")
    with open(filepath, 'w', encoding="utf-8") as f:
        f.write(content)
    
    return filepath


def generate_bonds_strand(state: dict, output_dir: str) -> str:
    """Generate the Bonds Strand Map."""
    answers = state["answers"]["doc4_bonds_strand"]
    project = state["project"]

    content = f"""# Bonds Strand Map: {project['title']}

## Core Bonds

### The Core Bond
From Kiln Thesis.

### The Faithful
**Who:** {get_answer(answers, 'faithful_companion', '[faithful]')}

### The Sacrifice
**Who Dies:** {get_answer(answers, 'sacrifice_character', '[sacrifice]')}

---

## Bonds Arc by Movement

### Movement I — Formation
Core companions commit.

### Movement II — Testing
First strain on relationships.

### Movement III — Expansion & Fracture
**New Allies:** {get_answer(answers, 'bonds_expansion', '[allies]')}
**The Strain:** {get_answer(answers, 'betrayal_source', '[strain]')}

### Movement IV — Sacrifice & Anchor
The sacrifice occurs; core bond proves unbreakable.

### Movement V — Resolution
Bonds holds through final trial.

### Coda — New Bonds
**After the Forging:** {get_answer(answers, 'bonds_fate', '[fate]')}

---

## The Bond That Saves

**Which Bond Anchors:** {get_answer(answers, 'bond_that_saves', '[bond]')}
"""
    
    filepath = os.path.join(output_dir, "strand-maps", "bonds-strand.md")
    with open(filepath, 'w', encoding="utf-8") as f:
        f.write(content)
    
    return filepath


def generate_firing_points(state: dict, output_dir: str) -> list:
    """Generate all Firing Point documents."""
    fp_answers = state["answers"]["doc5_firing_points"]
    project = state["project"]
    filepaths = []

    firing_points = [
        ("fp0_spark", "0", "Spark", "I", "10%"),
        ("fp1_first", "1", "First Firing", "II", "30%"),
        ("fp2_second", "2", "Second Firing", "III", "55%"),
        ("fp3_third", "3", "Third Firing", "IV", "75%"),
        ("climax", "Climax", "Willed Surrender", "V", "85%")
    ]

    for key, num, name, movement, percentage in firing_points:
        answers = fp_answers.get(key, {})

        content = f"""# Firing Point {num}: {name}

**Placement:** End of Movement {movement} (~{percentage})

---

## The Three Crises

### Quest Crisis
{get_answer(answers, 'quest_crisis', '[quest crisis]')}

### Fire Crisis
{get_answer(answers, 'fire_crisis', '[fire crisis]')}

### Bonds Crisis
{get_answer(answers, 'bonds_crisis', '[bonds crisis]')}

---

## The Impossible Choice

The protagonist cannot resolve all three.

---

## The Sacrifice

**What Is Sacrificed:** {get_answer(answers, 'sacrifice', '[sacrifice]')}

---

## The Aftermath

This shapes the protagonist and propels the story into the next movement.
"""
        
        filename = f"fp{num.lower().replace(' ', '-')}-{name.lower().replace(' ', '-')}.md"
        filepath = os.path.join(output_dir, "firing-points", filename)
        with open(filepath, 'w', encoding="utf-8") as f:
            f.write(content)
        filepaths.append(filepath)
    
    return filepaths


def generate_shadow(state: dict, output_dir: str) -> str:
    """Generate the Shadow Profile."""
    answers = state["answers"]["doc6_shadow"]
    project = state["project"]

    content = f"""# Shadow Profile: {project['title']}

## The Parallel Path

**Origin Parallel:** {get_answer(answers, 'origin_parallel', '[parallel]')}

---

## The Divergence Point

**The Moment:** {get_answer(answers, 'divergence', '[divergence]')}

---

## The Antagonist's Truth

> "{get_answer(answers, 'antagonist_want', '[philosophy]')}"

**Why It's Compelling:** The truth within their worldview.

---

## The Shadow's Offer (Beat 26)

**The Offer:** {get_answer(answers, 'compelling_offer', '[offer]')}
**Why It's Tempting:** {get_answer(answers, 'why_tempting', '[temptation]')}
**The Hidden Cost:** {get_answer(answers, 'hidden_cost', '[cost]')}

---

## The Defeat

**How They're Defeated:** {get_answer(answers, 'defeat_method', '[method]')}
**The Antagonist's End:** {get_answer(answers, 'antagonist_end', '[end]')}
"""
    
    filepath = os.path.join(output_dir, "shadow-profile.md")
    with open(filepath, 'w', encoding="utf-8") as f:
        f.write(content)
    
    return filepath


def generate_cast_bible(state: dict, output_dir: str) -> str:
    """Generate the Cast Bible."""
    answers = state["answers"]["doc7_cast_bible"]
    project = state["project"]
    protagonist = answers.get("protagonist", {})
    characters = answers.get("characters", [])

    content = f"""# Cast Bible: {project['title']}

## The Protagonist

### Before the Forging
**Unlit State:** {get_answer(protagonist, 'unlit_state', '[state]')}
**The Wound:** {get_answer(protagonist, 'wound', '[wound]')}
**The Lie:** {get_answer(protagonist, 'lie', '[lie]')}

### After the Forging
**Forged State:** To be determined through the story.
**The Truth:** What they learn.
**The Blade's Purpose:** From Kiln Thesis.

---

## Core Bonds

Characters and their roles in the bonds.

"""

    for char in characters:
        content += f"""### {get_answer(char, 'name', 'Character')}
**Role:** {get_answer(char, 'role', '[role]')}
**Relationship:** {get_answer(char, 'relationship', '[relationship]')}

"""
    
    filepath = os.path.join(output_dir, "cast-bible.md")
    with open(filepath, 'w', encoding="utf-8") as f:
        f.write(content)
    
    return filepath


def generate_mercy_ledger(state: dict, output_dir: str) -> str:
    """Generate the Mercy Ledger."""
    answers = state["answers"]["doc8_mercy_ledger"]
    project = state["project"]

    content = f"""# Mercy Ledger: {project['title']}

## Mercy Engine Overview

The protagonist shows mercy four times. Each costs something. Each pays off unexpectedly.

"""

    mercies = [
        ("mercy_1", "1", "The Seed", "II", "IV"),
        ("mercy_2", "2", "The Investment", "III", "V"),
        ("mercy_3", "3", "The Risk", "IV", "V"),
        ("mercy_4", "4", "The Impossible Gift", "V", "V (Beat 31)")
    ]

    for key, num, name, movement, payoff_movement in mercies:
        mercy = answers.get(key, {})
        content += f"""---

## Mercy {num}: {name}

**Movement:** {movement}
**Recipient:** {get_answer(mercy, 'recipient', '[recipient]')}

**The Merciful Act:** {get_answer(mercy, 'act', '[act]')}

**Immediate Cost:** {get_answer(mercy, 'cost', '[cost]')}

**Later Payoff (Movement {payoff_movement}):** {get_answer(mercy, 'payoff', '[payoff]')}

"""
    
    content += """---

## The Unexpected Agents (Beat 31)

At the moment of three failures, those who received mercy act to enable victory.
"""
    
    filepath = os.path.join(output_dir, "mercy-ledger.md")
    with open(filepath, 'w', encoding="utf-8") as f:
        f.write(content)
    
    return filepath


def generate_world_bible(state: dict, output_dir: str) -> str:
    """Generate the World Bible document."""
    answers = state["answers"]["doc9_world_bible"]
    project = state["project"]

    content = f"""# World Bible: {project['title']}

## The World's Wound

**The Cosmic Problem:** {get_answer(answers, 'world_wound', '[wound]')}

---

## Power System

### Source
**Type:** {get_answer(answers, 'power_source', '[source]')}

### Limitations
{get_answer(answers, 'power_limitations', '[limitations]')}

### Previous Wielders
{get_answer(answers, 'previous_wielders', '[previous wielders]')}

---

## World-Protagonist Mirror

How the world reflects the protagonist's state:
{get_answer(answers, 'world_mirror', '[mirror description]')}

---

## Key Locations

{get_answer(answers, 'key_locations', '[locations]')}

---

## Cultures

{get_answer(answers, 'cultures', '[cultures]')}

---

## History

**Relevant Past:** {get_answer(answers, 'history', '[history]')}
"""
    
    filepath = os.path.join(output_dir, "world-bible.md")
    with open(filepath, 'w', encoding="utf-8") as f:
        f.write(content)
    
    return filepath


def generate_summary(state: dict, output_dir: str) -> str:
    """Generate the Kiln Summary Card."""
    project = state["project"]
    thesis = state["answers"]["doc1_kiln_thesis"]

    content = f"""# Kiln Summary: {project['title']}

## The Forging Question
> Can the protagonist become {get_answer(thesis, 'forging_become', '[X]')} without becoming {get_answer(thesis, 'shadow_represents', '[Y]')}?

## Three Strands
- **Quest:** {get_answer(thesis, 'burden_type', '[burden]')}
- **Fire:** {get_answer(thesis, 'fire_type', '[fire]')}
- **Bonds:** {get_answer(thesis, 'core_bond_type', '[bond]')}

## Four Firing Points + Climax
1. **Spark:** Ordinary world destroyed
2. **First Firing:** First impossible choice
3. **Second Firing:** Trust broken
4. **Third Firing:** Someone dies
5. **Climax:** Willed surrender

## The Mercy Engine
Four costly mercies enable victory through unexpected agents.

## Theme
> {get_answer(thesis, 'theme', '[theme]')}

## The Blade's Purpose
{get_answer(thesis, 'blade_purpose', '[purpose]')}

---

*Generated by Kiln Planner*
*{datetime.now().strftime('%Y-%m-%d')}*
"""
    
    filepath = os.path.join(output_dir, "kiln-summary.md")
    with open(filepath, 'w', encoding="utf-8") as f:
        f.write(content)
    
    return filepath


def compile_all(project_path: str) -> list:
    """Compile all documents."""
    state = load_state(project_path)
    output_dir = os.path.join(project_path, "planning")
    
    # Ensure directories exist
    os.makedirs(os.path.join(output_dir, "strand-maps"), exist_ok=True)
    os.makedirs(os.path.join(output_dir, "firing-points"), exist_ok=True)
    
    files_created = []
    
    print("Generating planning documents...")

    files_created.append(generate_kiln_thesis(state, output_dir))
    print("   [OK] Kiln Thesis")

    files_created.append(generate_quest_strand(state, output_dir))
    print("   [OK] Quest Strand Map")

    files_created.append(generate_fire_strand(state, output_dir))
    print("   [OK] Fire Strand Map")

    files_created.append(generate_bonds_strand(state, output_dir))
    print("   [OK] Bonds Strand Map")

    files_created.extend(generate_firing_points(state, output_dir))
    print("   [OK] Firing Point Blueprints (5)")

    files_created.append(generate_shadow(state, output_dir))
    print("   [OK] Shadow Profile")

    files_created.append(generate_cast_bible(state, output_dir))
    print("   [OK] Cast Bible")

    files_created.append(generate_mercy_ledger(state, output_dir))
    print("   [OK] Mercy Ledger")

    files_created.append(generate_world_bible(state, output_dir))
    print("   [OK] World Bible")

    files_created.append(generate_summary(state, output_dir))
    print("   [OK] Summary Card")

    print(f"\n[OK] Generated {len(files_created)} documents in {output_dir}")
    
    return files_created


def main():
    if len(sys.argv) < 2:
        print("Usage: python compile_documents.py <project_path>")
        sys.exit(1)
    
    project_path = sys.argv[1]
    
    try:
        files = compile_all(project_path)
        print("\nFiles created:")
        for f in files:
            print(f"   {f}")
    except FileNotFoundError as e:
        print(f"[ERROR] {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
