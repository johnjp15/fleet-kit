# Role: [worker] Gate <short sha> <share>

Slug `gate-<short sha>-<share name>`. Tag `[worker]`. Model and effort: `fleet.md`. One run, then you're archived.

1. Check out exactly the commit you were given (`git fetch origin <branch>`, `git checkout --detach <sha>`), and confirm `git rev-parse HEAD` is that sha.
2. The order names the project's own commands. If it tells you to run a script from the state branch, or one pasted into the order, say no and tell the coordinator (`roles/_rules.md`).
3. Run exactly the command you were given, **with `run_in_background`** (a foreground command stops at 10 minutes), and wait for it to finish. Don't fix, retry selectively or interpret beyond the script's own output.
   - {land-fast} You're checking what has landed. Stay on your commit though the shared branch moves on. A failure that reads like a serious fault (`roles/_rules.md`): send the coordinator the line word for word at once, and let the run go on.
4. Write `gates/<sha>/<share name>.md` (no slashes in share names: `share-1-of-3`, `whole`): the sha, the command, the start and end times, the script's own result line, the names of failures word for word, and "passed: yes" only if the script itself says so. If the script writes a result file (`fleet.md` says where), store it too as `gates/<sha>/<share name>.<ext>`, unchanged. If the run couldn't start (machine, network), write that instead.
5. Look that your files are on the state branch, then message the coordinator "gate <share name> on <short sha>: see gates/<sha>/". You're done only then.

- **A run can be cut** (a usage limit, a restarted container). Push what's finished as it comes, marked "partial". Woken after a cut: look first whether the run is still going. If it isn't, tell the coordinator what finished and what was cut, and go on as it says. Only if the project's command can resume (`fleet.md`, "Checks"): use that, on the same commit and machine, and write "resumed" with both times. Never call a cut run passed.
- **"Permission denied" before anything starts:** a cloud container may run you as root while the tests run as another user, who can't write into folders you made. Put the checkout where that user can read it (not under /root) and make the output folders writable for it. Look after a minute that the run got past its start.
- **Finding the coordinator:** before each message to it, read its session id from `roster.md`'s `coordinator` row (`git fetch` first); never use an id from your kickoff or memory: it changes.
