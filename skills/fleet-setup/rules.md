# Turning answers into a fleet

## Modules
Go down `modules.md` in the kit: a module is in when its "Worth it when" is true here or its question was answered with yes, and what it needs is in too. Unsure: leave it out; ⚙️ [setup] Fleet can turn it on later.

| If | Then |
|---|---|
| **A small project:** one person, a few changes a day | `solo`, and usually nothing else but `phone`: recommend "A small part, no reports" in 2 and "No" in 13. `watcher` if work should run for hours unattended. |
| Several areas of work | `topics`, `watcher`, `starter`; `holder` with two ⚙️ chats or more |
| A weekly limit that this project can reach | `watcher`; `handoff-doc` on a yes to 16 |
| All quick checks together take over about 15 minutes, or a check needs machines of its own | `slow-checks`: the quick ones stay "full", the rest become "slow" |
| Must-never-break areas, and changes to them every week | `breaking-cases` |
| Yes to 24 | `warm-builder` |
| Pull requests in 22 | `pull-requests` |
| Yes to 18 · Land fast in 19 · the right to push to the kit, and "yes" or "ask me" in 20 | `product-check` · `land-fast` · `kit-updates` |

## Settings
| If | Then |
|---|---|
| Quality first | `fleet.md`'s "Quality first": yes; front ends at Opus high or more; builders Opus xhigh in Normal; with `slow-checks`, those also on every behavior change's reviewed head (Check first). |
| Speed first | More workers at once, never more than the owner's answer to 6 allows; "Quality first": no. Never fewer reviews. |
| Usage first | Start in Careful; reviews kept; slow checks on a branch only for must-never-break changes. |
| Slow checks that can be split | Shares on separate machines, on the cheapest model. |
| Land fast | **Only once a fast, a full and a smoke check exist.** "Full" holds every unit and integration test; "Smoke" shows in about a minute that the product opens and does its main thing (the full check may stand in for it where it shows that and takes under about 5 minutes). One is missing: start with Check first, make building it an early brief, and offer Land fast again when it's there. The project's own rules ask for more before a landing: changing them is a brief with the owner's yes. |
| A push to the only shared branch deploys or publishes, or the branch is protected | A branch of the fleet's own (such as `fleet/next`), made from it at "Go" and named in the plan; moving work from it to the project's branch is a release, so the owner's. |
| A push to any other branch publishes or deploys to people | Work branches get a prefix that sets nothing off; if every branch does, no fleet branch is pushed until the owner has settled it (switch that off for the prefix, or their yes to it). The state branch counts too. |
| Pull requests are required and the owner wants no such branch | `pull-requests`: the fleet stops at a pushed branch; the owner says yes to each pull request, or once for all in 22. Merging stays theirs. |
| No check at all | "none" in `fleet.md`: the review is the gate, and each brief's "Done means" says what a reader looks at. Propose a first small check (links, spelling, a build, one test) as an early brief; it isn't a condition. |
| Must-never-break areas | Question 17: two reviewers apart, or one on the strongest model, in every mode. Question 25: the bar, in the owner's words. |
| Whole-product check | The everyday things from the answer; the first "Good build" is the shared branch's head at setup. |
| Full speed (question 2) | `mode.md`: "Pacing: none"; work still survives a stop: everything pushed step by step. |
| An inbound feed (chat, reviews, issues) | A scheduled digest chat, never a live watcher. |
| A chat needs the owner's computer | Its own chat, one per computer (slug `computer`, a second one `computer-2`), started when it's needed, for the computer named, with a brief that says what it may do; no other chat is ever attached. |
| Stages | `fleet.md`'s rollout table: a week apart; its rule says when a stage is kept. A stage with nothing in it falls away. |

## Always
- Nothing is released or published without the owner's own message for that one thing.
- The quality floor: a fresh reviewer and the gate for every change; claims of green need the gate's output.
- A project's answers go to its own state branch only, never into the kit.
- One top-level chat, 💬 [main]; at most 8 levels of chats.
- Facts on the state branch, messages as nudges, the roster and the jobs' pages for addresses.
- Levels are counted down to a reviewer (the last one a builder starts) before "Go".
