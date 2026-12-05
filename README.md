# Ajan Sistemi: self-improving sub-agents for Claude Code

A Claude Code plugin that turns one expensive model into a small, self-improving team. The top model (Opus) plans and decides. Cheap models do the legwork. An independent judge grades important work, and the system learns from every verdict. It also **measures** how many tokens and dollars the delegation actually saved.

*Ajan sistemi* is Turkish for "agent system". The agent prompts are in Turkish, and the code and docs are in English.

## Why

Two numbers drove this project:

- **A session started at ~54K tokens of context before I typed anything** (system prompt, tool schemas, MCP servers; see [`notes/context-usage.md`](notes/context-usage.md)). Each file the main model reads, and each long log it scans, adds to that context and is re-read on every later turn.
- **Haiku 5.5 costs about 1/40th of Opus 5.5 per token** (API list prices, $0.10 vs $4 per million input tokens). Mechanical work such as searching, summarizing and running commands does not need the top model.

So the main model should orchestrate and stay lean, and everything else should go to the cheapest model that can do it well, with a check that quality doesn't drop.

## What it does

- **Delegates automatically.** Every session gets routing rules: 1–2 file tasks stay with the main model, because spawning an agent has a fixed cost. Wider work goes to the cheapest suitable agent. Each delegation is announced as `🔀 Sub-agent: hafif-isci (haiku) → …`.
- **Judges before accepting.** `yargic` (judge, Opus) scores important outputs out of 10 against the goal. A score below 8 sends the work back for one round of fixes.
- **Learns per project.** When the judge sees the same mistake twice, it writes a lesson to that agent. A hook injects the agent's lessons into its context every time it starts in that project, so the same mistake is not repeated.
- **Grows its own skills.** `gelistirici` (improver) runs a weekly cycle over metrics and verdicts. It sends recurring work to `skill-ustasi` (skill forge), which writes a new skill or specialist agent, and the judge tests it before it is kept.
- **Measures the savings.** Hooks read Claude Code's own transcripts, de-duplicate API calls and price every request by model. After each turn that used sub-agents, you see one line like this:
  `🔀 Sub-agent sistemi · bu tur: hafif-isci (haiku) · ajan maliyeti $0.009, aynı iş Opus'ta ~$0.282 olurdu → ~$0.274 tasarruf`
- **Stays private.** All lessons, verdicts and metrics live in the plugin's data directory on your machine. Nothing is written into project repositories, so teammates on shared repos are unaffected.

## Architecture

```mermaid
flowchart LR
    U([You]) --> M["Main session<br/>Opus · orchestrator"]
    M -->|"search, summarize, run"| H["hafif-isci<br/>Haiku"]
    M -->|"clear code task"| K["kod-yazici<br/>Sonnet"]
    M -->|"research"| A["arastirmaci<br/>Sonnet"]
    M -->|"architecture"| MI["mimar<br/>Opus"]
    K & A & H -->|"important output"| Y{"yargic<br/>judge · Opus"}
    Y -->|"PASS ≥ 8/10"| M
    Y -->|"FAIL → 1 fix round"| K
    Y -->|"repeated mistake → lesson"| L[("per-project lessons")]
    L -.->|"injected at agent start"| K & A & H
    G["gelistirici<br/>weekly cycle"] -->|"reads"| L & R[("metrics")]
    G -->|"recurring work"| S["skill-ustasi<br/>skill forge"] -->|"new skill → judged"| Y
    M -. "Stop / SubagentStop hooks" .-> R
```

| agent | model | role |
|---|---|---|
| main session | Opus | plans, routes, merges results |
| `hafif-isci` | Haiku | search, exploration, summaries, formatting, commands |
| `kod-yazici` | Sonnet | well-defined implementation |
| `arastirmaci` | Sonnet | web and docs research, conclusions with sources |
| `kod-inceleyici` | Sonnet | bug and security review of risky changes |
| `mimar` | Opus | architecture and hard debugging (isolates context, not cheaper) |
| `yetenek-avcisi` | Sonnet | finds and vets missing skills/MCP servers; proposes, never installs |
| `yargic` | Opus | independent judge, writes lessons into other agents |
| `skill-ustasi` | Sonnet | turns recurring work into skills or specialist agents |
| `gelistirici` | Sonnet | improvement cycle over metrics, verdicts and lessons |

## How savings are measured

For every sub-agent run, the hook takes the agent's API requests and removes its start-up prompt (system prompt, CLAUDE.md and task message, which the main model would not have paid). It prices the remaining tokens at the **main model's** rates and subtracts what the agent **actually** cost at its own model's rates, including cache reads and writes and Haiku's long-prompt tier.

This estimate is conservative on purpose. It does not count the second-order saving: the main context stays smaller, so every later turn re-reads fewer tokens. An Opus agent spawned from an Opus session therefore shows a **negative** saving, which is the honest cost of context isolation. Prices live in [`fiyatlar.json`](plugins/ajan-sistemi/fiyatlar.json).

## Results

<!-- OLCUM:BASLA -->
_No measured sessions yet._
<!-- OLCUM:BITIS -->

## Install

In Claude Code (CLI or the desktop app's Code tab, local session):

```
/plugin install ajan-sistemi --marketplace saruhangorkem/claude-cekirdek
```

For cloud sessions (claude.ai/code), add this to your cloud environment's **setup script** so every session starts with the plugin, without touching any repository:

```bash
claude plugin marketplace add saruhangorkem/claude-cekirdek && claude plugin install ajan-sistemi@saruhangorkem --scope user || true
```

Commands: `/ajan-sistemi:olcum` (report; `yayinla` publishes the aggregate numbers above), `/ajan-sistemi:gelistir` (run an improvement cycle). Say *"sub agent sistemini kullan"* to force delegation for a request.

> Cloud sessions run on a fresh machine each time, so lessons and metrics collected there are lost when the session ends. Use a local session to accumulate them.

## Repository layout

```
.claude-plugin/marketplace.json      marketplace entry
plugins/ajan-sistemi/
  agents/                            10 agent definitions
  skills/olcum, skills/gelistir      /ajan-sistemi:olcum, /ajan-sistemi:gelistir
  hooks/hooks.json                   SessionStart, SubagentStart, UserPromptSubmit, Stop, SubagentStop, PreToolUse
  scripts/baglam.py                  injects routing rules (session) and per-project lessons (agent start)
  scripts/olcum.py                   per-model token and cost accounting, per-turn savings line
  scripts/olcum-rapor.py             Markdown / HTML / README reports
  scripts/veri.py                    tiny CLI agents use to record lessons and verdicts
  scripts/test-filtre.sh             trims test output to failures + summary
  kurallar.md                        routing and quality rules
SISTEM.md                            detailed design notes (Turkish)
```

## License

MIT
