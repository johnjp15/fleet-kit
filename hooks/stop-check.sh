#!/usr/bin/env bash
# Stop: a building worker agent can't stop while the fast check fails on its
# current work, or while its work isn't committed and pushed. Applies only in a
# chat that marked itself a builder (~/.fleet-role says "worker-build"); every
# other chat stops freely.
#
# It blocks at most 3 times for the same state of the work, then lets the chat
# stop (Claude Code would otherwise loop): the coordinator's review and gate are
# the real guard, and a builder that stops early has its done refused there.
input="$(cat)"
[ "$(cat "$HOME/.fleet-role" 2>/dev/null)" = "worker-build" ] || exit 0
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
git rev-parse --git-dir >/dev/null 2>&1 || exit 0
[ -f .claude/fleet.env ] && eval "$(grep -E '^[[:space:]]*FLEET_[A-Z_]+=' .claude/fleet.env || true)"

head="$(git rev-parse HEAD 2>/dev/null || echo none)"
dirty="$(git status --porcelain 2>/dev/null)"
# The state of the work: the commit plus the content of every change not committed.
content="$( { git diff HEAD 2>/dev/null; git ls-files --others --exclude-standard -z 2>/dev/null | xargs -0 -r cat 2>/dev/null; } | cksum | cut -d' ' -f1)"
state="$head $content"
counter="$HOME/.fleet-stop-blocks"
blocks=0
[ "$(head -n1 "$counter" 2>/dev/null)" = "$state" ] && blocks="$(sed -n 2p "$counter")"

block() { # $1 = reason
  if [ "${blocks:-0}" -ge 3 ]; then
    echo "fleet stop hook: blocked 3 times for this state; letting the chat stop. Reason: $1" >&2
    exit 0
  fi
  printf '%s\n%s\n' "$state" "$((blocks + 1))" >"$counter"
  echo "$1" >&2
  exit 2
}

if [ -n "${FLEET_FAST_CHECK:-}" ] && [ "$(cat "$HOME/.fleet-last-pass" 2>/dev/null)" != "$state" ]; then
  out="$(timeout "${FLEET_FAST_CHECK_TIMEOUT:-600}" bash -c "$FLEET_FAST_CHECK" 2>&1)"; rc=$?
  if [ "$rc" != 0 ]; then
    block "The fast check ($FLEET_FAST_CHECK) fails on your work (exit $rc). Fix it before you stop. Last lines:
$(printf '%s\n' "$out" | tail -40)"
  fi
  echo "$state" >"$HOME/.fleet-last-pass"
fi

# Waiting for a background run with work not yet committed (worker-build.md, step 3).
if [ -n "$(find "$HOME/.fleet-waiting" -mmin -120 2>/dev/null)" ]; then rm -f "$counter"; exit 0; fi

[ -n "$dirty" ] && block "You have uncommitted changes. Commit and push your branch before you stop: a cloud chat's files are lost when it's reclaimed."
# Pushed means: the branch of the same name on origin has this commit.
branch="$(git symbolic-ref --short -q HEAD || true)"
remote_sha=""
[ -n "$branch" ] && remote_sha="$(timeout 20 git ls-remote origin "refs/heads/$branch" 2>/dev/null | cut -f1)"
if [ -z "$remote_sha" ]; then
  block "Your branch${branch:+ '$branch'} isn't on origin. Push it before you stop."
elif [ "$remote_sha" != "$head" ] && ! git merge-base --is-ancestor "$head" "$remote_sha" 2>/dev/null; then
  block "Your latest commit isn't on origin's '$branch'. Push before you stop."
fi
rm -f "$counter"
exit 0
