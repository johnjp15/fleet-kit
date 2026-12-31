# The design, and why

## The rules
1. **Nothing goes out without the owner.** Releases, protected branches and anything public wait for the owner's own message for that one thing; a yes passed on by a chat is checked where it was said.
2. **Quality first, then speed, then usage** (the default order). Every change gets a fresh reviewer who didn't write it, and every check the project has. When, is the owner's choice: before it lands ("check first"), or, where slow checks hold changes back for hours, the quick ones before and the rest right after ("land fast"; what must never break still waits for its reviews). Releases come only from a commit with everything passed.
3. **Parallel only where files don't overlap.** 4–6 worker agents in Normal mode; one writer per file; one lander at a time, by a lock.
4. **Front ends think; worker agents work.** The owner talks only to 💬 and ⚙️ chats, which answer in a few lines, write briefs as files, approve plans, and hand all heavy work on; worker agents read the brief word for word.
5. **Short contexts where the work is.** A worker agent does one brief or one fix round and hands off at ~250k tokens. Long-lived chats keep their state in files, so they can compact and carry on.
6. **Spend by mode, never stall.** With the `watcher` module, ⚙️ [setup] Watcher reads the real % and recommends Careful, Normal or All out, with or without Overnight. Everything is pushed step by step, so a stop at the limit loses nothing and nothing waits for a restart after the reset.
7. **Pay for judging, not for carrying messages.** Every message makes the receiver read its whole context again. What goes by a fixed rule goes without a coordinator: a builder starts its reviewers from a fixed text, their FIX goes back to it, a green run says nothing, and a script compares commits, results, and reviews. A coordinator is woken for LAND, OUT, a red, and a question, holds one job, and ends with it.
8. **Only what the project needs.** A small core, and modules chosen at setup (`modules.md`). No assumption about the language, the tests, or that there are any: what's particular to a project is an answer in its own `fleet.md`.

## What the evidence says (short)
- Verification is the bottleneck, not writing (Willison 2025, Osmani 2026, Cognition 2026). A reviewer with no shared context finds real bugs (Cognition: ~2 a PR, 58% severe); adding verification was the biggest fix in Cemri et al. (+15.6%).
- More agents cost tokens roughly in proportion (Anthropic: multi-agent ~15× chat; agent teams ~7× a session) and on coding didn't beat one agent (Kim et al., SWE-bench Verified, −2% to −15%). So: one writer per area, a coordinator, extra tokens on checking.
- Quality drops as context grows (Anthropic, Chroma 2025), and handoffs to fresh chats beat long compacted ones (Amp 2025). So worker agents start fresh. For the chats the owner talks to, compacting is the default all the same: no lost thread and no new chat to find. It's one setup question to change.
- Plans first (Osmani, Cherny, Beck); every mistake becomes a permanent check (Hashimoto, Cherny).
- Anthropic's own coding tests put Opus 5.6 ahead of Fable 5.2 at half the list price (anthropic.com/claude-opus-5-6-and-sonnet-5-6). So Opus builds; Fable gives a different model's eyes on the riskiest reviews and a short job on the hardest questions.
- Fleets are a 2026 practice with little published data: roll out in stages and measure (tokens per landed change, bugs past the checks, changes undone, review find rate). Developers feel faster than they measure (METR 2025).

## What running fleets taught us
| What happened | The rule it became |
|---|---|
| One task list, independent review, a real gate and batches kept a steady pace | kept |
| A coordinator kept for days grew huge; re-reading its own context was most of its cost | one per job; what it knows is on the job's page; subagents and `job` do the reading |
| A builder kept through long fix rounds re-read its whole history at every step | larger fix rounds go to a fresh builder from a short note |
| Hitting the weekly limit left everything idle for days; nothing restarted it | a watcher, modes, spare, everything pushed step by step |
| Work stood still because an estimate said the week was used up; it wasn't | only Claude's own reading counts, and an estimate never holds due work back |
| Chats named clock times for when the limit would be reached, and contradicted each other | the % now and points an hour, never a clock time |
| A chat that had the owner's computer attached couldn't receive the fleet's messages | only a chat made for it is ever attached |
| CLAUDE.md grew until every new chat started half full | keep it ~200 lines |
| The owner had to paste a kickoff for every chat, then found background chats among those they talk to | one top-level chat; the tree of `roles/_front.md` |
| Each coordinator started the next, and the chain met the nesting limit again and again | one chat starts them all |
| A new coordinator read the roster too early and waited for good | its address is on the job's page, and it writes it there itself |
| Reviewers and runners each reported to the coordinator, and most of its turns only passed that on | the last of a set sends one message, straight to who has to act |
| Three chats watched the fleet, day and night, and mostly found nothing | one, three times a day, only while there's work |
| The fleet stood idle for hours with work due, waiting for an answer about something else, and the watcher called it fine | an idle fleet is stuck too; a question holds only the landing it's about |
| Attack after attack on one change, and idea after idea that lost elsewhere what it won, cost a lot and landed little | one attack per brief; count before building; one bar, written down first |
| Front-end chats did heavy work themselves, wrote long answers, and corrected themselves in public | `roles/_front.md`, "Front-end chats", which the hook prints again after a compact |
| Two explanations in words failed; a small moving picture worked at once | `visuals` |
| A reviewer testing a release script ran it for real, with the real tool in reach (nothing went out) | stubs only, no token |
| Slow runs went to heads that review then sent back | review first, then the slow checks |
| Changes waited hours for slow checks that mostly found nothing in them | `land-fast`, for owners who take the trade |
| Most first reviews found something, and each round cost hours | the builder's own attack and checklist; reviewers report everything in one pass |
| A fix made after the attack was what broke the product | a part built anew is attacked again; a fix round gets fresh reviews |
| Each landing sent the other builders' finished checks back | the lander stacks what's ready and checks once, on the top |
| New tests made the quick check several times slower, and every landing paid for it | slow test files are split, never cut; each result names the check's time |
| The owner was given steps to do by hand that a chat could have done | "Do it for the owner; at most, ask first" |
| The weekly limit can stop every chat for days, with what's going on spread over many files | `handoff-doc` |
| A small ask waited hours for a free builder and minutes for the work | `warm-builder` |
| A change landed with words the owner had changed since | the brief is read again just before landing |
| Messages with a new term were read long after they were sent, by builders at work | the term goes into its file first; builders read the files again before "done", the coordinator before landing |
| Each change passed alone, and the owner worried about the sum | `product-check` |
| The strongest model's own weekly limit filled before the week's | what it's spent on first, and two reviewers on the other model when it's out |
