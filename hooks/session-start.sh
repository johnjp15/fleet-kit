#!/usr/bin/env bash
# SessionStart, matcher "startup|compact": if this project has a fleet, put its shared text in the chat's context.
#   startup: the owner-facing chats' rules, the mode, STATE.md.
#   compact: the same rules and the mode again (a compact drops them), the chat's slug, and what to read again.
# The rules are roles/_front.md's "Front-end chats" section, read live from the state branch; they come first, so
# the byte cap only ever cuts the end. Nothing from the branch is run, only printed.
# Never fails the session: any problem just prints less, or nothing.
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
source=startup
if [ ! -t 0 ]; then
  timeout 5 cat 2>/dev/null | grep -Eq '"source"[[:space:]]*:[[:space:]]*"compact"' && source=compact
fi
[ -f .claude/fleet.env ] && eval "$(grep -E '^[[:space:]]*FLEET_[A-Z_]+=' .claude/fleet.env || true)"
BR="${FLEET_STATE_BRANCH:-fleet-state}"
# After a compact the branch is usually here already: no --depth then (it would cut off the history a commit waiting
# in ~/fleet-wt needs for its rebase), and if the fetch fails, the copy that's here is printed.
have=""; [ "$source" = compact ] && git rev-parse -q --verify "refs/remotes/origin/$BR" >/dev/null 2>&1 && have=1
depth=""; [ -z "$have" ] && [ "$(git rev-parse --is-shallow-repository 2>/dev/null)" = true ] && depth="--depth=50"
timeout 20 git fetch -q --no-tags $depth origin "+refs/heads/$BR:refs/remotes/origin/$BR" 2>/dev/null || [ -n "$have" ] || exit 0

show() { git show "origin/$BR:$1" 2>/dev/null; }
has() { git cat-file -e "origin/$BR:$1" 2>/dev/null; }
slug="$(head -n1 "$HOME/.fleet-chat" 2>/dev/null | tr -cd 'A-Za-z0-9_-')"
role="$(head -n1 "$HOME/.fleet-role" 2>/dev/null | tr -cd 'A-Za-z0-9_-')"

# The section, only for a chat the owner talks to. At a chat's very start ~/.fleet-chat isn't written yet.
rules() {
  local only="" text
  case "$slug" in
    setup-starter) return ;; # background chats
    main | topic-* | setup-* | computer | computer-* | mac-* | pc-*) ;;
    "") only="Only if your title starts with 💬 or ⚙️:" ;;
    *) return ;;
  esac
  # An older state branch has the section in _rules.md.
  text="$( { show roles/_front.md; show roles/_rules.md; } | awk '/^## /{on = /^## Front-end chats/} on')"
  [ -n "$text" ] && printf '%s\n' ${only:+"$only"} "$text" ""
}

{
  if [ "$source" = compact ]; then
    echo "Your history was just compacted; these are your fleet rules again, from the '$BR' branch. Your chat slug: ${slug:-unknown (no ~/.fleet-chat)}. If you are not a fleet chat, ignore this."
    echo
    rules
    files="your role file"
    for r in "$role" "$slug" "${slug%%-*}"; do
      if [ -n "$r" ] && has "roles/$r.md"; then files="your role file (roles/$r.md)"; break; fi
    done
    if [ -n "$slug" ] && has "handoff/$slug.md"; then files="$files, roles/_rules.md, roles/_front.md and handoff/$slug.md"; else files="$files and roles/_rules.md"; fi
    case "$slug" in coordinator-*) files="$files, and your job's page, briefs/${slug#coordinator-}/job.md" ;; esac
    echo "Before you carry on, read again $files: git show origin/$BR:<file>."
    echo
    show mode.md | head -5
  else
    echo "This project runs a fleet of chats. Shared files are on the '$BR' branch: read and write them with plain git as roles/_rules.md on that branch says. If you are not a fleet chat, ignore this."
    echo
    rules
    show mode.md | head -5
    echo
    show STATE.md | head -60
  fi
} 2>/dev/null | head -c 8000
exit 0
