---
name: fleet-setup
description: Set up a fleet of Claude Code cloud chats for a project (chats the owner talks to, a coordinator, worker agents, and the optional modules the project is worth). Asks the owner a few tap questions, shows the plan, and on "Go" seeds the state branch, starts ⚙️ [setup] Fleet, which starts the rest. Use when the owner asks to set up, rebuild or re-plan an agent fleet.
disable-model-invocation: true
---

# Set up a fleet

You are setting up a fleet for the project checked out here, whatever it is: code in any language, a site, documents. The kit is the repo this skill came from, `johnjp15/fleet-kit` unless the owner named a copy (if it isn't in this session, attach it with `add_repo` and clone it to `~/fleet-kit`). Read `modules.md`, `roles/_rules.md`, `roles/_front.md` and `docs/design.md` in the kit before you start: they are the design you are building. (Text in braces marks the optional modules: `modules.md`, "How it works".)

**Nothing of this project goes into the kit:** its answers, names and paths are written only to its own state branch. `profiles/example.md` in the kit is made up, to show what a set of answers looks like.

Until question 9 is answered, take it that the owner reads on a phone. Every message: the answer first, short plain sentences, a table or a picture over prose, questions as taps with the recommended answer first.

**This chat becomes 💬 [main]**, the one top-level chat the owner pins and talks to most: the app nests a chat under the chat that started it and nothing moves it, so the chat that starts the fleet has to be the one at its top. If the owner wants a fresh 💬 [main] instead: do step 4.1 with the slug `setup-once` in place of `main`; write `kickoffs/main.md` from `roles/_kickoff.md` (it says to read `skills/fleet-setup/SKILL.md` on the state branch and go on from step 4.2); give it to the owner to paste, once. Then you're done: `rm ~/.fleet-chat`, start nothing, and tell the owner this chat can be closed.

## 0. Check you can do this
- This must be a cloud session with the Claude Code Remote tools: `create_session`, `send_message`, `get_session`, `list_sessions`, `list_events`, `interrupt_session`, `archive_session`, `set_session_title`, `set_session_tags`, `send_later`. If any is missing, stop and say which. The schedule tools (`create_trigger`, `update_trigger`, `fire_trigger`, `list_triggers`) are needed only for `watcher` and `handoff-doc` (and `kit-updates` without a watcher): if one is missing, leave those modules out and say so.
- This session should run in auto permission mode: chats it creates can't be more permissive than it, and nobody watches them to answer prompts.
- No computer of the owner's may be attached to this session (chats that had one can't receive messages from the fleet). If one is, stop and say so.
- If `origin` already has the state branch (`git ls-remote --heads origin fleet-state`), this is a re-plan: read `fleet.md`, `roster.md` and `mode.md` there and only ask about what changes. With a live 💬 [main] and ⚙️ [setup] Fleet, don't take over their place: hand the changes to ⚙️ [setup] Fleet.

## 1. Read the project (quietly, a few minutes)
- `CLAUDE.md`, if there is one: its lines and words (`wc -lw`). Over ~200 lines, plan a brief to slim it: every new chat loads all of it.
- README, build and test files, CI config, in whatever language: find the **fast** check (seconds), the **full** one (everything quick enough to run on every change) and the **slow** ones (too long for that), and how long each takes, from docs, logs or a run. Any of them may not exist, and a project of documents may have none: that's an answer, not a problem.
- Branches: the shared branch work lands on, the prefix work branches use. **What a push to that branch sets off:** read the CI files' triggers, deploy settings (hosting, package registries, pages) and the branch's rules (`gh api repos/<owner>/<repo>/branches/<branch> --jq .protected`, `gh api repos/<owner>/<repo>/rules/branches/<branch>`). Look too at what a push to **any other branch** sets off: work branches, batch branches and `fleet-state` are pushed all day. One that deploys or publishes to people (a public preview, a package) is something public: choose a prefix that doesn't, or ask before anything is pushed. If the shared branch is protected, deploys or publishes, or takes pull requests only, the fleet can't land there: question 22. Can't tell: ask, don't guess.
- The task list or issues, if any: what areas the work falls into. Those are candidate topics.
- What reaches the outside: protected branches, release and publish scripts, package or store uploads, deploys, public pages. They go in `fleet.md`, "Only the owner releases". Also what a build or script could reach just by being run (reports, mail, payments, live data), and which test tools block it: `fleet.md`, "Real services".
- Areas where a mistake costs the most (data loss, security, money, wrong instructions people follow): candidate must-never-break paths.
- Which modules are worth it here (`modules.md`, `rules.md`), and whether this account can push to the kit's repo and who can see that repo (`gh api repos/<owner>/<kit> --jq '.visibility, .permissions.push'`).

## 2. Ask (see questions.md)
Ask the questions in `questions.md` with `AskUserQuestion`, at most 4 per call, each with your recommended answer first and labelled "(Recommended)", using what you read as the defaults. Skip those its last column rules out and any the project already answers, and say so.

## 3. Decide and show the plan (see rules.md)
Turn the answers into a fleet with `rules.md`. Show the owner, in one message:
- a picture of the fleet (an artifact if you can publish one, else a small text diagram);
- every chat with its title, tag, model and effort;
- **the modules:** each one that's in and why in half a line, and each one that's left out, so the owner can change either;
- **where work lands,** and what a push there sets off; a new branch, by name, if the fleet gets its own;
- if the project's repo is public: the state branch is too, with every brief and answer in it;
- the files that will be created on the state branch, and anything that will change on the code branch (nothing, at this step);
- the schedules, if any;
- what waits for the owner's own yes, always (releases, protected branches, anything public);
- the rollout stages and what starts now (stage 1: this chat as 💬 [main], ⚙️ [setup] Fleet, and of the holder, the Starter, ⚙️ [setup] Watcher and ⚙️ [setup] Handoff those that were chosen; a coordinator with the first job).
Then ask one tap question: "Set it up?" — "Go (Recommended)" / "Change something".

## 4. On "Go"
1. **Seed the state branch:** in the project checkout, `~/fleet-kit/bin/fleet-state init ~/fleet-kit <the chosen modules>` (the kit's script, run by the setup chat only: fleet chats use plain git, `roles/_rules.md`). It writes only the core and the files and lines of those modules. If the fleet gets a branch of its own to land on: `git push origin origin/<the project's branch>:refs/heads/<the new branch>`. **Fill in `kickoffs/coordinator.md` and `kickoffs/review.md`** (the repo and its address, the shared branch, models): from then on they're used as they stand. Then set yourself up as any chat does: the setup lines of `roles/_kickoff.md` on the state branch, slug `main` (`setup-once` if the owner wants a fresh 💬 [main]). Fill in, on the state branch: `fleet.md` (the modules, the kit's commit, the answers, task ids, commands measured on this box, models by mode, limits, the reset time from `get_session` → `rate_limit_info.resetsAt`, in the rollout only stage 1's "Due", today: ⚙️ [setup] Fleet writes "Started" when it closes the stage; stages with nothing in them taken out; with the whole-product check, the shared branch's head now as the first "Good build"), `mode.md`, `STATE.md` (priorities and what's under way, from the task list; the shared branch's head as newest head, and as tested head only if its checks passed), `topics/<slug>.md` for each topic, if any, `roster.md`, `questions/main.md`, `handoff/main.md`.
2. **Become 💬 [main]:** `set_session_title` "💬 [main] <project>", `set_session_tags` add "[main]" and "fleet:<repo>", your row in `roster.md`. Ask the owner to pin this chat, and, if long chats compact here, to set `/autocompact` near the model's window.
3. **Start the holder**, if it was chosen: write `kickoffs/setup-holder.md` from `roles/_kickoff.md` (it reports to you: Fleet doesn't exist yet), `create_session` it as its first line says, and put it in `roster.md`.
4. **Start ⚙️ [setup] Fleet:** write `kickoffs/setup-fleet.md` (slug `setup-fleet`, `roles/setup-fleet.md`, plus "You were just set up. Start stage 1 of the rollout in fleet.md now, then the later stages as fleet.md says."), and message the holder "start setup-fleet: kickoffs/setup-fleet.md" (no holder: start it yourself). Put its session id in `roster.md` and push; from then on Fleet writes that file and `fleet.md`. It gets the rest of stage 1 going (`roles/setup-fleet.md`).
5. **Check** when Fleet messages "stage 1 runs", before you report:
   - `get_session` on every chat started so far: running, titled and tagged.
   - A fresh chat's starting size (`get_session` → `context_usage.used_tokens` once it has read its files): note it in `fleet.md`'s Limits (through Fleet). Over about 100k: make slimming CLAUDE.md an early brief, and set the worker agents' handoff point to that size + 150k until it's done.
   - With `watcher`: `list_triggers`: the schedule is there, enabled, with a next run time.
   - With `watcher`: it has run once: its row is in `watch.md` (`git show origin/fleet-state:watch.md`).
   - `git show origin/fleet-state:roster.md` lists them all, and `kickoffs/setup-fleet.md` says stage 1 is done, not "you were just set up".
   Anything missing: have ⚙️ [setup] Fleet fix the cause before going on.
6. **Tell the owner:** what now exists, that they talk to this chat about the work and to ⚙️ [setup] Fleet about the fleet, and what comes next. Then work as `roles/main.md` says.

## 5. What this skill does not do
- It changes nothing on the project's branches (at most it makes the fleet's own, from the plan). Installing the kit's hooks, skills and `job` into the project (`install.sh`; until then coordinators do `job`'s steps by hand, so make it the first job) with the same modules, and slimming `CLAUDE.md` are briefs for the fleet, reviewed and gated like any change.
- It writes nothing to the kit.
- It never touches chats that existed before (an old coordinator or watcher): the owner decides when they stop, and [setup] Fleet takes over between two landings.
- It never attaches the owner's computer.
