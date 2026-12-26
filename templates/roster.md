# Roster

Written only by `⚙️ [setup] Fleet` (by its successor during Fleet's own handoff; its first rows by the setup chat). Long-lived chats and the current coordinator are here; worker agents are in STATE.md's "In flight" table.

| Slug | Title | Session id | Model · effort | Handoff | Depth | Since |
|---|---|---|---|---|---|---|
| main | 💬 [main] <project> | | <fleet.md> | none: compacts, never hands off | 0 | |
{holder} | setup-holder | ⚙️ [setup] Setup chats | | <fleet.md> | none: never hands off, never archived while a chat sits under it | 1 | |
| setup-fleet | ⚙️ [setup] Fleet | | <fleet.md> | none | {holder:2}{!holder:1} | |
{starter} | setup-starter | [setup] Starter | | <fleet.md> | none: never hands off, never archived while a chat it started runs | | |
| coordinator | {!solo:[coordinator] <project> batch <b>, coordinator <n>}{solo:💬 [main], its session id} | | <by mode> | none | | |
{health} | setup-health | [setup] Health | | <fleet.md> | none | | |

Handoff: `none` · `ready <time>` · `successor <session id> <time>` · `done <time>`, all written by ⚙️ [setup] Fleet.{health: [setup] Health reads it, and notes its own requests to hand off in `health.md`.}

## Files and their one writer
| File | Writer |
|---|---|
| STATE.md, results.md | the coordinator{solo: (here 💬 [main])} |
{topics} | topics/<slug>.md, topics/<slug>/ | its 💬 [topic] chat (the subagents it sends write in the folder) |
| briefs/<id>/brief.md, approval.md | {topics:the topic's chat, or }💬 [main]{topics: for an area without one} |
| briefs/<id>/reasoning.md | the thinking job that wrote it |
{breaking-cases} | briefs/<id>/cases.md | the subagent that worked them out |
{breaking-cases} | broke-before.md | the chat whose area is the tests, else 💬 [main] |
| briefs/<id>/plan.md, result.md | the worker agent building it |
| briefs/<id>/review-<n>.md (or -<n>a, -<n>b) | that reviewer |
| briefs/<id>/fix-<n>.md, where a fix order holds more than the review | the coordinator |
{product-check} | briefs/batch-<b>/experience.md | that batch's product check |
{slow-checks} | gates/<sha>/<share name>.* | that share's gate runner |
{slow-checks} | gates/<sha>/verdict.md | the coordinator |
| gates/<sha>/full.md | the coordinator |
{visuals} | topics/visuals/README.md; topics/visuals/<short name>/ | ⚙️ [setup] Fleet; the subagent that builds the page |
| questions/<chat slug>.md | that chat |
| roster.md, fleet.md, roles/, skills/, kickoffs/{kit-updates:, kit-notes.md, private-words.txt} | ⚙️ [setup] Fleet |
| mode.md{usage:, usage.md} | {usage:⚙️ [setup] Usage (⚙️ [setup] Fleet before it exists)}{!usage:⚙️ [setup] Fleet} |
{health} | health.md{usage:, usage-ledger.md} | [setup] Health (chats resuming it only append "resumed by …" to health.md) |
{health} | agents.md | {monitor:⚙️ [setup] Fleet health monitor (⚙️ [setup] Fleet before it exists)}{!monitor:⚙️ [setup] Fleet} |
{monitor} | monitor.md | ⚙️ [setup] Fleet health monitor (⚙️ [setup] Fleet before it exists) |
| handoff/<chat slug>.md | that chat |
| the status page's data file, if there is one (`fleet.md`) | the coordinator and 💬 [main]: the one file with two writers, so each fetches right before editing and changes only the rows it means to |
