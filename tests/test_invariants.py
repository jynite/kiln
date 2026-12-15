"""
Invariants Kiln must always keep. Run from the repo root:

    python -m unittest discover -s tests -v

Each test reads the rule from the real files (manifests, hooks, scripts),
never from a copy typed into the test.
"""

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import scan_ai_tells  # noqa: E402

# Files that may still name retired terms: history and legal text.
HISTORY = {"CHANGELOG.md", "LICENSE"}
RETIRED = [
    r"crucible", r"forge[ -_]?point", r"ignition", r"dark[ -_]?mirror",
    r"constellation", r"\bapex\b", r"kiln-continue", r"kiln-revise", r"kiln-review\b",
    r"fantasy-writing\.md", r"\bsonny\b", r"forsonny",
]


def text_files():
    for p in ROOT.rglob("*"):
        if ".git" in p.parts or "__pycache__" in p.parts or not p.is_file():
            continue
        if p.suffix in (".md", ".py", ".json", ".sh", ".txt") or p.name == "VERSION":
            yield p


def manifests():
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text("utf-8"))
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text("utf-8"))
    return plugin, market["plugins"][0]


class ManifestInvariants(unittest.TestCase):
    def test_every_agent_file_is_registered_in_both_manifests(self):
        on_disk = sorted(f"./agents/{p.name}" for p in (ROOT / "agents").glob("*.md"))
        plugin, market = manifests()
        self.assertEqual(sorted(plugin["agents"]), on_disk)
        self.assertEqual(sorted(market["agents"]), on_disk)

    def test_version_matches_everywhere(self):
        import bump_version  # its MANIFESTS list is the one release bumps use
        version = (ROOT / "VERSION").read_text("utf-8").strip()
        changelog = re.search(r"^## \[([^\]]+)\]", (ROOT / "CHANGELOG.md").read_text("utf-8"), re.M).group(1)
        found = {"CHANGELOG.md": changelog}
        for rel in bump_version.MANIFESTS:
            data = json.loads((ROOT / rel).read_text("utf-8"))
            for entry in data.get("plugins", [data]):
                found[rel] = entry["version"]
        self.assertEqual(len(found), 1 + len(bump_version.MANIFESTS), "a manifest is missing")
        self.assertEqual({k: v for k, v in found.items() if v != version}, {})

    def test_manifest_paths_load(self):
        # Claude Code refuses a skills entry that points at SKILL.md instead of its folder.
        for entry in manifests():
            for key in ("skills", "commands", "agents"):
                for rel in entry.get(key, []):
                    p = ROOT / rel
                    self.assertTrue(p.exists(), rel)
                    if key == "skills":
                        self.assertTrue(p.is_dir() and (p / "SKILL.md").is_file(), rel)

    def test_hosts_share_name_and_skills(self):
        claude, _ = manifests()
        codex = json.loads((ROOT / ".codex-plugin/plugin.json").read_text("utf-8"))
        market = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text("utf-8"))
        self.assertEqual({claude["name"], codex["name"], market["plugins"][0]["name"]}, {"kiln"})
        self.assertTrue((ROOT / codex["skills"] / "kiln-writer" / "SKILL.md").is_file())
        for skill in (ROOT / "skills").iterdir():  # Codex shows each skill with its own UI card
            self.assertTrue((skill / "agents" / "openai.yaml").is_file(), skill.name)

    def test_chat_bundle_is_current(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts/build_prompt_bundle.py"), "--check"],
                           capture_output=True, text=True, timeout=30)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_every_hook_script_exists(self):
        hooks = json.loads((ROOT / "hooks/hooks.json").read_text("utf-8"))["hooks"]
        scripts = []
        for groups in hooks.values():
            for group in groups:
                for h in group["hooks"]:
                    scripts += re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([^\"\s]+)", h["command"])
        self.assertTrue(scripts, "no hook scripts parsed: the parser is broken")
        missing = [s for s in scripts if not (ROOT / s).is_file()]
        self.assertEqual(missing, [])


class ReferenceInvariants(unittest.TestCase):
    def test_every_kiln_reference_resolves(self):
        names = {p.stem for p in (ROOT / "commands").glob("*.md")}
        names |= {p.stem for p in (ROOT / "agents").glob("*.md")}
        names |= {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
        bad = set()
        for p in text_files():
            if p.suffix != ".md":
                continue
            for ref in re.findall(r"\bkiln:([a-z][a-z-]+)", p.read_text("utf-8", errors="replace")):
                if ref not in names:
                    bad.add(f"{p.relative_to(ROOT)}: kiln:{ref}")
        self.assertEqual(sorted(bad), [])

    def test_every_referenced_rule_file_exists(self):
        bad = set()
        for p in text_files():
            for ref in re.findall(r"rules/([a-z-]+\.md)", p.read_text("utf-8", errors="replace")):
                if not (ROOT / "rules" / ref).is_file() and p.name not in HISTORY:
                    bad.add(f"{p.relative_to(ROOT)}: rules/{ref}")
        self.assertEqual(sorted(bad), [])

    def test_stated_agent_count_matches_agents(self):
        count = len(list((ROOT / "agents").glob("*.md")))
        words = {5: "five", 6: "six", 7: "seven"}
        pattern = re.compile(r"\b(\d|five|six|seven) (?:specialized |review )?agents\b|\ball (\d) (?:review )?agents\b", re.I)
        bad = []
        for p in text_files():
            if p.name in HISTORY or p.suffix != ".md":
                continue
            for m in pattern.finditer(p.read_text("utf-8", errors="replace")):
                said = (m.group(1) or m.group(2)).lower()
                if said not in (str(count), words.get(count)):
                    bad.append(f"{p.relative_to(ROOT)}: '{m.group(0)}'")
        self.assertEqual(bad, [])

    def test_retired_names_never_return(self):
        bad = []
        for p in text_files():
            if p.name in HISTORY or p.parent.name == "tests":
                continue
            text = p.read_text("utf-8", errors="replace").lower()
            for term in RETIRED:
                if re.search(term, text):
                    bad.append(f"{p.relative_to(ROOT)}: {term}")
        self.assertEqual(bad, [])


class PlannerStateInvariants(unittest.TestCase):
    def test_firing_point_keys_agree(self):
        init = (ROOT / "skills/kiln-planner/scripts/init_project.py").read_text("utf-8")
        compile_ = (ROOT / "skills/kiln-planner/scripts/compile_documents.py").read_text("utf-8")
        mapping = (ROOT / "skills/kiln-planner/references/question-key-mapping.md").read_text("utf-8")
        created = set(re.findall(r'"((?:fp\d_[a-z]+)|climax)": \{\}', init))
        read = set(re.findall(r'\("((?:fp\d_[a-z]+)|climax)", ', compile_))
        documented = set(re.findall(r"doc5_firing_points\.((?:fp\d_[a-z]+)|climax)\b", mapping))
        self.assertEqual(len(created), 5, "parser found the wrong number of keys")
        self.assertEqual(created, read)
        self.assertEqual(created, documented)


    def test_every_saved_answer_reaches_a_document(self):
        compile_ = (ROOT / "skills/kiln-planner/scripts/compile_documents.py").read_text("utf-8")
        mapping = (ROOT / "skills/kiln-planner/references/question-key-mapping.md").read_text("utf-8")
        read = set(re.findall(r"get_answer\(\w+, '([a-z0-9_]+)'", compile_))
        saved = set(re.findall(r"--answer \S+ ([a-z0-9_]+)", mapping))
        self.assertGreater(len(saved), 50, "parser found too few saved keys")
        self.assertEqual(sorted(saved - read), [], "answers the author gives but no document shows")


    def test_answers_record_who_set_them_and_keep_the_authors_words(self):
        scripts = ROOT / "skills/kiln-planner/scripts"
        with tempfile.TemporaryDirectory() as d:
            def run(*args):
                r = subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, timeout=30)
                self.assertEqual(r.returncode, 0, r.stderr[-300:])
                return r.stdout
            run(scripts / "init_project.py", d, "T", "P")
            save = scripts / "save_state.py"
            run(save, d, "--answer", "doc2_quest_strand", "burden_origin", "How?", "Taken", "From her teacher", "--by", "kiln")
            run(save, d, "--answer", "doc1_kiln_thesis", "theme", "Arguing?", "Other", "Own words", "--words", "you can\u2019t outrun what you owe")
            run(save, d, "--answer", "doc2_quest_strand", "burden_origin", "How?", "Found", "She finds it")  # reopened
            state = json.loads((Path(d) / ".kiln/state/planning-state.json").read_text("utf-8"))
            self.assertEqual(state["answers"]["doc2_quest_strand"]["burden_origin"]["set_by"], "author")
            self.assertEqual(state["progress"]["total_questions_answered"], 2, "reopening counted twice")
            sys.path.insert(0, str(scripts))
            import compile_documents, load_state
            self.assertEqual(compile_documents.get_answer(state["answers"]["doc1_kiln_thesis"], "theme"),
                             "you can\u2019t outrun what you owe")
            run(save, d, "--answer", "doc3_fire_strand", "cost_of_use", "Cost?", "A memory", "One of hers", "--by", "kiln")
            out = load_state.readback(json.loads((Path(d) / ".kiln/state/planning-state.json").read_text("utf-8")))
            self.assertIn("fire.cost_of_use: A memory  (Kiln chose)", out)
            self.assertIn("quest.burden_origin: Found\n", out)
            # The read-back prints author words; a cp1252 console (PYTHONUTF8=0) must not crash on them
            env = dict(__import__("os").environ, PYTHONUTF8="0")
            r = subprocess.run([sys.executable, str(scripts / "load_state.py"), d, "--readback"],
                               capture_output=True, env=env, timeout=30)
            self.assertEqual(r.returncode, 0, r.stderr[-300:])
            self.assertIn("you can\u2019t outrun".encode("utf-8"), r.stdout)


    def test_documents_keep_non_ascii_answers(self):
        # PYTHONUTF8=0 forces the pre-3.15 Windows default (cp1252) that Kiln's 3.8+ users get.
        code = (
            "import sys, tempfile, pathlib; sys.path.insert(0, sys.argv[1]); import compile_documents as c\n"
            "vibe = 'romantasy \\U0001f525, \\u014ctsuki\\u2019s court'\n"
            "st = {'project': {'title': 'T', 'premise': 'P', 'genre': 'g', 'vibe': vibe}, 'answers': {'doc1_kiln_thesis': {}}}\n"
            "p = c.generate_kiln_thesis(st, tempfile.mkdtemp())\n"
            "assert vibe in pathlib.Path(p).read_text('utf-8')\n"
        )
        env = dict(__import__("os").environ, PYTHONUTF8="0")
        r = subprocess.run([sys.executable, "-c", code, str(ROOT / "skills/kiln-planner/scripts")],
                           capture_output=True, text=True, env=env, timeout=30)
        self.assertEqual(r.returncode, 0, r.stderr[-300:])


BUILTIN_OPEN = re.compile(r"(?<![.\w])open\(([^)]*)\)")  # not zf.open / path.open


PATH_TEXT_IO = re.compile(r"\.(?:read_text|write_text)\(")


def unencoded_open(line):
    m = BUILTIN_OPEN.search(line)
    if m and "encoding" not in m.group(1) and not re.search(r"['\"][rwa]b\+?['\"]", m.group(1)):
        return True
    m = PATH_TEXT_IO.search(line)
    rest = line[m.end():] if m else ""  # args can hold nested calls, so check the rest of the line
    return bool(m) and not re.search(r"encoding|['\"]utf-8['\"]", rest)


class EncodingInvariants(unittest.TestCase):
    def test_checker_controls(self):
        self.assertTrue(unencoded_open("with open(p, 'w') as f:"))
        self.assertTrue(unencoded_open('with open(p) as f:'))
        self.assertFalse(unencoded_open("with open(p, 'w', encoding='utf-8') as f:"))
        self.assertFalse(unencoded_open("with open(p, 'rb') as f:"))
        self.assertFalse(unencoded_open("with zf.open(name) as src:"))  # ZipFile.open takes no encoding
        self.assertTrue(unencoded_open("v = path.read_text().strip()"))
        self.assertFalse(unencoded_open('v = path.read_text(encoding="utf-8")'))
        self.assertFalse(unencoded_open('v = path.read_text("utf-8")'))
        self.assertFalse(unencoded_open('p.write_text(json.dumps(d, indent=2) + "x", encoding="utf-8")'))
        self.assertTrue(unencoded_open('p.write_text(json.dumps(d, indent=2) + "x")'))

    def test_every_text_open_names_its_encoding(self):
        # Without encoding=, Windows on Python < 3.15 uses cp1252: emoji and most non-Latin names crash.
        bad = []
        for p in ROOT.rglob("*.py"):
            if ".git" in p.parts or p.parent.name == "tests":
                continue
            for n, line in enumerate(p.read_text("utf-8").splitlines(), 1):
                if unencoded_open(line):
                    bad.append(f"{p.relative_to(ROOT)}:{n}")
        self.assertEqual(bad, [])

    def test_no_encoding_passed_to_zipfile_open(self):
        bad = [f"{p.relative_to(ROOT)}:{n}" for p in ROOT.rglob("*.py") if ".git" not in p.parts
               for n, line in enumerate(p.read_text("utf-8").splitlines(), 1)
               if re.search(r"\bzf\.open\([^)]*encoding", line)]
        self.assertEqual(bad, [])


class ScannerInvariants(unittest.TestCase):
    BAD = (
        "It wasn't fear. It was something older. She let out a breath she didn't know "
        "she was holding, a testament to the intricate tapestry of her grief.\n\n"
        "He closed the door, signaling the end of the conversation.\n"
    )

    def run_hook(self, file_path):
        payload = json.dumps({"tool_name": "Write", "tool_input": {"file_path": str(file_path)}})
        return subprocess.run([sys.executable, str(ROOT / "scripts/scan_ai_tells.py")],
                              input=payload, capture_output=True, text=True, timeout=30)

    def test_cluster_is_reported_through_the_hook(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / ".kiln").mkdir()
            f = Path(d) / "draft" / "chapter-01.md"
            f.parent.mkdir()
            f.write_text(self.BAD, "utf-8")
            r = self.run_hook(f)
        self.assertEqual(r.returncode, 0)
        ctx = json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"]
        self.assertIn("not X, but Y", ctx)
        self.assertIn(str(ROOT / "rules" / "no-ai-tells.md"), ctx)  # a path that exists in any project

    def test_non_prose_paths_stay_silent(self):
        with tempfile.TemporaryDirectory() as outside:  # no Kiln marker: someone else's planning/ folder
            f = Path(outside) / "docs" / "planning" / "x.md"
            f.parent.mkdir(parents=True)
            f.write_text(self.BAD, "utf-8")
            r = self.run_hook(f)
            self.assertEqual((r.returncode, r.stdout), (0, ""), "fired outside a Kiln project")
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / ".kiln").mkdir()
            for rel in ("notes/chapter.md", "draft/chapter.txt", ".kiln/draft/x.md"):
                f = Path(d) / rel
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(self.BAD, "utf-8")
                r = self.run_hook(f)
                self.assertEqual((r.returncode, r.stdout), (0, ""), rel)

    def test_single_hit_is_never_reported(self):
        text = "The bridge was quiet. " * 50 + "It was a testament to old stone."
        self.assertFalse(scan_ai_tells.should_report(scan_ai_tells.scan(text), len(text.split())))

    def test_chatbot_residue_is_always_reported(self):
        text = "Here is the revised scene.\n\n" + "The bridge was quiet. " * 200
        self.assertTrue(scan_ai_tells.should_report(scan_ai_tells.scan(text), len(text.split())))

    def test_first_person_cliches_are_caught(self):
        # Patterns run on lowercased text; a capital "I" in a pattern can never match.
        found = scan_ai_tells.scan("She drew a breath I didn't know I needed. Little did I know.")
        self.assertEqual(len(found.get("stock phrase", [])), 2)

    def test_assistant_phrases_in_story_are_not_residue(self):
        for line in ('"Certainly, my lord," she said.', "He served as an aide.",
                     '"Feel free to sit," he said.', "She let me know if you counted.",
                     '"Read it.\nHere is the revised order," the general said.'):  # quote spans lines
            self.assertNotIn("chatbot residue", scan_ai_tells.scan(line), line)

    def test_example_planning_and_outline_stay_quiet(self):
        for folder in ("planning", "outline"):
            for p in sorted((ROOT / "Example Project" / folder).rglob("*.md")):
                text = p.read_text("utf-8")
                found = scan_ai_tells.scan(text, chapter=False)
                self.assertFalse(scan_ai_tells.should_report(found, len(text.split())), p.name)

    def test_every_skill_links_the_rule(self):
        for skill in (ROOT / "skills").iterdir():
            text = (skill / "SKILL.md").read_text("utf-8")
            for rel in ("../../rules/no-ai-tells.md", "../../AGENTS.md"):  # AGENTS.md: other hosts' map
                self.assertIn(rel, text, skill.name)
                self.assertTrue((skill / rel).resolve().is_file(), rel)

    def test_command_argument_hints_are_valid_yaml_strings(self):
        # Unquoted "[x] | y" is not valid YAML; Codex then skips the command when it migrates it.
        for p in sorted((ROOT / "commands").glob("*.md")):
            hint = re.search(r"^argument-hint:(.*)$", p.read_text("utf-8"), re.M).group(1).strip()
            self.assertTrue(hint == "" or hint[0] in "'\"", p.name)

    def test_dialogue_is_not_judged_as_narration(self):
        found = scan_ai_tells.scan('"It was a testament, a tapestry, a pivotal day," she said.')
        self.assertEqual(found, {})

    def test_example_chapters_stay_quiet(self):
        for p in sorted((ROOT / "Example Project/draft/chapters").glob("*.md")):
            text = p.read_text("utf-8")
            self.assertFalse(scan_ai_tells.should_report(scan_ai_tells.scan(text), len(text.split())), p.name)

    def test_codex_patch_reaches_every_edit_hook(self):
        # Codex fires Write|Edit hooks for apply_patch, with the patch in tool_input.command
        # and paths relative to cwd. Every edit hook must find the file from that payload.
        from cross_platform import hook_edits
        patch = "*** Begin Patch\n*** Add File: draft/chapter-01.md\n+" + self.BAD.replace("\n", "\n+") + "\n*** End Patch"
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / ".kiln").mkdir()
            f = Path(d) / "draft" / "chapter-01.md"
            f.parent.mkdir()
            f.write_text(self.BAD, "utf-8")
            payload = {"tool_name": "apply_patch", "cwd": d, "tool_input": {"command": patch}}
            self.assertEqual([Path(p) for p, _ in hook_edits(payload)], [f])
            r = subprocess.run([sys.executable, str(ROOT / "scripts/scan_ai_tells.py")],
                               input=json.dumps(payload), capture_output=True, text=True, timeout=30)
        self.assertIn("not X, but Y", json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"])
        hooks = (ROOT / "hooks/hooks.json").read_text("utf-8")
        for script in ("validate_before_write", "backup_on_change", "extract_invented_markers", "scan_ai_tells"):
            self.assertIn(script, hooks)
            self.assertIn("hook_edits(", (ROOT / "scripts" / f"{script}.py").read_text("utf-8"), script)

    def test_codex_patch_backs_up_every_file_and_records_markers(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / ".kiln").mkdir()
            (d / "notes.md").write_text("y", "utf-8")
            ch = d / "draft" / "chapter-01.md"
            ch.parent.mkdir()
            ch.write_text("She crossed the bridge. [INVENTED: the bridge toll]", "utf-8")
            (d / "story-bible.json").write_text("{}", "utf-8")
            patch = ("*** Begin Patch\n*** Update File: notes.md\n@@\n-x\n+y\n"
                     "*** Add File: draft/chapter-01.md\n+She crossed the bridge.\n*** End Patch")
            payload = json.dumps({"tool_name": "apply_patch", "cwd": str(d), "tool_input": {"command": patch}})
            env = dict(__import__("os").environ, CLAUDE_PLUGIN_ROOT=str(ROOT))
            for script in ("backup_on_change", "extract_invented_markers"):
                r = subprocess.run([sys.executable, str(ROOT / "scripts" / f"{script}.py")], input=payload,
                                   capture_output=True, text=True, timeout=60, cwd=str(d), env=env)
                self.assertEqual(r.returncode, 0, r.stderr)
            backed_up = sorted(p.name.split("-")[-1] for p in (d / ".kiln/backups/incremental").iterdir())
            self.assertEqual(len(backed_up), 2, "a patch must back up every file it touched")
            self.assertIn("the bridge toll", (d / "story-bible.json").read_text("utf-8"))

    def test_garbage_input_never_blocks(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts/scan_ai_tells.py")],
                           input="not json", capture_output=True, text=True, timeout=30)
        self.assertEqual((r.returncode, r.stdout), (0, ""))


class StyleLearningInvariants(unittest.TestCase):
    KILN = "Suddenly the door opened. She walked slowly into the cold room and sat down."
    AUTHOR = "The door opened. She walked into the cold room and sat."

    def hook(self, script, d, f, text):
        payload = json.dumps({"tool_name": "Write", "cwd": str(d),
                              "tool_input": {"file_path": str(f), "content": text}})
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / f"{script}.py")], input=payload,
                           capture_output=True, text=True, timeout=60, cwd=str(d))
        self.assertEqual(r.returncode, 0, r.stderr)
        return r

    def kiln_writes(self, d, f, text):
        # What the host does around one Write: PreToolUse, the write, PostToolUse.
        self.hook("validate_before_write", d, f, text)
        f.write_text(text, "utf-8")
        self.hook("backup_on_change", d, f, text)

    def edits(self, d):
        log = d / ".kiln/style/edits.jsonl"
        return [json.loads(l) for l in log.read_text("utf-8").splitlines()] if log.exists() else []

    def test_author_edits_are_learned_and_kiln_edits_are_not(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / ".kiln").mkdir()
            f = d / "draft" / "chapter-01.md"
            f.parent.mkdir()
            self.kiln_writes(d, f, self.KILN)
            self.kiln_writes(d, f, self.KILN + " Kiln revised this.")
            self.assertEqual(self.edits(d), [], "Kiln's own rewrite is not the author's style")

            f.write_text(self.AUTHOR, "utf-8")  # the author edits in their own editor
            self.kiln_writes(d, f, self.AUTHOR + " Next scene.")
            logged = self.edits(d)
            self.assertEqual(len(logged), 1, "the edit must be logged before Kiln writes over it")
            self.assertEqual(logged[0]["file"], "draft/chapter-01.md")
            self.assertIn("suddenly", logged[0]["cut"])
            self.assertIn("slowly", logged[0]["cut"])

            self.kiln_writes(d, f, self.AUTHOR + " Next scene, again.")
            self.assertEqual(len(self.edits(d)), 1, "an edit is counted once")

    def test_session_start_picks_up_edits_made_between_sessions(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / ".kiln").mkdir()
            f = d / "draft" / "chapter-01.md"
            f.parent.mkdir()
            self.kiln_writes(d, f, self.KILN)
            f.write_text(self.AUTHOR, "utf-8")
            r = subprocess.run([sys.executable, str(ROOT / "scripts/load_project_context.py")], input="{}",
                               capture_output=True, text=True, timeout=60, cwd=str(d))
            self.assertIn("Author edited or wrote 1 scene", json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"])
            self.assertEqual(len(self.edits(d)), 1)

    def test_non_draft_files_are_not_learned_from(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / ".kiln").mkdir()
            f = d / "planning" / "cast.md"
            f.parent.mkdir()
            self.kiln_writes(d, f, self.KILN)
            self.assertFalse((d / ".kiln/style/kiln-versions").exists())

    def session_start(self, d):
        r = subprocess.run([sys.executable, str(ROOT / "scripts/load_project_context.py")], input="{}",
                           capture_output=True, text=True, timeout=60, cwd=str(d))
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"]

    def test_scenes_the_author_wrote_from_scratch_are_learned(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / ".kiln").mkdir()
            old = d / "draft" / "chapter-01.md"
            old.parent.mkdir()
            old.write_text(self.KILN, "utf-8")  # written by Kiln before learning existed
            self.session_start(d)
            self.assertEqual(self.edits(d), [], "chapters from before learning are not the author's")

            mine = d / "draft" / "chapter-02.md"
            mine.write_text('"Go," she said. ' + self.AUTHOR, "utf-8")  # the author writes a scene
            self.assertIn("wrote 1 scene", self.session_start(d))
            [e] = self.edits(d)
            self.assertEqual((e["kind"], e["file"]), ("authored", "draft/chapter-02.md"))
            self.assertGreater(e["dialogue_share"], 0)

            # Kiln about to write over a scene the author just wrote: learned first.
            third = d / "draft" / "chapter-03.md"
            third.write_text(self.AUTHOR, "utf-8")
            self.kiln_writes(d, third, self.KILN)
            self.assertEqual([e["file"] for e in self.edits(d)][-1], "draft/chapter-03.md")

            from style_learning import summary
            self.assertEqual([a["file"] for a in summary(d)["authored"]],
                             ["draft/chapter-02.md", "draft/chapter-03.md"])

    def test_outlines_are_not_learned_from(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / ".kiln").mkdir()
            f = d / "outline" / "chapters" / "chapter-01.md"
            f.parent.mkdir(parents=True)
            self.kiln_writes(d, f, self.KILN)
            self.session_start(d)
            f.write_text(self.AUTHOR, "utf-8")
            self.session_start(d)
            self.assertEqual(self.edits(d), [])

    def test_chat_requests_are_learned(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / ".kiln").mkdir()
            for _ in range(2):
                r = subprocess.run([sys.executable, str(ROOT / "scripts/style_learning.py"), "note", "fewer adverbs"],
                                   capture_output=True, text=True, timeout=30, cwd=str(d))
                self.assertEqual(r.returncode, 0, r.stderr)
            from style_learning import summary
            self.assertEqual(summary(d)["asked"], [{"request": "fewer adverbs", "times": 2}])

    def test_only_repeated_edits_become_patterns(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / ".kiln").mkdir()
            (d / "draft").mkdir()
            for n in (1, 2):
                f = d / "draft" / f"chapter-0{n}.md"
                self.kiln_writes(d, f, self.KILN)
                f.write_text(self.AUTHOR if n == 1 else self.KILN.replace("Suddenly the", "The"), "utf-8")
            self.session_start(d)
            from style_learning import summary
            cut = {p["edit"]: p["scenes"] for p in summary(d)["patterns"]["cut"]}
            self.assertEqual(cut.get("suddenly"), 2, "cut in two scenes is a habit")
            self.assertNotIn("slowly", cut, "cut in one scene is a fix")

    def test_scenes_saved_by_kiln_scripts_are_not_the_authors(self):
        # save_draft.py writes through Bash, so no Write hook fires. It must still record Kiln's version.
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / ".kiln/state").mkdir(parents=True)
            (d / ".kiln/state/draft-state.json").write_text("{}", "utf-8")
            (d / "story-bible.json").write_text("{}", "utf-8")
            (d / "draft/chapters").mkdir(parents=True)
            self.session_start(d)  # baseline taken before Kiln writes anything
            scene = d / "scene.txt"
            scene.write_text(self.KILN, "utf-8")
            r = subprocess.run([sys.executable, str(ROOT / "skills/kiln-writer/scripts/save_draft.py"), str(d),
                                "--scene", "1", "1", str(scene)], capture_output=True, text=True, timeout=60)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.session_start(d)
            self.assertEqual(self.edits(d), [], "a scene Kiln saved is not one the author wrote")
            ch = d / "draft/chapters/ch01.md"
            ch.write_text(ch.read_text("utf-8").replace("Suddenly the", "The"), "utf-8")
            self.session_start(d)
            self.assertEqual([e["kind"] for e in self.edits(d)], ["edit"])

    def test_restores_record_kiln_versions(self):
        for script in ("restore_backup", "restore_project"):
            src = (ROOT / "scripts" / f"{script}.py").read_text("utf-8")
            self.assertRegex(src, r"shutil\.copy2\([^)]*\)\n\s+remember\(", script)

    def test_markers_and_whitespace_are_not_style(self):
        from style_learning import compare
        self.assertIsNone(compare("She ran.  [INVENTED: the toll] He hid.", "She ran. He hid."))
        self.assertIsNone(compare(self.KILN, self.KILN.replace(" ", "  ")))
        self.assertIsNone(compare("---\ntitle: one\n---\n" + self.KILN, "---\ntitle: two\n---\n" + self.KILN))

    def test_compare_finds_swaps_and_sentence_length(self):
        from style_learning import compare
        self.assertIsNone(compare(self.KILN, self.KILN))
        e = compare("He exclaimed loudly. It was big.", "He said. It was big.")
        self.assertIn(["exclaimed loudly", "said"], e["swapped"])
        self.assertLess(e["sentence_words"][1], e["sentence_words"][0])


if __name__ == "__main__":
    unittest.main()
