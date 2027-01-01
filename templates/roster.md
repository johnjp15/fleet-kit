# Roster

Written only by `⚙️ [setup] Fleet` (by its successor during Fleet's own handoff; its first rows by the setup chat). Long-lived chats only: a job's coordinator and builders are on its page (`briefs/<job>/job.md`), a brief's builder and reviewers in its `result.md`.

| Slug | Title | Session id | Model · effort | Handoff | Depth | Since |
|---|---|---|---|---|---|---|
| main | 💬 [main] <project> | | <fleet.md> | none: compacts, never hands off | 0 | |
{holder} | setup-holder | ⚙️ [setup] Setup chats | | <fleet.md> | none: never hands off, never archived while a chat sits under it | 1 | |
| setup-fleet | ⚙️ [setup] Fleet | | <fleet.md> | none | {holder:2}{!holder:1} | |
{starter} | setup-starter | [setup] Starter | | <fleet.md> | none: never hands off, never archived while a chat it started runs | | |
{watcher} | setup-watcher | ⚙️ [setup] Watcher | | <fleet.md> | none | | |
{handoff-doc} | setup-handoff | ⚙️ [setup] Handoff | | <fleet.md> | none | | |

Handoff: `none` · `ready <time>` · `successor <session id> <time>` · `done <time>`, all written by ⚙️ [setup] Fleet.

## Files and their one writer
| File | Writer |
|---|---|
| STATE.md | its coordinator, by `job record`, its job's row and the heads; 💬 [main] the rest |
| results.md, briefs/<job>/job.md | its coordinator{solo: (here 💬 [main])}; 💬 [main] writes the page when it opens the job |
| landing.lock | the coordinator that lands, by `job lock` and `unlock` |
{topics} | topics/<slug>.md, topics/<slug>/ | its 💬 [topic] chat (the subagents it sends write in the folder) |
| briefs/<id>/brief.md, approval.md | {topics:the topic's chat, or }💬 [main]{topics: for an area without one} |
| briefs/<id>/reasoning.md | the thinking job that wrote it |
{breaking-cases} | briefs/<id>/cases.md | the subagent that worked them out |
{breaking-cases} | broke-before.md | the chat whose area is the tests, else 💬 [main] |
| briefs/<id>/plan.md, result.md | the worker agent building it |
| briefs/<id>/review-<n>.md (or -<n>a, -<n>b) | that reviewer |
| briefs/<id>/released.md | whoever records the release, by `job record … --released <id>@<commit>` |
| briefs/<id>/fix-<n>.md, where a fix order holds more than the review | the coordinator |
{product-check} | gates/<sha>/experience.md | that commit's product check |
{slow-checks} | gates/<sha>/<share name>.* | that share's gate runner |
{slow-checks} | gates/<sha>/verdict.md | the coordinator |
| gates/<sha>/<check>.md | the chat that ran it: the builder on its head, the coordinator on a stack |
| gates/<sha>/<check>-accepted.md | the coordinator |
{visuals} | topics/visuals/README.md; topics/visuals/<short name>/ | ⚙️ [setup] Fleet; the subagent that builds the page |
| questions/<chat slug>.md | that chat |
| roster.md, fleet.md, roles/, skills/, kickoffs/{kit-updates:, kit-notes.md, private-words.txt} | ⚙️ [setup] Fleet |
| mode.md | {watcher:⚙️ [setup] Watcher}{!watcher:⚙️ [setup] Fleet} |
{watcher} | watch.md | ⚙️ [setup] Watcher |
{handoff-doc} | HANDOFF.md | ⚙️ [setup] Handoff. HANDOFF-BACK-*.md: whoever worked here during a stop; never changed or deleted |
| handoff/<chat slug>.md | that chat |
| the status page's data file, if there is one (`fleet.md`) | `job board` for what's in progress and done (by the brief's id, or its line `Row:`); 💬 [main] the rest |
