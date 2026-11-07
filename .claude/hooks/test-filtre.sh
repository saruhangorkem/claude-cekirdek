#!/usr/bin/env bash
# PreToolUse(Bash): reduce test command output to FAIL/ERROR lines plus the summary tail; full log stays in /tmp.
# Only single, plain test commands are rewritten (no pipes, ;, &, $, backticks). Never add non-test commands here (G4).
input=$(cat)
cmd=$(printf '%s' "$input" | python3 -c 'import sys,json;print(json.load(sys.stdin)["tool_input"]["command"])') || exit 0
case "$cmd" in *'|'*|*';'*|*'&'*|*'$'*|*'`'*|*'>'*|*'<'*) exit 0;; esac
if printf '%s' "$cmd" | grep -Eq '^(npm test|pnpm test|pytest|python -m pytest|python3 -m pytest|go test)( |$)'; then
  log=$(mktemp /tmp/testlog.XXXXXX)
  new="$cmd > $log 2>&1; s=\$?; grep -E -A5 'FAIL|ERROR|error:' $log | head -100; tail -n 3 $log; echo \"[tam log: $log]\"; exit \$s"
  python3 -c 'import json,sys;print(json.dumps({"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"allow","updatedInput":{"command":sys.argv[1]}}}))' "$new"
fi
exit 0
