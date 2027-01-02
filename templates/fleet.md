# Fleet: <project>

Written by ⚙️ [setup] Fleet from the setup answers. Change it by talking to that chat. The numbers here are the owner's choices; the rules are in roles/. This file stays on this project's state branch: none of it goes back into the kit.

## Project
- Modules: <the chosen names from the kit's modules.md, separated by spaces>
- Kit: <owner/repo> @ <commit it was set up from>
- Repo: <owner/repo> · shared branch: <branch> · work branches: <prefix>/<id>
- **What a push to the shared branch sets off:** <nothing | checks only>. {!pull-requests:Never a protected branch, or one whose push deploys or publishes.}{pull-requests:It takes pull requests only; merging one sets off: <nothing | checks only | a deploy or publish: then each merge is a release, the owner's>.}
- Made from: <the project's own main branch, where the fleet has a branch of its own; moving work there is a release, the owner's | it is the project's main branch>
- **Only the owner releases:** <protected branches, releases, package or store uploads, deploys to users, a public repo or site>. Never without asking: these, pull requests, force pushes, new paid services or accounts.
- **Real services** a build or script here can reach: <none found | each, and the test tool that blocks it, or how to block it>. Only the owner makes a real request, sending or payment (roles/_rules.md, "Never").
- State branch: fleet-state (read and written with plain git: roles/_rules.md)
- Task list: <path or issue tracker | the briefs folder>
- Status page: <none | the artifact's address, its data file (`job board <file> <time zone>` writes what's in progress and done), how to update it>
- The fleet's script: `.claude/fleet/job` in the project (the kit's `install.sh` puts it there, landed as reviewed code)

## Checks
| Check | Command | Takes (measured in a cloud chat) | When |
|---|---|---|---|
| Fast | `<command>` or none | <seconds> | while building; a builder can't stop while it fails |
| Full: everything quick enough for every change (types, unit and integration tests, build, links…) | {!land-fast:`<command>`, the same as fast, or none}{land-fast:`<command>`} | <minutes> | before every landing, on exactly what lands |
{land-fast} | Smoke: the product opens and does its main thing | `<command>`, or the full check where that shows it and takes under about 5 minutes | <a minute or so> | before every landing, with the full check |
{slow-checks} | Slow | `<command>`; for share k of n: `<command>`; result file: `<path>`; resumes after a cut: <no / command> | <minutes, on how many machines> | {!land-fast:on every stack, before it lands}{land-fast:in the big run} |

- **A red check is accepted** only where every failure is one {!land-fast:the shared branch}{land-fast:the last tested head} has too on that machine, or one the project's own rules accept, shown by running it alone on both, or one that counters show the change can't have caused (`skills/fleet-land-batch/SKILL.md`, "Which change broke it"); the coordinator records each in `gates/<sha>/<check>-accepted.md`, with its task.
{slow-checks} - Gate verdict for the slow checks: `<command that merges the shares' result files into one verdict, or "every share passed">`.
{slow-checks} - Runners store results as `gates/<sha>/<share name>.*`; shares are named `share-1-of-3` …
{slow-checks}{!land-fast} - Slow checks on a branch's reviewed head too, before it joins a stack: <every behavior change | must-never-break changes only | none>
{land-fast} - **Landing: Land fast, check after** (the owner, <date>, <their words>). The big run: once per release, before it; in between only <never | when …>.
{land-fast} - Changes to a must-never-break path wait for their reviews before landing: <yes | no, the owner's words and date>. At most <5> landed changes wait for a first review; over that, landing stops.
{land-fast} - Runs the shared branch's newest commit daily: <nobody | who, and how soon after a push>. A serious fault there is theirs at once.
{!land-fast} - **Landing: check first** (review and gate, then land).
- **Must never break:** <areas | none>. The next two lines are read by `job`, which lets no change to one of the paths land with fewer reviews:
- Must-never-break paths: <`path/to/file`, `folder/`, `src/{a,b}.py` | none>
- Reviews of a must-never-break change: <2, apart, on different models | 1, on the strongest>, in every mode
- **The bar for a change to one of these** (the owner's, <date, their words>; the one bar for every plan, count, attack, review, and ruling): <nothing of a person's is lost; everyday steps that work today still do; rare cases: at least 20 better for 1 worse, counted against today's version, and none of the worse ones critical (something of a person's lost or damaged, a serious fault; can't tell: critical, and 💬 [main] rules)>. The worse ones are named as known limits in result.md, with a task each. Met: it goes in, and nobody asks the owner about them. Still not met after the fix rounds: it stays out, a task with its count, and nobody asks to let it in anyway (another round is still the owner's); 💬 [main] says so in a line with the next news.
- **Count before building:** where a change trades one case for another, first count what gets better and worse, with the bar written down before the count; not met: nothing is built. At most two tries at one idea a week, counts included; then the next thing on the list.
- **Risky too:** <kinds of change whose faults only show in use, or that can't be undone | none>
- Serious faults here, beside those in roles/_rules.md: <none | …>
{product-check} - Whole-product check: base ("Good build"): <sha: the shared branch's head at setup, then the last build the owner tried and called good> · Everyday things: <about ten>

## Priorities
1. <quality> 2. <speed> 3. <usage>

## Task ids
| Slug | Chat | Ids start with | Covers |
|---|---|---|---|
| main | 💬 [main] and the coordinators' own finds | <T> | everything{topics: without a topic} |
{topics} | <slug> | 💬 [topic] <name> | <prefix> | <areas, paths> |

The fleet's own tasks: FT (`handoff/setup-fleet.md`).

## Chats: model · effort by mode
Models by name; check the current IDs at setup (Dec 2026: Opus `claude-opus-5-6`, Fable `claude-fable-5-2`, Sonnet `claude-sonnet-5-5`). "Strongest" below is Fable, with a limit of its own; an account without it uses Opus there.

| Chat | Careful | Normal | All out |
|---|---|---|---|
| 💬 [main] | Opus · high | Opus · high | Opus · xhigh |
{topics} | 💬 [topic] | Opus · high | Opus · high | Opus · high |
{!solo} | [coordinator] | Opus · xhigh | Opus · xhigh | Opus · xhigh |
| [worker] build | Opus · high | Opus · xhigh | Opus · xhigh |
| Attack (a builder's subagent) | Opus | Opus | Opus |
| [worker] review | Opus · xhigh | Opus · xhigh | Opus · xhigh |
| [worker] review, must-never-break | Fable · xhigh and Opus · xhigh (one reviewer: Fable · xhigh) | same | same |
{slow-checks} | [worker] gate | Sonnet · low | Sonnet · low | Sonnet · low |
{product-check} | [worker] product check | Opus · xhigh | Opus · xhigh | Opus · xhigh |
| [worker] research, and research subagents | Opus · medium | Opus · medium | Opus · medium |
| Hard reasoning (a subagent) | Opus · xhigh; Fable · high where Opus fell short, or a wrong answer would change must-never-break code | same | same |
{breaking-cases} | Breaking cases (a subagent) | Opus · xhigh | Opus · xhigh | Opus · xhigh |
| ⚙️ [setup] Fleet{handoff-doc:, Handoff} | Opus · medium | Opus · medium | Opus · medium |
{watcher} | ⚙️ [setup] Watcher | Sonnet · high | Sonnet · high | Sonnet · high |
{holder} | ⚙️ [setup] Setup chats (the holder) | Sonnet · low | Sonnet · low | Sonnet · low |
{starter} | [setup] Starter | Sonnet · low | Sonnet · low | Sonnet · low |
| Worker agents building at once (a number in `mode.md` goes first{slow-checks:; gate runners don't count}) | <1–3> | <4–6> | <6–8, files permitting> |
| Audits | off | at milestones | on |

Careful also means: nothing new and large, and what's started gets finished.

Overnight (on top of any mode): no questions to the owner; recommendations become the working choice; nothing ships for good; a morning summary in STATE.md.

**Quality first** (the owner's choice: <yes/no>): any change that isn't small gets a hard-reasoning job first.

**Fable has its own weekly limit** beside the week's, and it fills faster.
- In every mode it's only for must-never-break reviews, then the hard reasoning the table names.
- **From 80%:** new Fable chats only for must-never-break reviews.
- **Full, or a Fable chat refused or cut:** no Fable, and no paid extra usage for it. A must-never-break change gets two fresh Opus xhigh reviewers apart, whatever the number above, one asked to break it by running it, the other to read it line by line against its brief; both must say LAND. The coordinator lists it in STATE.md under "Reviews owed": those get their Fable review first once the limit is back, and none is released before it.

## The owner's standing consent
- Archive finished worker agents and replaced chats: <yes | no: ask each time, through 💬 [main]; date asked>
{watcher} - Agents that work badly are swapped for fresh ones (`watch.md`): <ask first | by itself, the owner told each time; date asked, their words>. Never 💬 [main] or a chat with the owner's computer without their yes
{pull-requests} - Standing yes to pull requests: <no: ask for each one | yes, opening them; date asked, their words>. Merging is always theirs
{kit-updates} - General rules go to the kit's main branch without asking each time: <yes, while the kit's repo is <public | private> | no: ask each time; date asked, their words>

## Limits
- Coordinators: one per job; over about 200k tokens the next one takes the page. Long-lived chats: **compact and carry on** | hand off at <tokens> (Opus 5.6 has a 400k window and compacts at about 367k). Worker agents hand off at 250k. A fresh chat here starts at <tokens> (measured at setup); if that's over about 100k, slim CLAUDE.md before raising anything.
- Fix rounds: 2 (more only with the owner's yes) · open questions to the owner: one set of up to 3 taps per chat · a question's recommendation becomes the working choice after: 48 h{phone: · an answer to the owner: 5 lines and about 40 words, 60 at the very most}
- The full check's time: a new test file over about <30> seconds is split; a check that grows by more than <30> seconds is said so in result.md
- Chats at once: the account's own limit, not published.
{watcher} - Pace: spread to the weekly reset, 10% kept spare | full speed (the owner's choice). Daily guide: <20> points of the week in one UTC day.
{watcher} - Usage reports to the owner: <with each watch run | only on a jump>
{watcher} - Watcher schedule: <three times a day, UTC hours> · <trigger id>. It turns itself off when no job is open and no P0 or P1 row is due; whoever opens one turns it on.
{handoff-doc} - Handoff schedule: every <2> hours while a job is open · <trigger id>
- Weekly limit resets: <weekday time UTC>

## Rollout
| Stage | Adds | Due (UTC) | Started | Kept? |
|---|---|---|---|---|
| 1 | state branch, 💬 [main], ⚙️ [setup] Fleet,{holder: ⚙️ [setup] Setup chats,}{starter: [setup] Starter,}{watcher: ⚙️ [setup] Watcher,}{handoff-doc: ⚙️ [setup] Handoff,}{!solo: a coordinator per job,} builders, reviews and the gate | <the day of setup> | | |
{topics} | 2 | 💬 [topic] chats, each when its area has real work waiting (they take over its briefs and plan approval) | | | |

Setup fills in stage 1's "Due"; ⚙️ [setup] Fleet fills in the rest, "Started" when it closes a stage. A later stage starts a week after the one before (or earlier, at the owner's ask), and a stage is kept if, against the week before it: no more faults past the checks or changes undone; tokens per landed change up no more than 25%; changes landed down no more than 25%; and the owner hasn't said it's worse. The first week of stage 1 is the baseline (write its numbers here); stage 1 is kept unless it breaks something.
