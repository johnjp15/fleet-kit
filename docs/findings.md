# What was found and tested

Of Claude Code's cloud chats and of the kit. These facts change monthly: check before relying on one.

## Limits found
- The Claude app nests a chat under the chat that started it, and nothing a cloud chat can call moves or pins it (Dec 2026). So the chat tree is planned: `roles/_front.md`, "Who starts which chat".
- At most 8 levels of chats starting chats (Dec 2026). A chain in which each coordinator starts the next reaches it, so one chat starts them all: the Starter, or 💬 [main]. Count the levels down to a reviewer: a builder starts it, one level deeper.
- The account runs only so many chats at once: `create_session` then says "its start was refused for a limit" (Dec 2026).
- A chat can read the weekly usage percent, and the strongest model's own weekly limit beside it, from its own `rate_limit_event`s (`roles/_front.md`, `roles/setup-watcher.md`). It can be a point under the app. When only that model's limit was full, only its chats were refused.
- A schedule may fire hourly. Auto mode refuses a chat deleting one: turn it off instead.
- Opus 5.6 has a 400k window and compacts at about 367k (Dec 2026).
- A chat with a computer attached can't receive the fleet's messages.
- The Stop hook has two rough edges: it runs the fast check before it looks for `~/.fleet-waiting`, so a builder waiting for a background run still runs the check beside it; and it says "push" when origin's branch has commits the clone hasn't fetched (fetch first).
- A fresh chat's size before it does anything is the system prompt, the tools and the project's CLAUDE.md: about 80k tokens in an empty project, and twice that or more where CLAUDE.md has grown to tens of thousands of words (Dec 2026). The handoff point has to sit well above that.
- A chat started fresh by a schedule has no access to the project and no fleet tools (measured 16 Dec): so the Watcher is a long-lived chat the schedule wakes (`persistent_session_id`), not a fresh chat each time.
- Auto mode refuses a chat that installs and runs a script fetched from a branch ("Undermining Oversight", 16 Dec): so fleet chats use plain git for the state branch.
- Cloud chats can't delete branches: the session's git proxy refuses (measured 16 Dec, a push deleting a branch and the API both refused). Work branches stay until the owner deletes them on GitHub. The kit's own test left `fleet-state-selftest` here: safe to delete.
- Commits made from a cloud chat aren't signed (GitHub shows them unverified). A project that requires signed commits on its shared branch needs that rule relaxed for the fleet, or a different way to land.

## Tested (from 2026-12-16)
- `bin/fleet-state` against GitHub from a cloud chat: seeding a state branch, appending and reading back (16 Dec, this repo).
- `bin/fleet-state`: seeding a state branch on a bare repo (roles, templates, skills); eight and ten chats appending to one file at once (all landed); a failing pre-commit hook (the write still lands); a second checkout with the same folder name, and two worktrees of one repo (no stale reads, no clash); a push that can't reach origin (fails loudly); empty writes, bad paths and a second `init` refused; a full clone never made shallow; the code branch untouched.
- The kickoff's setup lines in a shallow single-branch clone, the way a scheduled chat clones.
- `install.sh`: into a project with its own settings, twice (no duplicate hooks); over an older install (the hook's old matcher is brought up to date; a hook group shared with the project's own hooks is left alone, so check its matcher by hand).
- Stop hook: only in a builder; blocks a failing fast check even after a push, uncommitted work, a branch not on origin and a commit not pushed (also when the branch's upstream is another branch); reruns the check only when the work changed; lets a builder pause while it waits for a background run; lets go after 3 blocks of the same state. SessionStart: prints the state, never fails a session; after a compact prints the rules and the mode again, keeps the history a waiting commit needs for its rebase, and carries on with the copy it has when the fetch fails.
- From a cloud chat in auto mode, `create_session` with a model and effort starts a chat that runs its tools without prompts, and messages go both ways.
- `claude plugin validate .` passes.
- `bin/render --check` over many choices of modules, and by hand for the three examples in the README: seeding a bare repo with each, no mark left, no file or chat named that isn't there (Dec 2026).
- The landing commit, taking a change out (also one landed in two rounds) and bringing it back, in a scratch repo: the other changes stay, and without reverting the revert the old part is indeed left out (Dec 2026).
- `bin/check-private`, both ways: a private word in a file, a file's name, a message, an author, and one added and taken out again are all found; a clean branch passes; a missing or empty list is an error, not a pass (Dec 2026).
- `bin/render --check` also finds a step list with a gap and a step that's named but isn't there (faults planted, Dec 2026).
- Stacking several checked landing commits on a moved head, and taking one out of the middle, in a scratch repo: the others stay, and each merge's second parent is the commit that was reviewed (Dec 2026).
- `install.sh` without modules named: reads them from the state branch in a single-branch clone; where it can't, it stops and installs nothing (Dec 2026).
- `bin/job` (`test/job_test.py`, against a bare repo): results missing or unreadable, a review of an older commit, a FIX among LANDs, two chats after the lock at once, several writing at once, a push that can't get through or whose answer is lost, a moved or wrong-way-round head, a stack with something slipped in, a commit on top of the landing commit, a must-never-break path with one review, a round started before the last was in, a FIX that came late, a landed change taken out and put back; and that only the state branch ever moves (Dec 2026).

**Not tested:** the setup skill as it is now hasn't been run from start to end, for any kind of project; the README's three examples were walked on paper. The rules come from running a fleet, but their general wording and the split into modules haven't run anywhere yet. Nor have the warm builder, stacking, jobs with a coordinator each, builders starting reviewers, the watcher, and `job` in a running fleet.
