# Agents: speed and quality

Written only by {monitor:⚙️ [setup] Fleet health monitor}{!monitor:⚙️ [setup] Fleet}. ≤ 120 lines. New, not proven: say after a few weeks whether it pays.

## Each check
1. Read STATE.md's "In flight", the roster and the last entry of `health.md`. Nothing in flight, or stopped by the limit: stop here.
2. One subagent looks at every live agent against "Last check": **speed** (the time on its step against the usual for that step here) and **quality** (its own must-fixes, claims that weren't so, rules broken, runs that counted for nothing). It returns a line each.
3. **Judge each: fine, watch or replace.** Replace at the second "watch" in a row for the same cause, or at once by the list below.
4. **`fleet.md`'s "standing consent" says ask first:** one tap to the owner, with who and why; no answer means no swap. By itself: go on, and tell the owner in a line.
{!monitor} 5. **You don't judge yourself.** Of a fault of your own from the list below, tell 💬 [main]: it decides whether you are replaced.
{monitor} 5. **⚙️ [setup] Fleet** is judged like any other; 💬 [main] carries that swap out (`roles/main.md`, "Escalations"), and yours too, if the owner or Fleet asks for one.
6. One message to the chat that carries it out: "swap <chat>: <why>; the fresh one must know: <…>". A worker, reviewer or gate run: the coordinator. A long-lived chat or the coordinator: {monitor:⚙️ [setup] Fleet}{!monitor:you do it yourself (`roles/setup-fleet.md`, "Handoffs")}.
7. Rewrite "Last check", add the swap to "Swaps", and at the next check write whether it was done and helped.

## Replace at once
- Nothing new for 60 minutes with work due and no run of its own going, and one nudge didn't help.
- It said something was done or passed that wasn't.
- It broke its brief or the hard rule, or the same rule again after a reminder.
- The same must-fix came back after its own fix.
- It lost its thread after a compact.

## Not a reason
- A hard task, a slow machine, waiting for the owner, for room or for another chat. A fix builder doesn't answer for the one before it.
- **A reviewer's verdict.** Never swap one for a FIX{land-fast: or an OUT}.
- **Chats idle on purpose aren't slow:** a builder waiting for its review{starter:, [setup] Starter}{holder:, the holder}{warm-builder:, the warm builder}.
- Size alone.

## How a swap goes
- **At a safe point:** its work pushed, its next step written in its file, no long run half way (unless that run is worthless).
- The fresh chat gets the brief, the branch, the result file, the reviews and one line on what went wrong. The same model and effort, unless the cause points to them. Then the old one is archived (`roles/_rules.md`, "Archiving").
- **An unfinished review counts for nothing:** the fresh reviewer starts from the brief and isn't told what the first one thought.
- **Never without the owner's yes:** 💬 [main], the one top-level chat, and a chat with their computer attached.

## Last check
<when; the usual time per step; each agent on watch, and why>

## Swaps
| When (UTC) | Who | Why | Did it help? |
|---|---|---|---|
