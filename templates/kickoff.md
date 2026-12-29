Started by <the chat that starts it> with create_session: title "<title>", tags "[<kind>]" and "fleet:<repo>", model <model ID>, effort <effort>, permission_mode auto, source_url <repo url>, source_revision <shared branch; a reviewer: the branch it reviews>. The prompt is everything below the line, filled in.

---

You are a chat in the fleet for <owner/repo>. Your title: <title>. Your chat slug: <slug>. Your role file: roles/<role>.md. The fleet's shared files are on the branch `fleet-state`. <Who started you, and whether the owner talks to you here.>

Set up first, in the project checkout:

    echo "<slug>" > ~/.fleet-chat
    <only for a building worker agent:> echo worker-build > ~/.fleet-role
    git fetch -q --no-tags origin +refs/heads/fleet-state:refs/remotes/origin/fleet-state
    git worktree add -q --detach ~/fleet-wt origin/fleet-state

If either git command fails, stop and message ⚙️ [setup] Fleet (its session id: `git show origin/fleet-state:roster.md`) with the error.

Then read, each with `git show origin/fleet-state:<file>`: roles/_rules.md (how to read and write the shared files)<, roles/_front.md: every chat but a worker>, roles/<role>.md, fleet.md, mode.md, roster.md, STATE.md<, handoff/<slug>.md><, topics/<topic slug>.md><, briefs/<id>/brief.md>.

<What this chat is for: its topic, its brief and branch, who it reports to. For a chat the owner asked for: their own words, what's settled, what is not its job, what to do first.>

<A long-lived chat:> When you've read them, message ⚙️ [setup] Fleet (session id in roster.md) "read <files>" with your lineage depth (`get_session`, no id)<, then carry on from the handoff; where it and older lines here disagree, the handoff wins>.

<A chat the owner talks to:> **Always:** {phone:answer the owner in 5 lines and about 40 words, 60 at the very most, counted before you send, in plain words.}{!phone:answer the owner first and in plain words.} You think and pass the full context on; all heavy work goes to workers or subagents, never you (roles/_front.md, "Front-end chats"). Nothing is released or published without the owner's own message for that one thing.{kit-updates: The one exception is the standing yes for the kit's own updates (roles/setup-fleet.md).}

---

A coordinator and a reviewer have fixed kickoffs of their own: `kickoffs/coordinator.md`, `kickoffs/review.md`. What differs by the others (for whoever fills this in: leave this line and the table out of the file you write):

| Chat | Started by | Reads instead of the list above | Add |
|---|---|---|---|
| 💬 [main] | the setup chat becomes it; if it is ever gone, the owner pastes this into a new chat (so it says: set your own title and tags with `set_session_title` and `set_session_tags`) | also questions/main.md, handoff/main.md{solo:, roles/coordinator.md} | at setup, when the owner wants a fresh 💬 [main]: "The setup chat has seeded the state branch. Read skills/fleet-setup/SKILL.md on it and go on from its step 4.2" |
{topics} | 💬 [topic] | 💬 [main] | also skills/fleet-brief/SKILL.md, topics/<slug>.md | its task prefix; its first task |
{holder} | ⚙️ [setup] Setup chats | 💬 [main] | roles/setup-holder.md, roster.md, nothing else (and no worktree) | "say in one line that you hold the ⚙️ chats, then wait"; at setup it reports to 💬 [main] (its session id, written in), since ⚙️ [setup] Fleet doesn't exist yet |
| ⚙️ [setup] Fleet{watcher:, Watcher}{handoff-doc:, Handoff} | {holder:the holder}{!holder:💬 [main]} | also its own files ({watcher:watch.md; }questions/ and handoff/ of its slug) | Fleet itself reports to 💬 [main], not to Fleet, errors too. The first time: "You were just set up: start stage 1"; from the end of stage 1: "carry on from handoff/setup-fleet.md, roster.md and the rollout table; stage 1 is done" |
{starter} | [setup] Starter | ⚙️ [setup] Fleet, once | roles/setup-starter.md, roster.md, nothing else (and no worktree) | "tell ⚙️ [setup] Fleet what you read and your lineage depth, then wait for 'start …' messages" |
| [worker] build | the coordinator | roles/_rules.md, its role file, its brief folder, kickoffs/review.md at the end, CLAUDE.md if there is one | a fix round: "fix round <n>: read result.md, then fix every must-fix in the round's reviews"{!land-fast:; a conflict: "merge the shared branch into yours, no rebase, no force push"}{land-fast:; its change taken out: "bring it back first"} |
{warm-builder} | [worker] Kept free for the owner's asks, <n> | the coordinator | roles/_rules.md, its role file, roles/worker-build.md, CLAUDE.md if there is one | its branch `<prefix>/owner-<n>`; what to read to know the product |
{slow-checks} | [worker] gate | the coordinator | roles/_rules.md, its role file, fleet.md | the job, the sha, the project's own command, the file to write, **and the names of the whole set** |
{product-check} | [worker] product check | the coordinator | roles/_rules.md, its role file, fleet.md | the job, the two shas, how to build or open the product, the names of the whole set |
