# fleet-kit: working notes

A kit for setting up fleets of Claude Code cloud chats. Read README.md, then docs/design.md.

- **The kit is public and for any project.** No project's name, paths, branches, ids, numbers or quotes, in files, commit messages or branch names; no assumption about a language, a test tool, a platform, or that there are tests at all. What's particular is a setup answer in `templates/fleet.md`; what not every fleet needs is a module in `modules.md`.
- Before every push: `bin/render --check`, and, if you come from a private project, `FLEET_PRIVATE_WORDS=<your list, outside the kit> bin/check-private`.
- Text in braces (`{watcher}`, `{!watcher:words}`) belongs to a module: `modules.md`, "How it works".
- Answers first, short plain sentences, tables over prose.
- Role files (`roles/`) are instructions to other chats: keep them short, concrete and consistent with `roles/_rules.md` (every chat reads it) and `roles/_front.md` (every chat but the workers). **Every chat rereads them, so size is cost:** a new rule goes where only those who need it read it, and takes out what it replaces. A change to a role's duties changes `templates/roster.md`'s writer table and README's chat table too; a new template that isn't seeded under its own name goes in `bin/render`'s `PLACES`; a module's own files go in its row of `modules.md`.
- The hook prints `roles/_front.md`'s section whose heading starts "Front-end chats" and the first 5 lines of `mode.md`: keep that heading, and the hard rule in those lines.
- What's the owner's choice for one project belongs in `templates/fleet.md` or `skills/fleet-setup/questions.md`, not in a role.
- `bin/job` (Python, standard library only) reads the first lines and heads named in `roles/_rules.md` and the templates: a form changed there changes in the script and in `test/job_test.py` too. After any change: `python3 test/job_test.py`.
- `bin/fleet-state` and `hooks/` are bash: run `bash -n` and the tests in docs/findings.md's "Tested" (a bare repo in a temp dir) after any change.
- Claude Code facts change monthly: check the docs (code.claude.com/docs) before relying on a feature, and note what was checked and when.
