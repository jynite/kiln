# Contributing to Kiln

Bug reports, fixes and ideas are all welcome. Kiln is a one-person project, so replies can take a few days.

## Reporting a bug

Open an [issue](https://github.com/jynite/kiln/issues) and include:

- what you ran and what happened
- what you expected instead
- your Claude Code version, Python version (`python --version`), OS and the Kiln version from the `VERSION` file
- any error output

Check the [troubleshooting table](README.md#troubleshooting) first. It covers the common ones.

## Suggesting a feature

Open an issue that describes the problem you're running into, not only the fix you have in mind. Bigger features should start as an issue before any code, so we can agree on the shape first.

## Making changes

1. Fork the repo and clone your fork.
2. Make a branch: `git checkout -b fix/short-name` or `feat/short-name`.
3. Install your copy as a local plugin to try it out. In Claude Code:
   ```
   /plugin marketplace add ./
   /plugin install kiln@kiln
   ```
4. Run the invariant tests. They check that manifests, hooks, references, versions and planner keys all agree, and that the AI-tell scanner behaves:
   ```
   python -m unittest discover -s tests -v
   ```
5. Run the scripts you touched. At minimum:
   ```
   python scripts/detect_project.py
   python scripts/status_reporter.py
   ```
6. Open a pull request against `main` that says what changed and why.

### Where things live

```
.claude-plugin/   plugin and marketplace manifests
agents/           the six review agents
commands/         slash commands
skills/           kiln-planner, kiln-outliner, kiln-writer, kiln-editor
rules/            rules loaded into writing sessions
hooks/            hook configuration
scripts/          Python helpers the hooks and skills call
tests/            invariant tests (stdlib unittest, no installs)
```

### Code style

- Python has to run on 3.8 and on both Windows and macOS/Linux. Use `pathlib` for paths.
- Always pass `encoding="utf-8"` when opening a text file. Without it, Windows on Python before 3.15 uses cp1252 and crashes on emoji or non-Latin names.
- Follow PEP 8. Give functions a short docstring.
- Catch specific exceptions, not bare `except`.
- In markdown, give every code block a language and use relative links.

### Commit messages

Use [Conventional Commits](https://www.conventionalcommits.org/): `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`.

## Conduct

Be decent. The short version is in [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Security issues

Don't open a public issue. See [SECURITY.md](SECURITY.md).
