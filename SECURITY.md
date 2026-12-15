# Security

## Reporting a problem

If you find a security issue in Kiln, report it through GitHub's private vulnerability reporting on this repo instead of opening a public issue. Include what you found, how to reproduce it, and what it could affect.

## What counts

Kiln's own code: the commands, skills, agents, hooks and Python scripts.

## Using Kiln safely

- Kiln's hooks run Python scripts on your machine. Read `hooks/hooks.json` if you want to know exactly what runs and when.
- Kiln makes automatic backups, but keep your own copy of your manuscript too.
- `.kiln/state/` holds your project's working data. Don't commit it anywhere public if your story is private.
