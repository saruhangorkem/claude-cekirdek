#!/usr/bin/env python3
# UserPromptSubmit: when the user explicitly asks for the sub-agent system, inject a reminder so delegation always happens for that request.
import json, re, sys

try:
    prompt = json.load(sys.stdin).get("prompt", "")
except Exception:
    sys.exit(0)

pattern = r"sub[\s-]?agent|alt[\s-]?ajan|ajan sistem|ajanlar[ıi]? kullan|ajanlara (ver|da[gğ][ıi]t)"
if re.search(pattern, prompt, re.IGNORECASE):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "UserPromptSubmit",
        "additionalContext": "User explicitly asked for the sub-agent system: delegate this request per the routing in .claude/rules/cekirdek.md, small tasks included, announce each delegation with the 🔀 line, and send important outputs to yargic."
    }}))
sys.exit(0)
