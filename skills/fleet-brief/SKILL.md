---
name: fleet-brief
description: Write a brief for a worker agent from a backlog item ({topics:topic chats, or 💬 [main] for an area without one}{!topics:💬 [main]}). Use when an item is ready to be built.
argument-hint: "<item id> <short name>"
---

1. Read the item, the code it touches and the project rules that apply. It trades one case for another: first `fleet.md`, "Count before building".
2. Write `briefs/<id>/brief.md` from `briefs/_template/brief.md` on the state branch. **Its head is read by a script:** one line each, whole: `Job`, `Branch`, `Title`, `Reviews` (one model per reviewer, from `fleet.md`; two for a must-never-break change, if it says so), `Checks`, `Lands`{land-fast: ("at once" only where `roles/_rules.md`, "Land fast", lets it)}. The first line is `Asked: <UTC>, "<the owner's words>"`** (nobody asked in words: `Asked: <UTC>, by <who>, <why>`): the time from the ask to landing runs from it. Then: the goal in the owner's terms, what done means (observable results and the checks by name), the files it may touch, the traps to avoid, links to context{breaking-cases:, and, for a risky change, the lines for its part from `broke-before.md`}. Priority: P0, P1 or P2 by `roles/_front.md`, "Tasks and priorities" (the id from your prefix in `fleet.md`, "Task ids"). Size: "small fix" only if it's one obvious change with its test; anything else is a "change", which needs its plan approved before code{land-fast: if it's risky (`fleet.md`); for the rest a few lines are enough}.
3. Read it as a worker agent with no other context would: is anything ambiguous, unstated or open to a wrong guess? Fix it.
4. Set `Ready: yes` and write it again. {topics:A topic chat tells 💬 [main] "brief <id> ready (P<n>)". }💬 [main] puts it in a job: small ones together, `briefs/<job>/job.md`; the job is open: a line to its coordinator.
