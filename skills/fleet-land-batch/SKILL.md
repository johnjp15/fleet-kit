---
name: fleet-land-batch
description: {!land-fast:The coordinator's checklist to gate and land a batch of reviewed branches. Use when the batch is closed (roles/coordinator.md, step 5).}{land-fast:The coordinator's checklist to land a change after its quick checks, and to run the slow ones after it. Use when a builder says done (roles/coordinator.md, step 4).}
---

{!land-fast} # Check first: review and gate, then land
{!land-fast}
{!land-fast} 1. **Reviewed what will land.** For each branch: read **the brief as it is now** (new words of the owner's that replace the old ones, and the change doesn't have them: it isn't done, `roles/_rules.md`, "Quality floor"); its latest `briefs/<id>/review-<n>.md` says LAND (a must-never-break change: every review `fleet.md` asks for, on the same sha), its `Reviewed:` sha is the branch's head now (`git ls-remote origin refs/heads/<branch>`){slow-checks:, and, for the changes `fleet.md` names, the slow checks ran on that same sha (`gates/<sha>/`)}. A branch that moved since needs another review.
{!land-fast} 2. **Build the batch.** `<prefix>/batch-<b>` from the shared branch's head (note that sha); check it out and merge the branches into it in order, **one merge commit per change** (`git merge --no-ff <branch>`, this way round, so the first parent is always the shared side and any one change can be taken out alone). If a merge conflicts, don't resolve it: abort, send the later branch back as a FIX ("merge <prefix>/batch-<b> into your branch, no rebase, no force push"), and the merge gets a fresh review. At most about 6 changes a person can see in one batch (more can't be judged together); the rest wait for the next. Push the batch and note its sha.
{!land-fast}{!slow-checks} 3. **Gate it.** Run the full check yourself on the batch's sha and write its result to `gates/<sha>/full.md`. The project has no check: read the whole diff once against the briefs, and write that there.
{!land-fast}{slow-checks} 3. **Gate it.** Run the full check yourself on the batch's sha and write its result to `gates/<sha>/full.md`. Start gate runners (`roles/worker-gate.md`, `source_revision` the batch branch) on the batch sha for the slow checks, one per share if they have shares. Wait for each share's files in `gates/<sha>/`. Then the verdict: `fleet.md`'s gate verdict command on the stored result files (download them from the state branch), or, if it has none, every share's file says the script passed.
{!land-fast}    - **A failure:** the change that caused it ("Which change broke it", below) leaves the batch as a FIX, and the batch is built and gated again. **A branch that had merged this batch** (to settle a conflict) holds the change that left: it's done again from the shared branch. A failure the shared branch already has on its own is accepted only by `fleet.md`'s rule for a red check, and noted in STATE.md with its task.
{!land-fast}{product-check}    - **The whole-product check,** for a batch that changes what a person sees or does: beside the gate, start a fresh chat (`roles/worker-product.md`, slug `product-<b>`, `source_revision` the batch branch) on the batch sha. No landing without OK in `briefs/batch-<b>/experience.md`. HOLD: that change leaves the batch, as a failed one does. "Nobody asked", or a change in how using it feels: 💬 [main] settles it first, or the change waits out of the batch.
{!land-fast}{!pull-requests} 4. **Land as a fast-forward.** If the shared branch's head is still the sha you built on, push the batch sha to it (`git push origin <batch sha>:refs/heads/<shared branch>`, no force). The shared branch only: a protected branch or a release is the owner's (`roles/_rules.md`, the hard rule). If it moved, go back to step 2 on the new head; if the new batch holds exactly the same files (`git rev-parse <sha>^{tree}` is the same), the results stand: note both shas and the tree.
{!land-fast}{pull-requests} 4. **Land by pull request:** the shared branch takes nothing else, so your part ends at the pushed batch branch. 💬 [main] asks the owner for this one pull request, unless `fleet.md` records a standing yes to pull requests; then open it from the batch branch. **Merging is always the owner's.** Ask for a merge commit, not a squash or a rebase: those lose the commit per change, so one can't be taken out alone any more. Once merged, fetch and compare `git rev-parse <new head>^{tree}` with the batch's: the same files, and the results stand; else gate the new head before you call it tested.
{!land-fast}{pull-requests}    - **While it waits,** its step is `waiting for the merge`, with the batch's sha and the pull request. **You notice the merge, nobody else does:** at each wake, and by a reminder (`send_later`, every few hours), `git fetch`, then `git merge-base --is-ancestor <batch sha> origin/<shared branch>`, and the pull request itself (squashed, the sha isn't in there). {!solo:After a day unmerged, tell 💬 [main], which reminds the owner once.}{solo:After a day unmerged, remind the owner once.} Go on with other work. The next batch is built from the shared head as always; a change that needs the waiting batch waits too. Turned down by the owner: its changes go back to the task list, with their words.
{!land-fast} 5. **Tidy up.** Archive what's left of the batch's chats (`roles/_rules.md`, "Archiving"). Update STATE.md (landed, in flight, next, the newest head, which is the tested head too) and append the batch's line to results.md. Tell each topic chat whose briefs landed.
{!land-fast}{!solo} 6. Hand off, if it's time (`roles/coordinator.md`, step 6).
{land-fast} # Land fast, check after
{land-fast}
{land-fast} ## Before a change lands
{land-fast} All of these, and nothing else holds it:
{land-fast} 1. **The full check and the smoke** (`fleet.md`, "Checks") passed on exactly the commit that lands; a red one counts only by `fleet.md`'s rule. No slow checks before landing. **A check that's missing hasn't passed:** the change then waits for its review (4).
{land-fast} 2. **result.md** says what changed and what wasn't checked, and names the quick test that proves the change (or why only a slow one can: then that one, for the big run).
{land-fast} 3. **No known fault that leaves a person worse off than before.** One that does is fixed first; anything else known is a task and a fix after.
{land-fast} 4. **Its reviews say LAND first,** if it's one of these: it touches a must-never-break path (unless `fleet.md` says the owner chose otherwise); an older version couldn't read what it saves, since taking it out wouldn't undo that (result.md says yes, no or unsure; unsure counts as yes); or the full check or the smoke is missing for it. The review reads the builder's landing commit. Merged again because the head moved, it's still the reviewed change if the new merge's second parent (`<sha>^2`) is the commit that was reviewed.
{land-fast} 5. **Not too many unread:** no more landed changes are waiting for a first review than `fleet.md` allows (default 5). Over that, nothing lands until reviews are in.
{land-fast}
{land-fast} **Land it.** First read **the brief as it is now:** new words of the owner's that replace the old ones, and the change doesn't have them? Then it isn't done (`roles/_rules.md`, "Quality floor"). The builder made and checked the landing commit (`roles/worker-build.md`, step 5). Look that it's the sha result.md names; that its first parent is the shared head as it is now (`git rev-parse <sha>^1`); and that it merges that one change. Then push it, no force: `git push origin <sha>:refs/heads/<shared branch>` (the shared branch only: a protected branch or a release is the owner's). Never on another commit's results, unless both hold the same files (`roles/_rules.md`, "Quality floor").
{land-fast}
{land-fast} **The head has moved: stack, and check once** (new, not proven). The builder doesn't run again; you do it, in the background:
{land-fast} - On the new head, merge **every change that's ready at that moment**, one `git merge --no-ff <branch>` each, so the shared side stays every merge's first parent and any one can be taken out alone. Run the full check and the smoke **once, on the top**. Green: push the top to the shared branch, no force; results.md names each change's own checked sha, and the top's sha and tree. One such run at a time; what gets ready meanwhile goes in the next. Nothing waits for a stack to fill, and a stack never takes the unread changes over `fleet.md`'s number.
{land-fast} - **What the owner asked for themselves is at the bottom,** and in the very next stack.
{land-fast} - **At most one must-never-break change in a stack, on top;** a second waits for the next. The owner's ask is one: it lands alone.
{land-fast} - **A new red on the top: nothing lands.** (A failure `fleet.md`'s rule for a red check accepts, such as one the last tested head has too, doesn't count.) The failing test and the files it reads say whose it is: that change goes back to its builder with the output, and the rest is stacked and checked again. Not plain to see: halve the stack.
{land-fast} - **The head moves during the run** (something serious is taken out): the push is refused. Stack again on the new head, and check again.
{land-fast} - The merges below the top were never checked by themselves: when a search ("Which change broke it") ends on one, run the full check there before you believe it.
{land-fast} - **Two changes to the same lines:** never solve a conflict yourself. Leave the later one out; its builder merges the shared branch into its own once the stack is in, and makes its landing commit again. A must-never-break change whose lines were changed that way needs its LAND again.
{land-fast}
{land-fast} ## In the same minute
{land-fast} 1. **Start the review** on the change's own merge commit in the shared branch (`roles/coordinator.md`, step 4), unless it was reviewed before. Never skipped because it's in already.
{land-fast} 2. **STATE.md:** "Newest head", the change in "In flight" as `landed, in review`, how many wait for a first review, and a line in results.md. Tell its topic chat.
{land-fast}
{land-fast} ## The big run
{land-fast} All slow checks (gate runners, `roles/worker-gate.md`, one per share){product-check: and the whole-product check (`roles/worker-product.md`, slug `product-<b>`)}, on the newest head when it starts. One at a time, for many changes at once, at most one a day and only when something has landed, always before a release. Landings go on meanwhile.
{land-fast} - **The verdict:** `fleet.md`'s gate verdict command on the stored result files, or, if it has none, every share's file says the script passed. The base to compare with is always the last tested head (none yet: the shared branch as it was at setup, which has to be run once too): a failure it had too is noted in STATE.md with its task, not this run's.
{land-fast} - **Passed, and every change in it has its reviews' LAND:** it's the tested head; the batch is closed. Passed with a review missing: "tested, waits for the review of <id>".
{land-fast} - **Red:** the tested head stays where it is. Find the change (below), then fix it or take it out; the next big run moves the head. Two red runs in a row with nothing settled: tell 💬 [main], and settle that before more lands in the same area.
{land-fast}{product-check} - **HOLD from the whole-product check:** that change is fixed at once or taken out. "Nobody asked", or a change in how using it feels: 💬 [main] settles it first.
{land-fast}
{land-fast} ## Something found, by a review, a run or a person
{land-fast} - **A serious fault** (`roles/_rules.md`): take the change out at once (below), then its builder fixes it. If a later change stands on it and the revert conflicts: take both out, or fix at once if that's quicker, and tell 💬 [main].
{land-fast} - **Anything else:** a fix at once, landed the same way.
{land-fast} - Either way a task, and in results.md: found by what, how long after landing. Tell 💬 [main] of each change taken out. If a quick test could have seen it, adding that test is part of the fix.
{land-fast} - **No head with an open must-fix counts as tested.**

## Which change broke it
A red run on several changes names none of them. First read the diffs against the failure. If that doesn't settle it, run only the failing test or suite, never the whole gate again, on the changes' merge commits, halving the list each time; the first commit that shows it is the change. If it fails only sometimes, run it several times on each side before you believe it.

## Taking a landed change out
- `git fetch origin && git checkout --detach origin/<shared branch>`, then `git revert -m 1 <its landing commit>`. It landed in several rounds: revert each of its landing commits, the newest first. (`-m 1` keeps the first parent, the shared side.)
- {land-fast} The full check, then push it to the shared branch as a fast-forward. An ordinary commit, never a force push.
- {!land-fast} It lands like any change{pull-requests:, by pull request}: reviewed and gated, first in the line and alone if the fault is serious. An ordinary commit, never a force push.
- **Stored data isn't undone by a revert:** say so to 💬 [main] if the change had touched it.
- **Bringing it back:** the builder first merges the shared branch, reverts included, into its own; then reverts each revert (`git revert <revert's sha>`, the newest first); then fixes. Without that, git takes the old part as already merged and leaves it out without a word.

## What never moves
- {!pull-requests} **The shared branch is never one that's protected, or where a push deploys or publishes** (`fleet.md`). It turns out to be one: stop landing, and tell 💬 [main].
- {pull-requests} Where merging deploys or publishes, that merge is a release: the owner's, each time.
- A release, or anything that reaches the product's users, comes only from the tested head, and only with the owner's own yes (`roles/_rules.md`, the hard rule).
- No test skipped, disabled or loosened. No force push. Failures are written down as they are.
