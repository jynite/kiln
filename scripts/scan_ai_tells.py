#!/usr/bin/env python3
"""
Script: scan_ai_tells.py
Purpose: PostToolUse hook that scans Kiln prose for AI tells after every Write/Edit
Kiln Plugin

Runs on every markdown file Kiln writes inside a project's draft/, manuscript/,
planning/ or outline/ folders. It counts the habits listed in rules/no-ai-tells.md
and, when they cluster, hands the findings back to Claude as additionalContext so
the passage gets fixed in the same turn.

A single hit is never reported: people write "quietly" too. Findings only appear
when different tells pile up, which is the signal that the prose is on autopilot.

Can also be run by hand: python scan_ai_tells.py <file.md>
"""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cross_platform import hook_edits

if sys.version_info < (3, 8):
    print("Error: Python 3.8+ required", file=sys.stderr)
    sys.exit(1)

PROSE_DIRS = ("draft", "manuscript", "planning", "outline")

STOCK_WORDS = [
    "tapestry", "testament", "intricate", "palpable", "visceral", "unspoken",
    "delve", "delved", "myriad", "ethereal", "symphony", "kaleidoscope", "beacon",
    "ministrations", "pivotal", "crucial", "vibrant", "profound", "meticulous",
    "multifaceted", "interplay", "indelible", "resolute", "unwavering",
    "ozone", "petrichor", "gossamer",
]
STOCK_PHRASES = [
    r"a dance of", r"the weight of (?:it|his|her|their|the)", r"breath (?:s?he|they|i) didn'?t know",
    r"(?:jaw|jaws) (?:tightened|clenched)", r"eyes darkened", r"something shifted",
    r"(?:smile|grin) that didn'?t reach", r"let out a breath", r"a beat passed",
    r"the silence (?:was )?deafening", r"hung (?:heavy )?in the air", r"at its core",
    r"in that moment", r"little did (?:s?he|they|i) know", r"what (?:s?he|they) didn'?t know",
    r"here'?s the thing", r"every fiber of", r"sent shivers down",
    r"barely above a whisper", r"despite (?:her|him|them|my)self", r"watched as",
    r"a sense of \w+", r"a (?:mix|mixture|blend) of \w+ and \w+",
    r"\bno \w+, no \w+",
]
# One pass each over the text instead of one pass per entry. Matched against lowercased text.
STOCK_WORD_RE = re.compile(r"\b(?:%s)\b" % "|".join(STOCK_WORDS))
STOCK_PHRASE_RE = re.compile("|".join("(?:%s)" % p for p in STOCK_PHRASES))
NOT_X_BUT_Y = re.compile(
    r"\b(?:it|this|that)\s+(?:wasn'?t|was not|isn'?t|is not)\s+[^.!?]{1,40}[.!?]\s+"
    r"(?:it|this|that)\s+(?:was|is)\b",
    re.IGNORECASE,
)
ING_TAIL = re.compile(r",\s+(?:signaling|signalling|suggesting|indicating|highlighting|underscoring|showcasing|reflecting|symbolizing)\b", re.IGNORECASE)
# Assistant notes left in the file. Anchored to the start of a line of narration so
# "Certainly, my lord," in dialogue or "served as an aide" never match.
CHATBOT = re.compile(
    r"^\s*(?:here(?:'s| is) the (?:revised|updated|rewritten)\b|i hope this (?:captures|helps|works)\b|"
    r"let me know if you\b|as an ai\b|certainly[,!]\s*here|feel free to (?:adjust|tweak|edit)\b)",
    re.IGNORECASE | re.MULTILINE,
)
RULES_FILE = Path(__file__).resolve().parent.parent / "rules" / "no-ai-tells.md"
DIALOGUE = re.compile(r"[\"“][^\"”]*[\"”]")


def in_kiln_prose_dir(path: Path):
    """Return the prose folder name ('draft', 'planning', ...) if path is prose in a Kiln project."""
    parts = [p.lower() for p in path.parts]
    if ".kiln" in parts or path.suffix.lower() != ".md":
        return None
    folder = next((name for name in PROSE_DIRS if name in parts), None)
    if folder is None:
        return None
    # Only inside a real Kiln project: a bare planning/ folder is too common to count.
    for parent in path.parents:
        if (parent / ".kiln").is_dir() or (parent / "story-bible.json").is_file():
            return folder
    return None


def narration_only(text: str) -> str:
    """Drop dialogue: characters may talk in cliches, narration may not."""
    return DIALOGUE.sub(" ", text)


def scan(text: str, chapter: bool = True) -> dict:
    """Count each tell type. Returns {tell_name: [examples]}.

    chapter=False for planning and outline notes, where dashes in lists are normal.
    """
    body = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    narration = narration_only(body)
    lower = narration.lower()
    words = max(len(narration.split()), 1)
    found = {}

    def add(name, example):
        found.setdefault(name, []).append(example.strip()[:80])

    for m in STOCK_WORD_RE.finditer(lower):
        add("stock word", m.group(0))
    for m in STOCK_PHRASE_RE.finditer(lower):
        add("stock phrase", m.group(0))
    for m in NOT_X_BUT_Y.finditer(narration):
        add("not X, but Y", m.group(0))
    for m in ING_TAIL.finditer(narration):
        add("explaining -ing tail", m.group(0))
    for m in CHATBOT.finditer(narration):
        add("chatbot residue", m.group(0))

    dashes = narration.count("\u2014") + narration.count(" -- ")
    if chapter and dashes * 1000 / words > 8:
        add("dash overuse", f"{dashes} dashes in {words} words")

    return found


def should_report(found: dict, words: int) -> bool:
    """Decide whether the findings are worth interrupting the writer for."""
    if "chatbot residue" in found:  # never belongs on the page, one is enough
        return True
    hits = sum(len(v) for v in found.values())
    # A cluster: at least two different tells, dense enough that a reader would notice.
    return len(found) >= 2 and hits * 1000 / max(words, 1) >= 3


def format_report(path: Path, found: dict) -> str:
    lines = [f"[Kiln] AI tells in {path.name}. Fix them now, following {RULES_FILE} "
             "(the style profile and story facts win over this list):"]
    for name, examples in sorted(found.items(), key=lambda kv: -len(kv[1])):
        sample = "; ".join(dict.fromkeys(examples))[:200]
        lines.append(f"- {name} x{len(examples)}: {sample}")
    return "\n".join(lines)


def main():
    if len(sys.argv) > 1:  # manual run
        path = Path(sys.argv[1])
        text = path.read_text(encoding="utf-8")
        found = scan(text)
        print(format_report(path, found) if found else "No tells found.")
        return

    try:
        data = json.loads(sys.stdin.read())
    except json.JSONDecodeError:
        return
    # Write/Edit (Claude Code) or apply_patch (Codex): first prose file touched
    path = next((Path(p) for p, _ in hook_edits(data) if in_kiln_prose_dir(Path(p))), None)
    if path is None or not path.is_file():
        return
    folder = in_kiln_prose_dir(path)

    text = path.read_text(encoding="utf-8", errors="replace")
    found = scan(text, chapter=folder in ("draft", "manuscript"))
    if not should_report(found, len(text.split())):
        return
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": format_report(path, found),
        }
    }))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass  # a scanner bug must never block writing
    sys.exit(0)
