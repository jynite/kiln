#!/usr/bin/env python3
"""
Learn the author's style: their edits to Kiln's drafts, scenes they write, and what they ask for.

Three kinds of evidence go to .kiln/style/edits.jsonl:
- "edit": the author changed a scene Kiln wrote. Kiln keeps a copy of each
  draft file as it last wrote it; the difference from the file on disk is the
  author's edit.
- "authored": a scene the author wrote from scratch, with no Kiln version.
- "asked": something the author asked Kiln to change in chat (`note`).
`summary` reports what repeats so the writer can propose it to the author. Nothing here changes the style profile: the
author approves every learned rule (see skills/kiln-writer/references/style-capture.md).

Usage:
    python style_learning.py snapshot <file>   # after Kiln writes a draft file
    python style_learning.py harvest [<file>]  # log author edits (all files if none given)
    python style_learning.py note "<request>" [<file>]  # the author asked for a change in chat
    python style_learning.py summary           # repeated patterns, as JSON
"""

import json
import os
import re
import shutil
import sys
from collections import defaultdict
from difflib import SequenceMatcher
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).parent))
from cross_platform import find_kiln_project, get_iso_timestamp  # noqa: E402
from draft_utils import is_draft_file  # noqa: E402

STYLE_DIR = Path(".kiln") / "style"
MAX_PHRASE_WORDS = 6


def _style_dir(root: Path) -> Path:
    return root / STYLE_DIR


def _copy_path(root: Path, file_path: Path) -> Optional[Path]:
    try:
        rel = file_path.resolve().relative_to(root.resolve())
    except ValueError:
        return None
    return _style_dir(root) / "kiln-versions" / rel


def is_prose(path: str) -> bool:
    """Draft prose the author could have written or edited; not outlines or planning."""
    parts = {p.lower() for p in Path(path).parts}
    if Path(path).name.lower() in {"claude.md", "agents.md", "readme.md"}:
        return False
    return is_draft_file(str(path)) and not parts & {"outline", "outlines", "planning", ".kiln"}


def remember(path) -> None:
    """Call after any Kiln script writes prose, so only the author's later changes are learned."""
    try:
        if is_prose(str(path)):
            snapshot(Path(path))
    except OSError:
        pass


def _log(root: Path, entry: Dict) -> None:
    log = _style_dir(root) / "edits.jsonl"
    log.parent.mkdir(parents=True, exist_ok=True)
    with open(log, "a", encoding="utf-8") as f:
        f.write(json.dumps({"when": get_iso_timestamp(), **entry}, ensure_ascii=False) + "\n")


def _rel(root: Path, file_path: Path) -> str:
    return file_path.resolve().relative_to(root.resolve()).as_posix()


def _stats(text: str) -> Dict:
    words = re.findall(r"[\w'’-]+", text)
    quoted = sum(len(re.findall(r"[\w'’-]+", q)) for q in re.findall(r'["“]([^"”]*)["”]', text))
    return {"words": len(words), "sentence_words": _avg_sentence_words(text),
            "dialogue_share": round(quoted / len(words), 2) if words else 0.0}


def _clean(text: str) -> str:
    """Drop frontmatter and Kiln's [INVENTED: ...] markers: removing those is review, not style."""
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            text = text[end + 4:]
    return re.sub(r"\[INVENTED:[^\]]*\]", "", text)


def _words(text: str) -> List[str]:
    return re.findall(r"[\w'’-]+|[.!?]", text.lower())


def _avg_sentence_words(text: str) -> float:
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    return round(len(re.findall(r"[\w'’-]+", text)) / len(sentences), 1) if sentences else 0.0


def compare(kiln_text: str, author_text: str) -> Optional[Dict]:
    """What the author cut, added and swapped. None when nothing changed."""
    kiln_text, author_text = _clean(kiln_text), _clean(author_text)
    if kiln_text == author_text:
        return None
    a, b = _words(kiln_text), _words(author_text)
    cut, added, swapped = [], [], []
    for op, i1, i2, j1, j2 in SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        old = " ".join(w for w in a[i1:i2] if w not in ".!?")
        new = " ".join(w for w in b[j1:j2] if w not in ".!?")
        if op == "delete" and 0 < i2 - i1 <= MAX_PHRASE_WORDS and old:
            cut.append(old)
        elif op == "insert" and 0 < j2 - j1 <= MAX_PHRASE_WORDS and new:
            added.append(new)
        elif op == "replace" and i2 - i1 <= MAX_PHRASE_WORDS and j2 - j1 <= MAX_PHRASE_WORDS:
            if old and new:
                swapped.append([old, new])
            elif old:
                cut.append(old)
            elif new:
                added.append(new)
    lengths = [_avg_sentence_words(kiln_text), _avg_sentence_words(author_text)]
    if not (cut or added or swapped) and lengths[0] == lengths[1]:
        return None  # whitespace, punctuation or a rewrite too large to read as a pattern
    return {
        "cut": cut,
        "added": added,
        "swapped": swapped,
        "sentence_words": lengths,
        "words": [len(re.findall(r"[\w'’-]+", kiln_text)), len(re.findall(r"[\w'’-]+", author_text))],
    }


def snapshot(file_path: Path, root: Optional[Path] = None) -> bool:
    """Remember the file as Kiln just wrote it."""
    root = root or find_kiln_project(file_path.parent)
    copy = _copy_path(root, file_path) if root else None
    if not copy or not file_path.is_file():
        return False
    copy.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(file_path, copy)
    return True


def harvest(file_path: Path, root: Optional[Path] = None) -> Optional[Dict]:
    """Log the author's edits to one file since Kiln last wrote it."""
    root = root or find_kiln_project(file_path.parent)
    copy = _copy_path(root, file_path) if root else None
    if not copy or not file_path.is_file() or not is_prose(str(file_path)):
        return None
    author_text = file_path.read_text(encoding="utf-8", errors="replace")
    if not copy.is_file():
        # No Kiln version: the author wrote this scene, unless it predates learning (no baseline yet).
        if not author_text.strip() or not (_style_dir(root) / "baseline").exists():
            snapshot(file_path, root)
            return None
        entry = {"kind": "authored", "file": _rel(root, file_path), **_stats(author_text)}
    else:
        edit = compare(copy.read_text(encoding="utf-8", errors="replace"), author_text)
        if edit is None:
            return None
        entry = {"kind": "edit", "file": _rel(root, file_path), **edit}
    _log(root, entry)
    # Each piece of evidence is counted once.
    snapshot(file_path, root)
    return entry


def _prose_files(root: Path) -> List[Path]:
    found = []
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if not d.startswith(".")
                   and d.lower() not in {"outline", "outlines", "planning", "node_modules"}]
        for name in files:
            p = Path(folder) / name
            if name.endswith(".md") and is_prose(str(p.relative_to(root))):
                found.append(p)
    return sorted(found)


def harvest_all(root: Path) -> List[Dict]:
    """Log every edited or author-written scene. The first run only takes a baseline,
    so scenes Kiln wrote before learning existed are not mistaken for the author's."""
    found = [e for e in (harvest(f, root) for f in _prose_files(root)) if e]
    baseline = _style_dir(root) / "baseline"
    if not baseline.exists():
        baseline.parent.mkdir(parents=True, exist_ok=True)
        baseline.write_text(get_iso_timestamp(), encoding="utf-8")
    return found


def note(root: Path, request: str, file_path: Optional[Path] = None) -> Dict:
    """Log a change the author asked for in chat ("cut the adverbs", "less purple")."""
    entry = {"kind": "asked", "request": request.strip()}
    if file_path:
        try:
            entry["file"] = _rel(root, file_path)
        except ValueError:
            pass
    _log(root, entry)
    return entry


def is_pattern(files: int, times: int) -> bool:
    """Whether an edit seen `times` times across `files` scenes says something about the author's style."""
    # One scene is a fix; the same change in a second scene is a habit.
    return files >= 2


def summary(root: Path) -> Dict:
    """Edits that repeat across scenes, for the writer to propose to the author."""
    log = _style_dir(root) / "edits.jsonl"
    edits = []
    if log.is_file():
        for line in log.read_text(encoding="utf-8").splitlines():
            try:
                edits.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    seen = {"cut": defaultdict(list), "added": defaultdict(list), "swapped": defaultdict(list)}
    authored = [e for e in edits if e.get("kind") == "authored"]
    asked = defaultdict(int)
    for e in edits:
        if e.get("kind") == "asked":
            asked[e["request"]] += 1
            continue
        for kind in seen:
            for item in e.get(kind, []):
                key = " -> ".join(item) if kind == "swapped" else item
                seen[kind][key].append(e.get("file"))
    patterns = {
        kind: sorted(
            ({"edit": k, "times": len(v), "scenes": len(set(v))}
             for k, v in items.items() if is_pattern(len(set(v)), len(v))),
            key=lambda p: (-p["scenes"], -p["times"]))
        for kind, items in seen.items()
    }
    shifts = [e["sentence_words"] for e in edits
              if e.get("kind", "edit") == "edit" and e.get("sentence_words") and e["sentence_words"][0]]
    return {
        "edits_logged": sum(1 for e in edits if e.get("kind", "edit") == "edit"),
        "scenes_edited": len({e.get("file") for e in edits if e.get("kind", "edit") == "edit"}),
        "patterns": patterns,
        # Asked for in chat: the author said it outright, so every request counts.
        "asked": [{"request": r, "times": n} for r, n in sorted(asked.items(), key=lambda x: -x[1])],
        # Written by the author from scratch: read these files as samples of their voice.
        "authored": [{k: e[k] for k in ("file", "words", "sentence_words", "dialogue_share")} for e in authored],
        "sentence_words": {
            "kiln": round(sum(s[0] for s in shifts) / len(shifts), 1) if shifts else None,
            "author": round(sum(s[1] for s in shifts) / len(shifts), 1) if shifts else None,
        },
    }


def main(argv: List[str]) -> int:
    if not argv or argv[0] not in ("snapshot", "harvest", "note", "summary"):
        print(__doc__.strip(), file=sys.stderr)
        return 1
    cmd = argv[0]
    if cmd == "note":
        if len(argv) < 2 or not argv[1].strip():
            print("note needs the author's request.", file=sys.stderr)
            return 1
        f = Path(argv[2]) if len(argv) > 2 else None
        root = find_kiln_project(f.parent if f else Path.cwd())
        if not root:
            print("No Kiln project found.", file=sys.stderr)
            return 1
        print(json.dumps(note(root, argv[1], f), ensure_ascii=False))
        return 0
    target = Path(argv[1]) if len(argv) > 1 else None
    root = find_kiln_project(target.parent if target else Path.cwd())
    if not root:
        print("No Kiln project found.", file=sys.stderr)
        return 1
    if cmd == "snapshot":
        if not target:
            print("snapshot needs a file.", file=sys.stderr)
            return 1
        return 0 if snapshot(target, root) else 1
    if cmd == "harvest":
        found = [harvest(target, root)] if target else harvest_all(root)
        print(json.dumps([e for e in found if e], indent=2, ensure_ascii=False))
        return 0
    print(json.dumps(summary(root), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
