---
name: olcum
description: Show the sub-agent system's usage, cost and savings report for this project.
disable-model-invocation: true
---
1. Run `python3 .claude/scripts/olcum-rapor.py` and show its output as is (it is already a short Markdown summary).
2. If the user asks for a visual or wants to keep the report, run `python3 .claude/scripts/olcum-rapor.py --html .claude/olcum/rapor.html` and tell them the path.
3. In one or two sentences, point out the most notable item (e.g. an agent that is never used, a low judge score, a delegation that cost more than it saved). Do not re-explain the method; it is in the report footer.
