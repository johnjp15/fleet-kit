---
name: fleet-status
description: One-screen status of the fleet for the owner, with what's in flight, what landed, the mode and usage, problems and open questions. Use when the owner asks how things stand.
---

Read `STATE.md`, `mode.md`,{watcher: the top of `watch.md`,} the last lines of `results.md`, and every file in `questions/` from the state branch. Answer in {phone:5 lines and 60 words at most}{!phone:one short screen}, in this order, leaving out what's empty; longer only if the owner asks for all of it (or on the status page):

1. One line: how it's going (on track, slowed, blocked) and why.
2. In flight (`job status <job>` for each row of "Jobs"): what a person would call each task, and its step.
3. Landed since the owner last asked{land-fast:, and what of it isn't in the tested head yet}.
4. Mode and usage: the mode, the week's real use (Claude's own reading: `roles/_front.md`, "Front-end chats") against time elapsed, time to reset.
5. Open questions for the owner, each as a tap with the recommended answer first.
6. {watcher} Problems ⚙️ [setup] Watcher found, if any.

Say it if a fact isn't checked. Never guess a number.
