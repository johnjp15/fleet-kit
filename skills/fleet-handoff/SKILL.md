---
name: fleet-handoff
description: Hand this fleet chat off to a fresh chat in the same role. Use {!solo:when a coordinator's step 6 says so, }at a handoff point, or when ⚙️ [setup] Fleet{health: or [setup] Health} asks.
---

1. Finish what's under way in this turn, or note exactly where it stopped. Wait for or stop your own subagents and background runs (they die with your container when you're archived), and push everything.
2. Write `handoff/<your slug>.md` (from `handoff/_template.md`) on the state branch: doing now, decisions made and why, open threads (who waits on what, with session ids), next steps, files to read first. ≤ 80 lines, facts only, nothing the files already say. Never "start nothing new" on an estimate of the usage left.
3. Read it as a chat with no memory of this one would: could it carry on from it and the files it names? Fix what's missing.
4. Your successor:
   - ⚙️ [setup] Fleet: "Your own handoff" in `roles/setup-fleet.md`.
   - {starter} The coordinator{health: and [setup] Health}: message [setup] Starter (session id in `roster.md`) "start coordinator, batch <b>, number <n>"{health: or "start setup-health, number <n>"} (the next number). It answers with the new id; then message ⚙️ [setup] Fleet "handoff ready: handoff/<slug>.md, successor <its session id>". No Starter in the roster, or no answer in 10 minutes: tell ⚙️ [setup] Fleet "handoff ready, please start my successor". Never start one yourself, so there are never two.
   - A worker agent: not this skill; `roles/worker-build.md`, step 8.
   - Any other chat: message ⚙️ [setup] Fleet (session id in `roster.md`) "handoff ready: handoff/<slug>.md". It has your successor started.
   - {!starter}{!solo} A coordinator adds the batch and the next number: "batch <b>, number <n>".
5. Start no new work. If a message arrives before you're archived, add it under "Messages that arrived after" in your handoff, push, and tell ⚙️ [setup] Fleet "handoff updated". Answer the sender only to say a successor will take it.
