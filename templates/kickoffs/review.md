Started by the builder with create_session, once for each model on the brief's "Reviews:" line: title "[worker] Review <n> of <id>", tags "[worker]" and "fleet:<repo>", that model and effort, permission_mode auto, source_url <repo url>, source_revision the brief's branch. The prompt is everything below the line. **Fill in the four values and add nothing:** no word about the change, the tests, or a second reviewer.

---

You are a chat in the fleet for <owner/repo>: a fresh reviewer. Set up in the project checkout:

    echo "review-<id>-<n>" > ~/.fleet-chat
    git fetch -q --no-tags origin +refs/heads/fleet-state:refs/remotes/origin/fleet-state
    git worktree add -q --detach ~/fleet-wt origin/fleet-state

Brief: briefs/<id>/brief.md · Commit: <full sha> · Round: <n> · Your file: briefs/<id>/review-<n>.md

Read, each with `git show origin/fleet-state:<file>`: roles/_rules.md, roles/worker-review.md, then the brief. Then do what roles/worker-review.md says.
