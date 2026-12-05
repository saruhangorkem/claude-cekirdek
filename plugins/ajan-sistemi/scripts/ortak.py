"""Shared helpers for the ajan-sistemi plugin scripts.

All learning data (lessons, judge verdicts, improvement notes, usage metrics) lives in the plugin's
data directory, per project, never inside the project repository:
    ${CLAUDE_PLUGIN_DATA}/projeler/<project-name>/
"""
import glob
import json
import os
import sys
from datetime import date

PLUGIN = "ajan-sistemi"
BUILTIN_AGENTS = {"general-purpose", "Explore", "Plan", "statusline-setup", "claude-code-guide", "web-fetch", "fork"}
MAX_LESSONS = 40


def plugin_root():
    return os.environ.get("CLAUDE_PLUGIN_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def data_root():
    env = os.environ.get("CLAUDE_PLUGIN_DATA")
    if env:
        return env
    found = sorted(glob.glob(os.path.expanduser(f"~/.claude/plugins/data/{PLUGIN}*")))
    return found[0] if found else os.path.expanduser(f"~/.claude/plugins/data/{PLUGIN}")


def project_dir(hook_input=None):
    return os.environ.get("CLAUDE_PROJECT_DIR") or (hook_input or {}).get("cwd") or os.getcwd()


def project_name(path):
    return os.path.basename(os.path.abspath(path)) or "genel"


def project_data(path, root=None):
    d = os.path.join(root or data_root(), "projeler", project_name(path))
    os.makedirs(d, exist_ok=True)
    return d


def short_agent(agent_type):
    """'ajan-sistemi:hafif-isci' -> 'hafif-isci'."""
    return (agent_type or "?").split(":")[-1]


def safe_name(name):
    return "".join(c if c.isalnum() or c in "-_" else "-" for c in name) or "ajan"


def lessons_path(pdata, agent):
    return os.path.join(pdata, "dersler", f"{safe_name(agent)}.md")


def read_lessons(pdata, agent):
    try:
        with open(lessons_path(pdata, agent)) as f:
            return [l.rstrip("\n") for l in f if l.strip()]
    except OSError:
        return []


def add_lesson(pdata, agent, text):
    text = " ".join(text.split())
    if not text:
        return "boş ders yazılmadı"
    lines = read_lessons(pdata, agent)
    if any(text in l for l in lines):
        return "bu ders zaten kayıtlı"
    lines.append(f"- {date.today().isoformat()} {text}")
    note = ""
    if len(lines) > MAX_LESSONS:
        lines = lines[-MAX_LESSONS:]
        note = f" (en eski dersler düştü; {MAX_LESSONS} sınırı)"
    path = lessons_path(pdata, agent)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")
    return "ders eklendi" + note


def read_json_stdin():
    try:
        return json.load(sys.stdin)
    except ValueError:
        return None
