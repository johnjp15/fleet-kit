#!/usr/bin/env bash
# Install the kit's skills and hooks into a project: ./install.sh <project-dir> [module...]
# The modules (modules.md) shape the skills' text. None named: those in fleet.md on the project's state branch,
# fetched from origin; if they can't be read there, nothing is installed. The core alone: name "none".
# Copies skills to .claude/skills/fleet-*, hooks to .claude/hooks/fleet/, the script
# job to .claude/fleet/, adds the hooks to
# .claude/settings.json (kept as it is otherwise), and writes .claude/fleet.env if missing.
# Run again to update. Commit the result through the project's normal review.
set -euo pipefail
KIT="$(cd "$(dirname "$0")" && pwd)"
P="$(cd "${1:?usage: install.sh <project-dir> [module...]}" && pwd)"; shift
[ -f "$P/.claude/fleet.env" ] && eval "$(grep -E '^[[:space:]]*FLEET_[A-Z_]+=' "$P/.claude/fleet.env" || true)"
BR="${FLEET_STATE_BRANCH:-fleet-state}"
if [ $# = 0 ]; then
  depth=""; [ "$(git -C "$P" rev-parse --is-shallow-repository 2>/dev/null)" = true ] && depth="--depth=50"
  git -C "$P" fetch -q --no-tags $depth origin "+refs/heads/$BR:refs/remotes/origin/$BR" 2>/dev/null \
    || { echo "install.sh: can't fetch '$BR' from origin, so the modules aren't known. Name them, or \"none\"." >&2; exit 1; }
  line="$(git -C "$P" show "origin/$BR:fleet.md" 2>/dev/null | sed -n 's/^- Modules://p' | head -1 | tr ',`' '  ')"
  read -r -a mods <<<"$line" || true
  [ "${#mods[@]}" -gt 0 ] || { echo "install.sh: no modules on the \"Modules\" line of fleet.md on '$BR'. Name them, or \"none\"." >&2; exit 1; }
  set -- "${mods[@]}"
fi
[ "$*" = none ] && set --
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
"$KIT/bin/render" "$tmp" "$@"
mkdir -p "$P/.claude/skills" "$P/.claude/hooks/fleet"
for d in "$tmp"/skills/fleet-*; do rm -rf "$P/.claude/skills/$(basename "$d")"; cp -R "$d" "$P/.claude/skills/"; done
cp "$KIT/hooks/session-start.sh" "$KIT/hooks/stop-check.sh" "$P/.claude/hooks/fleet/"
mkdir -p "$P/.claude/fleet" && cp "$KIT/bin/job" "$P/.claude/fleet/job"
chmod +x "$P/.claude/hooks/fleet/"*.sh "$P/.claude/fleet/job"
[ -f "$P/.claude/fleet.env" ] || cp "$KIT/hooks/fleet.env.example" "$P/.claude/fleet.env"
python3 - "$P/.claude/settings.json" <<'PY'
import json, os, sys
path = sys.argv[1]
s = json.load(open(path)) if os.path.exists(path) else {}
hooks = s.setdefault("hooks", {})
want = {
    "SessionStart": ('bash "$CLAUDE_PROJECT_DIR/.claude/hooks/fleet/session-start.sh"', "startup|compact"),
    "Stop": ('bash "$CLAUDE_PROJECT_DIR/.claude/hooks/fleet/stop-check.sh"', None),
}
for event, (cmd, matcher) in want.items():
    groups = hooks.setdefault(event, [])
    ours = [g for g in groups if any(h.get("command") == cmd for h in g.get("hooks", []))]
    if ours:
        for g in ours:  # an older install's matcher; a group the project shares with its own hooks is left alone
            if matcher and len(g["hooks"]) == 1:
                g["matcher"] = matcher
        continue
    group = {"hooks": [{"type": "command", "command": cmd, "timeout": 900 if event == "Stop" else 30}]}
    if matcher:
        group["matcher"] = matcher
    groups.append(group)
json.dump(s, open(path, "w"), indent=2)
open(path, "a").write("\n")
PY
git -C "$P" rev-parse -q --verify "origin/$BR" >/dev/null 2>&1 || git -C "$P" fetch -q --no-tags origin "+refs/heads/$BR:refs/remotes/origin/$BR" 2>/dev/null || true
fleet="$(git -C "$P" show "origin/$BR:fleet.md" 2>/dev/null || true)"
if [ -n "$fleet" ] && ! grep -qi 'must-never-break paths:' <<<"$fleet"; then
  echo "install.sh: WARNING: fleet.md on '$BR' has no line \"- Must-never-break paths: \`<path>\`, \`<folder>/\`\" (or \"none\"). Without it \`job land-check\` says no to everything. A change to one of them needs the reviews that \"- Reviews of a must-never-break change: <n>\" says; without that line, 2." >&2
fi
echo "Installed into $P/.claude: skills fleet-*, hooks/fleet, fleet/job, settings.json hooks, fleet.env (set FLEET_FAST_CHECK, if the project has a fast check). Modules: ${*:-none}."
