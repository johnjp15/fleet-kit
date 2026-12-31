# fleet-kit

Sets up and runs a fleet of Claude Code cloud chats for a project. You talk to a few front-end chats; work goes out as jobs, each with a coordinator that runs worker agents and lands what passes; a watcher finds what's stuck and keeps an eye on your weekly usage.

The design, the research behind it and the evidence for each part: [docs/design.md](docs/design.md).

## Words used here
- **Job:** a release, or a feature with its landing: one page, one coordinator, some briefs.
- **Brief:** one task written out for a worker: what, why, and what "done" means.
- **Shared branch:** the branch everyone's finished work goes into. **To land** is to put a change there. It's never a branch where a push deploys or publishes.
- **State branch:** a branch of its own (`fleet-state`) for the fleet's notes: who does what, briefs, results. No product code.
- **Gate:** the checks a change has to pass. **LAND** is a reviewer's yes; **FIX** is a no, with what to fix.
- **Slow checks** are split into **shares**, each run by its own chat, a **runner**.

## Set up a fleet

In a Claude Code cloud chat for the project (one that has never had your computer attached), say:

> Set up a fleet for this project with the kit at github.com/johnjp15/fleet-kit.

The chat attaches this repo, follows [skills/fleet-setup/SKILL.md](skills/fleet-setup/SKILL.md), asks up to 24 tap questions (a small project far fewer), shows the plan with the modules it proposes and, on **Go**:
- seeds the project's **state branch** (`fleet-state`) with the shared files;
- becomes **💬 [main]**, the one chat you pin and talk to most. The app nests a chat under the chat that started it, so every other chat sits under it: your topic chats, and one ⚙️ row that holds the fleet's own chats;
- starts that row, ⚙️ [setup] Setup chats (the holder), which starts **⚙️ [setup] Fleet** (a small project has no holder: 💬 [main] starts Fleet itself). Fleet has the rest started: **⚙️ [setup] Watcher**, if chosen, and later the topic chats; each job gets a coordinator when it opens. You never paste a kickoff.

It changes nothing on the code branch. Installing the hooks and skills into the project is a brief for the fleet: `./install.sh <project-dir>`, reviewed and gated like any change.

## The chats

The core is in every fleet; the rest are modules ([modules.md](modules.md)): setup proposes those that are worth it for the project, you choose, and only those are installed.

| Title | Module | You talk to it | Does |
|---|---|---|---|
| 💬 [main] <project> | core | yes, pinned | Priorities, briefs, your questions; starts the chats under it |
| ⚙️ [setup] Fleet | core | yes | Changes the fleet itself; runs handoffs; owns the roster |
| [coordinator] <project>, <job> | core (with `solo`, 💬 [main] does it) | no | One job: starts its builders, judges, lands (fast-forward only, exactly the commit that was checked), and ends with it |
| [worker] <id> <name> | core | no | One task: build, review or research. A builder starts its own reviewers, by a fixed text; the last one done tells who has to know |
| [worker] Kept free for the owner's asks | `warm-builder` | no | Waits, set up and ready, for your next small ask |
| 💬 [topic] <area> | `topics` | yes | Knows one area, writes briefs, approves plans, checks results |
| ⚙️ [setup] Watcher | `watcher` | yes | Three looks a day, while there's work: what's stuck, idle or overdue, agents that work badly, the week's usage; switches modes |
| ⚙️ [setup] Handoff | `handoff-doc` | rarely | Keeps one file from which another AI agent can carry on when the fleet has to stop |
| ⚙️ [setup] Setup chats | `holder` | rarely | Starts the other ⚙️ chats, so they sit apart from the topic chats |
| [setup] Starter | `starter` | no | Starts every coordinator, so no background chat sits under one you talk to, and looks every 3 hours whether one died |
| [worker] Gate, Whole-product check | `slow-checks`, `product-check` | no | One run of the slow checks; one look at the whole product |

Modules without a chat: `land-fast`, `breaking-cases`, `phone`, `visuals`, `kit-updates`, `pull-requests`. `solo` is the small shape: 💬 [main] is the coordinator too.

Brackets mark a chat's kind (also set as its tag); 💬 marks the chats you talk to about the work, ⚙️ those about the fleet.

Whatever the mode, nothing is released, published or pushed to a protected branch without your own message for that one thing. The one exception is yours to give: a standing yes for the kit's own updates (`kit-updates`).

## Three examples

| Project | Modules | What runs |
|---|---|---|
| A small library with only unit tests | `solo phone` | 💬 [main], ⚙️ [setup] Fleet, workers. The unit tests are the gate; a change lands once it's reviewed |
| A web app with slow browser tests | `topics watcher holder starter slow-checks product-check breaking-cases phone visuals`, and `land-fast` if the owner takes that trade | everything above; the browser tests run on runner chats, before each landing or each release |
| A docs repo with no tests | `solo` | 💬 [main], ⚙️ [setup] Fleet, workers. The review is the gate: it follows the steps and opens the links |

## Layout

| Path | What |
|---|---|
| `modules.md` | The modules, when each is worth it, and how the marks in the text work |
| `roles/` | Each role's instructions; `_rules.md` binds every chat, `_front.md` all but the workers |
| `templates/` | The state branch's files: STATE, roster, fleet, mode, results, watch, topics, a brief's folder (brief, plan, approval, result, review) and a job's page, what broke before, animated pages, handoffs, questions, kickoffs |
| `skills/fleet-setup/` | The setup interview: `questions.md`, `rules.md` |
| `skills/fleet-*` | Skills the fleet uses: handoff, brief, land-batch, status, mode |
| `bin/render` | Writes the state branch's files for the chosen modules; `--check` tests the kit's text |
| `bin/fleet-state` | For the setup chat only: creates and seeds the state branch. Fleet chats use plain git (`roles/_rules.md`): Claude Code's auto mode rightly refuses a chat that installs and runs a script fetched from a branch |
| `bin/job` | The coordinator's routine without the reading: a job's status, the lock, whether a commit may land, the notes. It says yes or no; it never merges, releases, or decides. `install.sh` puts it in the project as `.claude/fleet/job`, reviewed like any code. Tests: `python3 test/job_test.py` |
| `bin/check-private` | For whoever improves the kit from a private project: fails if a commit about to be pushed holds a word from their own list, kept outside the kit |
| `hooks/` | SessionStart (puts the mode and STATE.md in a new chat's context, after `roles/_front.md`'s "Front-end chats" section for the chats the owner talks to; after a compact, that section and the mode again, with what to read again, from the last copy if the fetch fails) and Stop (a builder can't stop with a failing fast check, if the project has one, or unpushed work) |
| `install.sh` | Copies the skills, the hooks, and `job` into a project's `.claude/` |
| `docs/` | `design.md`: why it's built this way; `findings.md`: limits found, what was tested |
| `profiles/example.md` | A made-up set of setup answers. Real ones live only on each project's own state branch |

## How chats share state

Facts live in files on the state branch, one writer per file (`roster.md` lists them): a brief is a folder with a file for each writer, so no chat can overwrite another's part. A review names the commit it read; a gate run writes its result to `gates/<sha>/`; the coordinator lands only a commit that was checked, as a fast-forward, under a lock, on `job land-check`'s yes. Messages between chats are short nudges pointing to a file, and none is sent when all is well. Each chat reads the rules, its role file, and the page or handoff it goes on from; the rest when a step needs it. Long-lived chats compact and carry on, reading their rules and handoff file again; worker agents hand off to a fresh one at 250k tokens; a coordinator does one job.

Fleet chats read with `git show origin/fleet-state:<file>` and write from a worktree of the branch with an ordinary commit and push (`roles/_rules.md`, "Reading and writing the state branch").

## New, still being tried
In use for days, not weeks (Dec 2026), so not proven. Each is a setup question, a module or a setting in `fleet.md`:
- `land-fast`: landing after the quick checks, with the review at once and the slow checks once per release;
- `breaking-cases`: a second agent writing down what would break a risky change while it's built;
- `product-check`: a look at the whole product before many changes go out;
- `warm-builder`: a builder kept ready for the owner's small asks;
- one coordinator per job, builders that start their own reviewers, `job`, and one watcher in place of three chats: made to cost less; not measured yet;
- in `watcher`: agents that work badly swapped for fresh ones, asking first or by itself;
- in `land-fast`: when the head has moved, all that's ready stacked and checked once;
- `starter`: one idle chat starting every background chat;
- two reviewers who don't see each other's review, for changes that must never break, and one bar for what those may make worse;
- the slow checks on a branch's reviewed head, before it joins a stack;
- the builder's own attack on its change, and small fixes going back to the same builder.

## Not yet known (check before relying on it)
- Whether a scheduled task fires while the weekly limit is used up (if not, the Watcher resumes at its first time after the reset).
- How many chats an account may run at once: there is a limit, not published.
- Whether a compacted long-lived chat loses anything over weeks: long chats have compacted instead of handing off for some days (Dec 2026), with nothing recorded as lost.
- Loading the kit as a plugin in cloud chats: repo-declared plugin marketplaces aren't loaded there (Claude Code docs, cloud environments). So the kit is attached as a repo at setup and copied into projects by `install.sh`.

What was found about the app's limits, and what was tested: [docs/findings.md](docs/findings.md). In short: the scripts are tested; the setup skill as it is now has never been run from start to end.
