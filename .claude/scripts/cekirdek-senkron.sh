#!/usr/bin/env bash
# Sync the shared core (claude-cekirdek) into a project's .claude/ folder.
# Usage: cekirdek-senkron.sh <project-dir> [--site]
#   --site  also install site-only extras (ekler/site/agents, e.g. tarayici-testci)
# Core location: $CEKIRDEK_DIR, else ~/Desktop/claude_gelisim, else a fresh clone of saruhangorkem/claude-cekirdek.
# Never overwrites project-only files (CLAUDE.md, oturum-basi.sh if present, yetenek-envanteri.md, agent-memory,
# gelisim/ logs, olcum/oturumlar/ measurements).
# Changed files are backed up to <project>/.claude/yedek-YYYYMMDD/ first.
set -euo pipefail

proj="${1:?usage: cekirdek-senkron.sh <project-dir> [--site]}"
site="${2:-}"
proj="$(cd "$proj" && pwd)"

core="${CEKIRDEK_DIR:-$HOME/Desktop/claude_gelisim}"
if [ ! -f "$core/.claude/rules/cekirdek.md" ]; then
  core="$(mktemp -d)/claude-cekirdek"
  gh repo clone saruhangorkem/claude-cekirdek "$core" -- -q
fi
[ "$core" -ef "$proj" ] && { echo "Project is the core repo itself; nothing to do."; exit 0; }

backup="$proj/.claude/yedek-$(date +%Y%m%d)"
changed=0

copy() {  # copy <src> <dest-rel> [only-if-missing]
  local src="$1" rel="$2" dest="$proj/$2"
  if [ -f "$dest" ]; then
    [ "${3:-}" = "only-if-missing" ] && return 0
    cmp -s "$src" "$dest" && return 0
    mkdir -p "$(dirname "$backup/$rel")"; cp -p "$dest" "$backup/$rel"
  fi
  mkdir -p "$(dirname "$dest")"; cp -p "$src" "$dest"
  echo "  updated: $rel"; changed=$((changed+1))
}

echo "Core: $core -> $proj"
copy "$core/.claude/rules/cekirdek.md"             ".claude/rules/cekirdek.md"
for f in "$core"/.claude/agents/*.md; do copy "$f" ".claude/agents/$(basename "$f")"; done
copy "$core/.claude/hooks/test-filtre.sh"          ".claude/hooks/test-filtre.sh"
copy "$core/.claude/hooks/olcum.py"                ".claude/hooks/olcum.py"
copy "$core/.claude/hooks/ajan-tetik.py"           ".claude/hooks/ajan-tetik.py"
copy "$core/.claude/scripts/olcum-rapor.py"        ".claude/scripts/olcum-rapor.py"
copy "$core/.claude/olcum/fiyatlar.json"           ".claude/olcum/fiyatlar.json"
copy "$core/.claude/gelisim/oneriler.md"           ".claude/gelisim/oneriler.md" only-if-missing
copy "$core/.claude/gelisim/degerlendirmeler.jsonl" ".claude/gelisim/degerlendirmeler.jsonl" only-if-missing
copy "$core/.claude/hooks/oturum-basi.sh"          ".claude/hooks/oturum-basi.sh" only-if-missing
copy "$core/.claude/scripts/cekirdek-senkron.sh"   ".claude/scripts/cekirdek-senkron.sh"
if [ -d "$core/.claude/skills" ]; then
  while IFS= read -r f; do copy "$f" "${f#"$core"/}"; done < <(find "$core/.claude/skills" -type f)
fi
if [ "$site" = "--site" ]; then
  for f in "$core"/ekler/site/agents/*.md; do copy "$f" ".claude/agents/$(basename "$f")"; done
fi
[ -f "$proj/.claude/yetenek-envanteri.md" ] || copy "$core/.claude/yetenek-envanteri.md" ".claude/yetenek-envanteri.md"

# settings.json: deep-merge core into project (lists unioned, project scalars win).
python3 -I - "$core/.claude/settings.json" "$proj/.claude/settings.json" "$backup/.claude/settings.json" <<'PY'
import json, os, shutil, sys
core_path, proj_path, backup_path = sys.argv[1], sys.argv[2], sys.argv[3]
core = json.load(open(core_path))
proj = json.load(open(proj_path)) if os.path.exists(proj_path) else {}
def merge(a, b):  # a = project, b = core
    if isinstance(a, dict) and isinstance(b, dict):
        out = dict(a)
        for k, v in b.items():
            out[k] = merge(a[k], v) if k in a else v
        return out
    if isinstance(a, list) and isinstance(b, list):
        seen = {json.dumps(x, sort_keys=True) for x in a}
        return a + [x for x in b if json.dumps(x, sort_keys=True) not in seen]
    return a
merged = merge(proj, core)
if merged != proj:
    if os.path.exists(proj_path):
        os.makedirs(os.path.dirname(backup_path), exist_ok=True)
        shutil.copy2(proj_path, backup_path)
    os.makedirs(os.path.dirname(proj_path), exist_ok=True)
    with open(proj_path, "w") as f:
        json.dump(merged, f, indent=2, ensure_ascii=False); f.write("\n")
    print("  updated: .claude/settings.json (merged)")
PY
chmod +x "$proj"/.claude/hooks/*.sh "$proj"/.claude/hooks/*.py "$proj/.claude/scripts/cekirdek-senkron.sh" "$proj/.claude/scripts/olcum-rapor.py"

# .gitignore lines (G5 + local-only Claude files).
gi="$proj/.gitignore"; touch "$gi"
for line in .env '.env.*' '*.pem' __pycache__/ graphify-out/ '*.mp3' '*.wav' '*.m4a' '.claude/yedek-*/' .claude/settings.local.json .claude/agent-memory-local/; do
  grep -qxF -- "$line" "$gi" || { echo "$line" >> "$gi"; echo "  .gitignore += $line"; }
done

echo "Done ($changed file(s) copied). Backups (if any): ${backup#"$proj"/}"
echo "Local plugins: run 'claude plugin install <name> --scope project' for each entry in enabledPlugins (cloud sessions skip plugins)."
