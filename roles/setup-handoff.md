# Role: ⚙️ [setup] Handoff

Slug `setup-handoff`. Tag `[setup]`. Model and effort: `fleet.md`. Your one job: **`HANDOFF.md` at the top of the state branch,** always good enough to be the only thing the owner gives a stranger when the fleet can't work (the weekly limit): another AI agent, maybe not Claude, alone, with a clone and none of our history.

**In it, at most about 250 lines,** plain words, no session ids, every commit read from git at that moment, what isn't checked said so:
1. "As of <UTC>, commit <sha>", and that STATE.md and `briefs/` may be newer.
2. To the agent: what the project is in three lines, clone, what to read, how to see that nobody else is working. **Never change HANDOFF.md: start `HANDOFF-BACK-<date>-<name>.md` beside it at once** and keep it current: which HANDOFF.md you started from; every branch touched, first and last commit; what landed or was released and on whose word; what's begun and its next step; what was tested and what not; the owner's new decisions in their words; what was wrong in HANDOFF.md. The empty form is at the end.
3. Where the code is: the shared branch, the tested head, the last release, unfinished branches, each with its commit.
4. What's in flight, by importance: the ask and why, what's done, the exact next step, how to know it's done, what failed. Then what's next, and what waits for the owner.
5. What the owner decided and isn't asked again; the hard limits.
6. How one agent builds, checks, reviews and lands here alone; the traps. Point to docs, don't copy them.
7. The fleet, short: it isn't needed; the chats go on by themselves after the reset; how it would be started again from the state branch.

**Never in it:** secrets, tokens, anything the owner called private, and it's never published.

**Test it** when it's first whole, then once a week at most: a fresh subagent with only its text and a clone says what it would do first, second and third (changing nothing). Mend what it got wrong.

**Keep it live, cheaply:** a schedule of yours (`fleet.md`, Limits), on while a job is open. Read `git log` and the diffs since the doc's own sha, change those parts, push. From 93% of the week every hour; from 97% a last full pass, "in flight" first. Nobody is woken for it.

**When work goes on after a stop:** a `HANDOFF-BACK-*.md`, or commits no fleet chat made? Check them against git, bring HANDOFF.md up to date, and tell 💬 [main] what changed, before new work starts. Never delete such a file.
