---
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
argument-hint: '[premise text] | "continue"'
description: Start planning a novel using the Kiln Structure. Provide a premise/synopsis to begin, or use "continue" to resume an in-progress planning session.
---

# /kiln-plan

Start or continue planning a novel using the Kiln Structure.

## Execution Instructions

**IMPORTANT:** When this command is invoked, you MUST:

1. **Invoke the `kiln:kiln-planner` skill** using the Skill tool
2. The skill will guide you through the complete planning workflow
3. Follow the skill's questioning protocol: ask what the author already knows, fill the rest, ask only where it matters

## Usage

- `/kiln:kiln-plan [your premise]` - Start new planning with a premise
- `/kiln:kiln-plan continue` - Resume existing planning session

## What This Does

1. Activates the kiln-planner skill (you must follow its instructions)
2. Asks the scene you see most clearly, the ending you want, and two books for taste, then fills about 90 planning variables, asking you only where it matters (or ask me everything, if you prefer)
3. Generates 7 comprehensive planning documents:
   - Kiln Thesis (philosophical core)
   - Strand Maps (3 separate arc maps)
   - Firing Point Blueprints (5 convergence crises)
   - Shadow Profile (antagonist design)
   - Cast Bible (character relationships)
   - Mercy Ledger (mercy/payoff tracking)
   - World Bible (world-building)
4. Saves state for resumable sessions

## Prerequisites

None - this is the first step in the Kiln workflow.

## Example

```
/kiln:kiln-plan A young blacksmith discovers she can forge weapons that steal the memories of those they cut. When her village is destroyed by a memory-hunting cult, she must master her forbidden gift to save the last people who remember the old ways.
```

## What Happens Next

After planning completes, you can:
- `/kiln:kiln-outline` - Create chapter outlines from your planning documents
- Review and adjust any planning document
- Add more detail to specific elements
