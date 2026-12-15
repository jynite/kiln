#!/usr/bin/env python3
"""
Load and display state for a Kiln Planner project.

Usage:
    python load_state.py <project_path>

Displays current progress and can be used to resume interrupted sessions.
"""

import json
import os
import sys
from datetime import datetime


DOCUMENT_NAMES = {
    1: "Kiln Thesis",
    2: "Quest Strand Map",
    3: "Fire Strand Map",
    4: "Bonds Strand Map",
    5: "Firing Point Blueprints",
    6: "Shadow Profile",
    7: "Cast Bible",
    8: "Mercy Ledger",
    9: "World Bible"
}

DOCUMENT_QUESTIONS = {
    1: 10,
    2: 7,
    3: 7,
    4: 7,
    5: 20,  # 4 questions × 5 firing points
    6: 9,
    7: 12,
    8: 16,  # 4 questions × 4 mercies
    9: 9
}


def find_state_file(project_path: str) -> str:
    """Find the state file, checking new location first, then legacy."""
    # New location: .kiln/state/planning-state.json
    new_path = os.path.join(project_path, ".kiln", "state", "planning-state.json")
    if os.path.exists(new_path):
        return new_path

    # Legacy location: state.json at root
    legacy_path = os.path.join(project_path, "state.json")
    if os.path.exists(legacy_path):
        return legacy_path

    return None


def load_state(project_path: str) -> dict:
    """Load state from project directory."""
    state_path = find_state_file(project_path)
    if state_path is None:
        raise FileNotFoundError(
            f"No state file found. Checked:\n"
            f"  - {os.path.join(project_path, '.kiln', 'state', 'planning-state.json')}\n"
            f"  - {os.path.join(project_path, 'state.json')}"
        )

    with open(state_path, 'r', encoding="utf-8") as f:
        return json.load(f)


def display_state(state: dict) -> None:
    """Display state in a readable format."""
    project = state["project"]
    progress = state["progress"]
    scope = state["scope"]
    
    print("=" * 60)
    print(f"KILN PROJECT: {project['title']}")
    print("=" * 60)

    print(f"\nPremise:")
    print(f"   {project['premise']}")

    print(f"\nCreated: {project['created'][:10]}")
    print(f"   Updated: {project['last_updated'][:10]}")

    if scope["target_length"]:
        print(f"\nScope:")
        print(f"   Length: {scope['target_length'].title()}")
        print(f"   Complexity: {scope['complexity'].title() if scope['complexity'] else 'Not set'}")
        print(f"   Target Chapters: {scope['chapters']}")

    print(f"\nProgress:")
    
    # Show document completion
    total_docs = 9
    complete = len(progress["documents_complete"])
    print(f"   Documents Complete: {complete}/{total_docs}")
    
    # Progress bar
    bar_length = 30
    filled = int(bar_length * complete / total_docs)
    bar = "#" * filled + "-" * (bar_length - filled)
    print(f"   [{bar}] {complete * 100 // total_docs}%")
    
    # Current position
    current_doc = progress["current_document"]
    
    filled = list(iter_answers(state["answers"]))
    by_kiln = sum(1 for _, obj in filled if isinstance(obj, dict) and obj.get("set_by") == "kiln")
    print(f"   Variables filled: {len(filled)} ({by_kiln} by Kiln)")
    print(f"   Question mode: {project.get('question_mode') or 'infer'}")

    if current_doc <= 9:
        doc_name = DOCUMENT_NAMES.get(current_doc, f"Document {current_doc}")
        print(f"\nCurrent Position:")
        print(f"   Document {current_doc}: {doc_name}")
    else:
        print(f"\n[OK] All documents complete!")

    # Document status
    print(f"\nDocument Status:")
    for doc_num in range(1, 10):
        doc_name = DOCUMENT_NAMES.get(doc_num, f"Document {doc_num}")
        if doc_num in progress["documents_complete"]:
            status = "[x]"
        elif doc_num == current_doc:
            status = "[>]"
        else:
            status = "[ ]"
        print(f"   {status} {doc_num}. {doc_name}")

    print(f"\nTotal Questions Answered: {progress['total_questions_answered']}")
    print("=" * 60)


# Short names for the variables in references/question-sequences.md (quest.burden_origin, ...)
DOC_ALIASES = {
    "doc1_kiln_thesis": "thesis",
    "doc2_quest_strand": "quest",
    "doc3_fire_strand": "fire",
    "doc4_bonds_strand": "bonds",
    "doc5_firing_points": "turns",
    "doc6_shadow": "shadow",
    "doc7_cast_bible": "cast",
    "doc8_mercy_ledger": "mercy",
    "doc9_world_bible": "world",
}


def iter_answers(answers: dict):
    """Yield (variable, answer_obj) for every saved answer, old string answers included."""
    def walk(prefix, node):
        if isinstance(node, str) or (isinstance(node, dict) and "answer" in node):
            yield prefix, node
        elif isinstance(node, dict):
            for key, value in node.items():
                yield from walk(f"{prefix}.{key}", value)
        elif isinstance(node, list):  # added characters: [{"name": ..., key: answer}]
            for char in node:
                name = char.get("name", "character") if isinstance(char, dict) else "character"
                for key, value in (char.items() if isinstance(char, dict) else []):
                    if key != "name":
                        yield from walk(f"{prefix}.{name}.{key}", value)

    for doc, alias in DOC_ALIASES.items():
        yield from walk(alias, answers.get(doc, {}))


def readback(state: dict) -> str:
    """One read-back of everything Kiln believes, author's words first, Kiln's choices marked."""
    lines = []
    project = state["project"]
    for field in ("genre", "vibe", "clearest_scene", "wanted_ending", "loved_book", "avoid_book"):
        if project.get(field):
            lines.append(f"project.{field}: {project[field]}")
    kiln_count = 0
    for variable, obj in iter_answers(state["answers"]):
        if isinstance(obj, str):
            lines.append(f"{variable}: {obj}")
            continue
        text = obj.get("author_words") or obj.get("answer", "")
        if obj.get("set_by") == "kiln":
            kiln_count += 1
            text += "  (Kiln chose)"
        lines.append(f"{variable}: {text}")
    lines.append(f"\n{kiln_count} answers were chosen by Kiln.")
    return "\n".join(lines)


def get_resume_info(state: dict) -> dict:
    """Get information needed to resume the session."""
    progress = state["progress"]
    
    return {
        "document": progress["current_document"],
        "question": progress["current_question"],
        "document_name": DOCUMENT_NAMES.get(progress["current_document"], "Unknown"),
        "documents_complete": progress["documents_complete"],
        "answers": state["answers"]
    }


def main():
    # Author answers can hold any character; a cp1252 Windows console must not crash on them
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) < 2:
        print("Usage: python load_state.py <project_path> [--readback]")
        sys.exit(1)
    
    project_path = sys.argv[1]
    
    try:
        state = load_state(project_path)
        if "--readback" in sys.argv[2:]:
            print(readback(state))
            return
        display_state(state)
        
        # Output resume info
        resume = get_resume_info(state)
        print(f"\nTo Resume:")
        print(f"   Continue from Document {resume['document']}: {resume['document_name']}")
        print("   Start at the first variable with no answer (references/question-sequences.md)")

    except FileNotFoundError as e:
        print(f"[ERROR] {e}")
        print("   Have you initialized this project?")
        print("   Run: python init_project.py <path> <title> <premise>")
        sys.exit(1)


if __name__ == "__main__":
    main()
