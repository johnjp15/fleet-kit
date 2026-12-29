---
name: fleet-handoff
description: Hand this fleet chat off to a fresh chat in the same role. For long-lived chats (a coordinator hands over by its job's page, a worker by its result.md). Use at a handoff point, or when ⚙️ [setup] Fleet asks.
---

1. Finish what's under way in this turn, or note exactly where it stopped. Wait for or stop your own subagents and background runs (they die with your container when you're archived), and push everything.
2. Write `handoff/<your slug>.md` (from `handoff/_template.md`) on the state branch: doing now, decisions made and why, open threads (who waits on what, with session ids), next steps, files to read first. ≤ 80 lines, facts only, nothing the files already say. Never "start nothing new" on an estimate of the usage left.
3. Read it as a chat with no memory of this one would: could it carry on from it and the files it names? Fix what's missing.
4. Your successor: message ⚙️ [setup] Fleet (session id in `roster.md`) "handoff ready: handoff/<slug>.md"; it has it started. ⚙️ [setup] Fleet itself: "Your own handoff" in `roles/setup-fleet.md`. Never start one yourself, so there are never two.
5. Start no new work. If a message arrives before you're archived, add it under "Messages that arrived after" in your handoff, push, and tell ⚙️ [setup] Fleet "handoff updated". Answer the sender only to say a successor will take it.
