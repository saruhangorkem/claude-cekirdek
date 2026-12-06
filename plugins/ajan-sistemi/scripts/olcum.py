#!/usr/bin/env python3
"""Stop + SubagentStop hook: per-session token and cost accounting for the sub-agent system.

Writes ${CLAUDE_PLUGIN_DATA}/projeler/<project>/oturumlar/<session_id>.json (outside the repo) and,
when new sub-agents finished in this turn,
shows the user a one-line summary via systemMessage. Never blocks; any error exits 0 silently.

Savings model (deliberately conservative): for each sub-agent request, remove the agent's start-up
prompt (its first request's prompt: system prompt, CLAUDE.md, task) and price the remaining tokens at
the main model's price. savings = that counterfactual - what the sub-agent actually cost.
The extra gain from keeping the main context small is NOT counted.
"""
import fcntl
import glob
import json
import os
import sys
import tempfile
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ortak  # noqa: E402

FAMILIES = ("opus", "sonnet", "haiku", "fable", "mythos")
NUM = ("inp", "cw", "cw1h", "cr", "out")


def family(model):
    m = (model or "").lower()
    return next((f for f in FAMILIES if f in m), None)


def load_prices():
    try:
        with open(os.path.join(ortak.plugin_root(), "fiyatlar.json")) as f:
            return json.load(f)
    except Exception:
        return {}


def read_requests(path):
    """API requests in a transcript, de-duplicated by message id (one response can span several lines)."""
    reqs = {}
    try:
        f = open(path, errors="ignore")
    except OSError:
        return []
    with f:
        for line in f:
            if '"usage"' not in line:
                continue
            try:
                e = json.loads(line)
            except ValueError:
                continue
            m = e.get("message") or {}
            u = m.get("usage") or {}
            model = m.get("model") or ""
            if not u or not family(model):
                continue
            key = m.get("id") or e.get("requestId") or e.get("uuid")
            v = {
                "model": model,
                "side": bool(e.get("isSidechain")),
                "inp": u.get("input_tokens") or 0,
                "cw": u.get("cache_creation_input_tokens") or 0,
                "cw1h": (u.get("cache_creation") or {}).get("ephemeral_1h_input_tokens") or 0,
                "cr": u.get("cache_read_input_tokens") or 0,
                "out": u.get("output_tokens") or 0,
            }
            if key in reqs:
                for k in NUM:
                    reqs[key][k] = max(reqs[key][k], v[k])
            else:
                reqs[key] = v
    return list(reqs.values())


def prompt_of(r):
    return r["inp"] + r["cw"] + r["cr"]


def cost(r, prices, fam=None):
    fam = fam or family(r["model"])
    p = prices.get(fam)
    if not p:
        return 0.0
    if "uzun_esik" in p and prompt_of(r) > p["uzun_esik"]:
        p = p["uzun"]
    cw5 = max(r["cw"] - r["cw1h"], 0)
    return (r["inp"] * p["in"] + cw5 * p["cw"] + r["cw1h"] * p["in"] * 2
            + r["cr"] * p["cr"] + r["out"] * p["out"]) / 1e6


def without_startup(r, p0):
    """Copy of request r with the sub-agent's start-up prompt (p0 tokens) removed."""
    r = dict(r)
    left = p0
    for k in ("cr", "cw", "inp"):
        take = min(r[k], left)
        r[k] -= take
        left -= take
        if k == "cw":
            r["cw1h"] = min(r["cw1h"], r["cw"])
    return r


def summarize(reqs, prices, main_fam=None):
    fams = {}
    for r in reqs:
        f = family(r["model"])
        fams[f] = fams.get(f, 0) + r["out"] + 1
    fam = max(fams, key=fams.get) if fams else None
    s = {
        "model": fam,
        "istek": len(reqs),
        "girdi": sum(prompt_of(r) for r in reqs),
        "cikti": sum(r["out"] for r in reqs),
        "maliyet": round(sum(cost(r, prices) for r in reqs), 5),
    }
    if main_fam and reqs:
        p0 = prompt_of(reqs[0])
        s["acilis"] = p0
        s["baglam_disi"] = max(max(prompt_of(r) for r in reqs) - p0, 0)
        s["ana_modelde"] = round(sum(cost(without_startup(r, p0), prices, main_fam) for r in reqs), 5)
        s["tasarruf"] = round(s["ana_modelde"] - s["maliyet"], 5)
    return s


def fmt_tok(n):
    return f"{n / 1000:.1f}K" if n >= 1000 else str(n)


def main():
    try:
        inp = json.load(sys.stdin)
    except ValueError:
        return
    proj = ortak.project_dir(inp)
    sid, tp = inp.get("session_id"), inp.get("transcript_path")
    if not sid or not tp:
        return
    tp = os.path.expanduser(tp)
    outdir = os.path.join(ortak.project_data(proj), "oturumlar")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, f"{sid}.json")
    lock_path = os.path.join(tempfile.gettempdir(), f"olcum-{sid}.lock")

    with open(lock_path, "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            with open(path) as f:
                state = json.load(f)
        except (OSError, ValueError):
            state = {"oturum": sid, "baslangic": datetime.now().isoformat(timespec="seconds")}
        types = state.setdefault("ajan_turleri", {})

        if inp.get("hook_event_name") == "SubagentStop":
            atp = inp.get("agent_transcript_path")
            key = os.path.basename(atp) if atp else f"agent-{inp.get('agent_id')}.jsonl"
            types[key] = ortak.short_agent(inp.get("agent_type"))
            if atp:
                state["ajan_klasoru"] = os.path.dirname(os.path.expanduser(atp))
        else:
            prices = load_prices()
            all_reqs = read_requests(tp)
            main_reqs = [r for r in all_reqs if not r["side"]]
            side_reqs = [r for r in all_reqs if r["side"]]  # older versions: sidechains inline
            main = summarize(main_reqs, prices)
            main_fam = main["model"] or "opus"

            sub_dir = state.get("ajan_klasoru") or os.path.join(os.path.splitext(tp)[0], "subagents")
            agents = {}
            for fp in sorted(glob.glob(os.path.join(sub_dir, "*.jsonl"))):
                reqs = read_requests(fp)
                if reqs:
                    key = os.path.basename(fp)
                    agents[key] = summarize(reqs, prices, main_fam)
                    agents[key]["ajan"] = types.get(key, "(sürüyor)")
            if side_reqs:
                agents["satir-ici"] = summarize(side_reqs, prices, main_fam)
                agents["satir-ici"]["ajan"] = "?"

            sub_cost = sum(a["maliyet"] for a in agents.values())
            sub_cf = sum(a.get("ana_modelde", 0) for a in agents.values())
            state.update({
                "proje": ortak.project_name(proj),
                "son": datetime.now().isoformat(timespec="seconds"),
                "ana": main,
                "ajanlar": agents,
                "toplam": {
                    "maliyet": round(main["maliyet"] + sub_cost, 5),
                    "ajansiz_tahmin": round(main["maliyet"] + sub_cf, 5),
                    "tasarruf": round(sub_cf - sub_cost, 5),
                    "baglam_disi": sum(a.get("baglam_disi", 0) for a in agents.values()),
                },
            })

            # Report only agents that finished (SubagentStop seen) and were not reported before.
            # Fallback for versions without SubagentStop: trust transcripts only when no sub-agent is still running.
            running = any(b.get("type") == "subagent" for b in inp.get("background_tasks") or [])
            done = set(types) if types or running or "background_tasks" not in inp else set(agents)
            reported = set(state.get("bildirilen", []))
            new = [k for k in agents if k in done and k not in reported]
            if new:
                state["bildirilen"] = sorted(reported | set(new))
                names = ", ".join(f"{agents[k]['ajan']} ({agents[k]['model']})" for k in new)
                c = sum(agents[k]["maliyet"] for k in new)
                cf = sum(agents[k].get("ana_modelde", 0) for k in new)
                kept = sum(agents[k].get("baglam_disi", 0) for k in new)
                diff = cf - c
                session_saving = sum(a.get("tasarruf", 0) for k, a in agents.items() if k in done)
                verdict = (f"aynı iş {main_fam.capitalize()}'ta ~${cf:.3f} olurdu → ~${diff:.3f} tasarruf"
                           if diff >= 0 else f"ajan açılışı ~${-diff:.3f} fazladan maliyet getirdi")
                msg = (f"🔀 Sub-agent sistemi · bu tur: {names} · ajan maliyeti ${c:.3f}, {verdict}"
                       f" · ana bağlamdan uzak tutulan ~{fmt_tok(kept)} token"
                       f" · oturum tasarrufu ~${session_saving:.3f} (API fiyatıyla)")
                print(json.dumps({"systemMessage": msg}, ensure_ascii=False))

        tmp = path + ".tmp"
        with open(tmp, "w") as f:
            json.dump(state, f, ensure_ascii=False, indent=1)
        os.replace(tmp, path)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
