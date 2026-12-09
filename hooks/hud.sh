#!/bin/sh
# The one hook script every harness runs: hud.sh <event> <harness>
#   event:   session-start | user-prompt | post-tool | stop | session-end
#   harness: claude-code | codex (names the agent after its session)
# The hook event arrives as JSON on stdin and passes straight through to hwai, which prints the
# hook's output. A hook never blocks and never fails: with no hwai on the PATH, or on any error,
# it prints nothing and exits 0.
harness="${2:-claude-code}"
# Only Codex sets PLUGIN_ROOT. A Codex too old to read plugin.json loads Claude Code's manifest
# and so runs hooks/hooks.json, which says claude-code: name the harness right anyway.
[ -n "$PLUGIN_ROOT" ] && harness=codex
command -v hwai >/dev/null 2>&1 || exit 0
hwai state:hud --hook "$1" --harness "$harness" 2>/dev/null
exit 0
