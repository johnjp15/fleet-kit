# Modules: what a fleet can leave out

Setup reads this list, proposes the modules that are worth it for the project (`skills/fleet-setup/rules.md`), and installs only what the owner chose. `fleet.md` on the project's state branch records the choice ("Modules"). Everything not listed here is the core, which every fleet has: the state branch, the rules, 💬 [main], the coordinator's job, builders, reviewers, ⚙️ [setup] Fleet, briefs and handoffs.

| Module | Worth it when | Needs | Its own files |
|---|---|---|---|
| `solo` | one person, a small project, a few changes a day: 💬 [main] does the coordinator's job too | | |
| `topics` | several areas of work, each with enough going on for a chat of its own | | `roles/topic.md`, `templates/topics/topic.md` |
| `health` | work runs for hours while nobody looks: an hourly check finds chats that are stuck and steps that are overdue; every few hours, agents that work badly are found and swapped for fresh ones (new, not proven) | | `roles/setup-health.md`, `templates/health.md`, `templates/agents.md` |
| `monitor` | the owner wants a chat to talk to about the fleet's health, with a daily review | `health` | `roles/setup-monitor.md`, `templates/monitor.md` |
| `usage` | the weekly usage limit is in reach: reports, pacing, modes that switch by rules | `health` | `roles/setup-usage.md`, `templates/usage.md`, `templates/usage-ledger.md` |
| `holder` | two or more ⚙️ chats beside topic chats: keeps them apart in the app's list | | `roles/setup-holder.md` |
| `starter` | the owner doesn't want background chats listed under a chat they talk to | not `solo` | `roles/setup-starter.md` |
| `slow-checks` | some checks take too long to run on every change (over about 15 minutes): runner chats do them, in shares if they can be split | | `roles/worker-gate.md` |
| `land-fast` | slow checks and reviews hold changes back for hours, there's a fast, a full and a smoke check, and the owner accepts that changes go in before a reviewer has read them, and that a fault stands there until its review or the next slow run finds it, however long that takes (new, not proven) | `slow-checks`, not `pull-requests` | |
| `pull-requests` | the branch work has to land on takes pull requests only, and a separate branch for the fleet isn't wanted | not `land-fast` | |
| `product-check` | people see or use the product directly, and many changes land together (new, not proven) | | `roles/worker-product.md` |
| `breaking-cases` | some code must never break: a second agent writes down what would break a change while it's built (new, not proven) | | `templates/broke-before.md` |
| `warm-builder` | the owner often asks for small changes and wants them quickly: one builder is kept ready for those (new, not proven) | | `roles/worker-owner.md` |
| `phone` | the owner reads on a phone, or wants short answers | | |
| `visuals` | the owner decides how things look or behave, and understands a moving picture sooner than words | | `templates/visuals.md` |
| `kit-updates` | this fleet's owner maintains the kit and can push to its repo | | |

## How it works
- `bin/render <out-dir> [module...]` writes the state branch's files for the chosen modules: it leaves out the other modules' files, and in every file it keeps or drops the marked text.
- **The marks:** a line with `{name}` is there only with that module, one with `{!name}` only without it; `{name:some words}` and `{!name:some words}` do the same for part of a line. A line with several marks needs all of them. The marks themselves are never in what's installed.
- `bin/render --check` renders many choices and fails on a mark left over, or a file, chat or skill named that isn't there. Run it after every change to `roles/`, `skills/` or `templates/`.
- **Turning one on or off later:** ⚙️ [setup] Fleet renders the kit with the old choice and with the new one, and applies the difference to the state branch.
