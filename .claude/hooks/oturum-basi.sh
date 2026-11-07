#!/bin/bash
# SessionStart: install per-project tools on fresh cloud machines only. Pin every version (G1).
set -euo pipefail
[ "${CLAUDE_CODE_REMOTE:-}" = "true" ] || exit 0   # cloud only
# Add only what THIS project needs, e.g.:
# pip install --quiet "graphifyy==X.Y.Z"
exit 0
