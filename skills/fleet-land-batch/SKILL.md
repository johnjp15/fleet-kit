---
name: fleet-land-batch
description: The coordinator's checklist to land reviewed changes, alone or several at once{land-fast:, and to run the slow checks after}. Use when a brief is ready to land (roles/coordinator.md, step 5).
---

`job` below is `.claude/fleet/job` (`job --help`; not in the project yet: check the same things by hand, from the same files). It says yes or no; you still judge: a finding, a red, words of the owner's.

# Land

1. **Take the lock:** `job lock <job>`. Another's: an unlock wakes nobody, so set the job's reminder to 10 minutes and go on with other work; never land without it. Over 3 hours old and its holder really gone: `--override "<who allowed it, why>"`, by you or a person, never by a worker.
2. **Ask:** `job land-check <branch>`. It compares, on exactly the commit that would land, the brief's checks (`gates/<sha>/`), every review it asks for, result.md, the terms added since "ready", and earlier rounds; that the shared branch's head is that commit's first parent{land-fast:, and that each change is one merge, so its reviewers saw all of it}; and that a change to one of `fleet.md`'s must-never-break paths names as many reviews as it needs.
   - **No:** do what each line says (a term added late, a must-fix: the builder; a missing review: `roles/coordinator.md`, "When it goes quiet"). Never reason a no away; a red is accepted only in writing.
   - **"Which must never break: … reviews":** the chat that wrote the brief puts the missing one on its `Reviews:` line, the builder brings "Terms read:" up to date, and that review is started (`review-<n>b.md`).
   - {land-fast} **Yes with reviews still out** (only where the brief says `Lands: at once`): landing now is right, unless you know of a fault that leaves a person worse off than before. No more changes unread than `fleet.md` allows (default 5): over that nothing lands until reviews are in.
   - {!land-fast} Its first parent isn't the shared head: that's a stack of one, step 3.
   - {land-fast} **The head has moved:** a stack, step 3. The builder doesn't run again.
3. **Several at once, or the head moved: a stack** in one check. From the shared branch's head, merge every change that's ready{land-fast: at that moment}, `git merge --no-ff <branch>` each, one merge commit per change and this way round, so any one can be taken out alone{!land-fast: (pushed as `<prefix>/batch-<job>-<n>`)}. Run the full check{land-fast: and the smoke} once, on the top, in the background, and write it to `gates/<top sha>/<check>.md`.
   - {!land-fast}{slow-checks} The gate runners start on it at the same time (below).
   - The owner's own asks go at the bottom, and in the very next stack. **At most one must-never-break change in a stack,** on top. At most about 6 changes a person can see. What gets ready meanwhile goes in the next; nothing waits for a stack to fill.
   - **A conflict: never solve it yourself.** Leave the later one out;{land-fast: its round still being read: tell its builder once that round is in, not before (a FIX has it make a new landing commit anyway);} its builder merges the shared branch into its own once the rest is in (no rebase, no force push){land-fast: and makes its landing commit again}. That's a new commit: {land-fast:a must-never-break change gets its reviews again}{!land-fast:reviewed again}.
   - **A red on the top: nothing lands.** Whose it is: "Which change broke it", below. That one goes back to its builder with the output; the rest is stacked and checked again.{!land-fast: A branch that had merged this batch to settle a conflict is done again from the shared branch: it holds the change that left.}
   - Then `job land-check <top sha> <branch> <branch>…`. `git fetch` first and look once more at the briefs, `approval.md`, and fix files: the check took time. (`job` does both itself.)
   - The merges below the top were never checked by themselves: when a search ends on one, run the full check there before you believe it.
4. {!pull-requests} **Push it, no force:** `git push origin <sha>:refs/heads/<shared branch>`, the very sha the yes names, the shared branch only (a protected branch or a release is the owner's). Refused: the head moved; step 3 again.
4. {pull-requests} **Land by pull request:** the shared branch takes nothing else, so your part ends at the pushed batch branch. 💬 [main] asks the owner for this one pull request, unless `fleet.md` records a standing yes; then open it. **Merging is always the owner's,** as a merge commit, not a squash or a rebase: those lose the commit per change. Its step is `waiting for the merge`; your reminder looks every few hours (`git fetch`, `git merge-base --is-ancestor <sha> origin/<shared branch>`, and the pull request itself: squashed, the sha isn't in there); a day unmerged: the owner is reminded once. Merged: compare `git rev-parse <new head>^{tree}` with the batch's: the same files, and the results stand; else check the new head before you call it tested. Turned down: back to the task list, with their words.
5. **Write it down, in one call:** `job record <job> "in: <ids>" --set "Newest head: <sha>" --result "<row>" --unlock`{!land-fast: with `--set "Tested head: <sha>"` where the whole gate passed on it}. Steps 1, 2, 4, and 5 may be one command, `&&` between them. Tell a topic chat only what it waits for.

{land-fast} ## The big run
{!land-fast}{slow-checks} ## The gate
{land-fast} All slow checks (gate runners){product-check: and the whole-product check (`roles/worker-product.md`)}, on the newest head when it starts: **once per release, before it;** in between only when `fleet.md` says, never two at a time. Landings go on meanwhile.
{!land-fast}{slow-checks} The slow checks (gate runners){product-check: and the whole-product check (`roles/worker-product.md`)}, on the stack's top, before it lands; their names stand on the job's page, "Landing checks".
{slow-checks} - Start a chat per share (`roles/worker-gate.md`), `source_revision` the commit's branch, each told the job and **the names of the whole set.** They say nothing until the last one is done; then you get one message.
{slow-checks} - **The verdict:** `fleet.md`'s gate verdict command on the stored result files, or, if it has none, `PASS` in every one. The base to compare with is the last tested head (none yet: the shared branch as it was at setup, run once too): a failure it had too isn't this run's, and is noted with its task.
{land-fast} - **Passed, and every change in it has its reviews' LAND:** `job record <job> "tested" --set "Tested head: <sha>"`. A review missing: "tested, waits for the review of <id>". No head with an open must-fix counts as tested.
{land-fast} - **Red:** the tested head stays. Find the change, fix it or take it out, then run what failed again, and the whole once before the release. Two red runs with nothing settled: tell 💬 [main]; nothing more lands in that area.
{product-check}{slow-checks} - **`FAIL` from the whole-product check:** that change is fixed or taken out. "Nobody asked for this", or a change in how using it feels: 💬 [main] settles it first.
{product-check}{!slow-checks} ## The whole-product check
{product-check}{!slow-checks} A fresh chat (`roles/worker-product.md`) on the stack's top, before it lands, for what a person sees or does ("Landing checks": `experience`). `FAIL`: that change leaves the stack. "Nobody asked for this", or a change in how using it feels: 💬 [main] settles it first.

{land-fast} ## Something found after landing
{land-fast} - **A serious fault** (`roles/_rules.md`; an "OUT" message): take the change out at once, then its builder fixes it. A later change stands on it and the revert conflicts: both out, or a fix at once if that's quicker, and tell 💬 [main].
{land-fast} - **A FIX on a must-never-break change reaches you as well as the builder:** read its must-fixes, and only those. One could be read as an OUT, or you can't tell: out at once, and the builder is told "taken out: bring it back as the skill says". Never "nobody has it yet": whoever runs the shared branch has it (`fleet.md`).
{land-fast} - **Anything else:** a fix, landed the same way.
{land-fast} - Either way a task, and in results.md found by what and how long after. If a quick test could have seen it, that test is part of the fix.

## Which change broke it
The failing test and the files it reads often say it: read the diffs against it first. Else run only that test, never the whole gate, on the merge commits, halving the list each time. If it fails only sometimes: counters, then several times on each side.

**Counters first, for a red that comes by timing, or rarely:** often minutes instead of hours of runs. A subagent makes a throwaway build of that commit, on no branch, with a counter at every function and branch the change touched, those it took lines out of included, and runs the red case until its red comes, each hit with its time. What would settle it is written down before the run.
- **Nothing the change touched ran,** the functions it took lines out of included (a wait or a cleanup that's gone leaves no line to count): the change isn't the cause, and the red is accepted in writing, with a task. Only if a control (a case that must run them) does count them, and what counters can't show (styles, settings, load order, what's bundled, stored data) is named and ruled out.
- **Some ran:** only those are in question. Each one's time against the red's: none can have caused it (it came after, or did nothing), why is written down, and {!solo:💬 [main] or }a reviewer agrees: accepted. Else the runs on each side.
- **The red didn't come in the counted run:** that settles nothing; say so.

## Taking a landed change out
- Under the lock: `git fetch origin && git checkout --detach origin/<shared branch>`, then `git revert -m 1 <its landing commit>` (`-m 1` keeps the shared side). It landed in several rounds: each of them, the newest first.
- {land-fast} The full check, then push it as a fast-forward. An ordinary commit, never a force push.
- {!land-fast} It lands like any change{pull-requests:, by pull request}: reviewed and checked, first in the line and alone if the fault is serious. An ordinary commit, never a force push.
- **Stored data isn't undone by a revert:** say so to 💬 [main] if the change had touched it.
- **Bringing it back:** the builder first merges the shared branch, reverts included, into its own; then reverts each revert (`git revert <revert's sha>`, the newest first); then fixes. Without that, git leaves the old part out without a word.

## What never moves
- {!pull-requests} **The shared branch is never one that's protected, or where a push deploys or publishes** (`fleet.md`). It turns out to be one: stop landing, and tell 💬 [main].
- {pull-requests} Where merging deploys or publishes, that merge is a release: the owner's, each time.
- A release, or anything that reaches the product's users, comes only from the tested head, and only with the owner's own yes.
- No test skipped, disabled or loosened. Failures are written down as they are.
