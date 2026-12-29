# Setup questions

Ask with `AskUserQuestion`, at most 4 per call. Each: the recommended answer first, marked "(Recommended)", using what you read in the project as defaults. Short labels, a one-line description each. Ask only what matters here: the last column says when to skip.

| # | Question | Answers (recommended first) | Feeds | Skip when |
|---|---|---|---|---|
| 1 | What comes first? | Quality, then speed, then usage · Speed first · Usage first | rules.md: models, streams | |
| 2 | How should the week's usage be spent on this project? | All of it, spread to the reset, 10% kept spare · Full speed, whenever it runs out · A small part, no reports. **Small project: recommend the last** | `watcher`; pace, daily guide | |
| 3 | Which areas get their own chat (each starts when it has real work)? | (the areas you found, 3–6) · Fewer, merged · Just one main chat | `topics`, `holder` | the project is one area |
| 4 | Which areas must never break? And what else is risky? | (the paths you found where a mistake costs the most) · None | fleet.md: Must never break, Must-never-break paths (each in backticks; `job` goes by them), Risky too; `breaking-cases` | |
| 5 | How is work checked today? | (the fast, full and slow checks you found, with how long each takes) · Nothing yet: build a first check · By reading only | fleet.md: Checks; the stop hook; `slow-checks` | |
| 6 | How many worker agents at once, in Normal? | 4–6, in separate files · 2–3 · 1 | fleet.md: the models table | |
| 7 | Which mode to start in, and may the fleet switch by itself? | Normal, switching by the rules · Careful · Only when I tap | mode.md | no `watcher`: Normal, changed only by the owner |
| 8 | What should a long chat do when it fills up? | Compact and carry on (worker agents start fresh at 250k) · Hand off to a fresh chat at 250k | fleet.md: Limits | |
| 9 | How do you want to be asked and told things? | On a phone: taps, about 40 words an answer · Longer write-ups, on a computer | `phone` | |
| 10 | Should a choice about how something looks or behaves come as a small animated page? | Yes · No, words and pictures | `visuals` | nothing to look at (a library, a data job) |
| 11 | Does any chat need your computer? | No · Yes, one chat made for it, for one computer, screenshots only | rules.md: Settings | nothing here needs one |
| 12 | Roll out in stages? | Yes, weekly stages · All at once | fleet.md: Rollout | only one stage has anything in it |
| 13 | Should one chat look three times a day, while work runs, for chats that are stuck and for the week's usage? You can ask it about either. | Yes · No. **Small project, watched while it runs: recommend No** | `watcher` | |
| 14 | May the fleet close (archive) finished worker agents and replaced chats by itself? | Yes · Ask me each time | fleet.md: consent | |
| 15 | How often should I report usage to you? | Only when it jumps or runs ahead · 3 times a day | fleet.md: Limits | no `watcher` |
| 16 | If the weekly limit stops the fleet, should another AI agent be able to carry on from one file? A chat keeps it current. (new, still being tried) | No · Yes | `handoff-doc` | the limit isn't in reach |
| 17 | How many reviewers for a change to <the areas of question 4, by name>? (new, still being tried) | Two, on different models, who don't see each other's review · One, on the strongest model | fleet.md: Reviews of a must-never-break change | 4 is None |
| 18 | Should a fresh chat try the whole product next to the last good version, whenever many changes land? If so, which everyday things? (new, still being tried) | Yes, these: (about ten things a person does most, from what you read) · Yes, other things · No | `product-check`; fleet.md: Everyday things | nobody sees or uses the product directly |
| 19 | When does a change go into the shared version? | **Check first:** review and every check, then it lands · **Land fast, check after:** the quick checks, then it lands; the review starts that minute, the slow checks run once per release, for many changes together | `land-fast` | no `slow-checks`; pull requests only (22); or a fast, full or smoke check is missing: then Check first, and say what would have to exist |
| 20 | May the fleet add what it learns, in general words, to the kit by itself? The kit's repo is <public / private>. | Ask me each time · Yes, without asking, after a fresh review that nothing private is in it · No | `kit-updates`; fleet.md: consent | this account can't push to the kit's repo |
| 21 | With Land fast: should changes to <the areas of question 4, by name> wait for their reviews before they go in? | Yes, they wait · No, they go in like the rest | fleet.md: Landing | 19 isn't Land fast, or 4 is None |
| 22 | Where should finished work land? <What you found: a push to <branch> deploys, publishes, is protected or takes pull requests only> | A branch of the fleet's own, made from <branch>; I move work on from there · Pull requests to <branch>: ask me for each · Pull requests to <branch>: open them without asking, I merge | fleet.md: Project; `pull-requests` with the last two; consent | a push to the shared branch sets off nothing but checks, and isn't restricted: use it, and say so |
| 23 | When an agent works badly (slow for its step, claims that weren't so, the same fault again), may the fleet swap it for a fresh one by itself? (new, still being tried) | Ask me first · Yes, and tell me each time | fleet.md: consent | no `watcher` |
| 24 | Do you often ask for small changes and want them quickly? One builder can be kept ready for those; it costs its start, and one check run each time. (new, still being tried) | No, they go first in the line · Yes, keep one ready | `warm-builder` | |

**Question 19 is a real trade-off, so say it whole:** with "Land fast" a change is in the shared version within minutes of being built instead of hours, but **it goes in before any reviewer has read it** (only the areas of question 4, if they wait, and changes to stored data that can't be undone are read first), **and before the slow checks have run. A fault can stand there, for everyone who runs the shared version, until its review or the next slow run finds it, however long that takes:** usually minutes for the review and until the next release for the slow run, longer when chats can't start, the weekly limit is reached or a run fails. A serious one is taken out as soon as it's found, and landing stops when more than 5 changes are unread; releases still come only from a commit with every check passed, and only with the owner's own yes. It is new and not proven: it had been in use for only days when this was written (Dec 2026), so there's no record yet of what it lets through. "Check first" has run for longer. With no quick test of what matters most, say so and advise against "Land fast" until there is one.

Don't ask whether releases need the owner's yes: they always do. Ask who else may release only if the project's own files name someone.

Ask 22 among the first: it decides where everything goes. Ask 13, 14, 20, 22 and 23 in full, as written: the tools that change a schedule's model, archive chats and push act only on a person's explicit say-so.
