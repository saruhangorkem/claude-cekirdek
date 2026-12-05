#!/usr/bin/env python3
"""Sub-agent system report: usage, cost, savings and judge verdicts.

Usage:
  olcum-rapor.py [project_dir ...]           Markdown report (default: current project)
  olcum-rapor.py --ozet [project_dir ...]    short summary (used by gelistirici)
  olcum-rapor.py --html OUT [project_dir ...] self-contained HTML dashboard
Several project dirs give one combined report.
"""
import glob
import html
import json
import os
import sys
from collections import defaultdict

METHOD = ("Yöntem: Tasarruf = ajanın yaptığı iş (ajanın açılış yükü düşülerek) ana modelde yapılsaydı ödenecek "
          "API fiyatı − ajanın gerçek API fiyatı. Ana bağlamın küçük kalmasından gelen ek kazanç sayılmaz, "
          "yani tahmin temkinlidir. Abonelikte kullanım limitleri kabaca aynı oranlarla düşer. "
          "Fiyatlar: .claude/olcum/fiyatlar.json")


def load(projects):
    sessions, verdicts = [], []
    for p in projects:
        for fp in glob.glob(os.path.join(p, ".claude", "olcum", "oturumlar", "*.json")):
            try:
                with open(fp) as f:
                    s = json.load(f)
            except (OSError, ValueError):
                continue
            if "toplam" in s:
                s.setdefault("proje", os.path.basename(os.path.abspath(p)))
                sessions.append(s)
        try:
            with open(os.path.join(p, ".claude", "gelisim", "degerlendirmeler.jsonl")) as f:
                for line in f:
                    try:
                        v = json.loads(line)
                        v["proje"] = os.path.basename(os.path.abspath(p))
                        verdicts.append(v)
                    except ValueError:
                        pass
        except OSError:
            pass
    return sessions, verdicts


def aggregate(sessions, verdicts):
    t = defaultdict(float)
    agents = defaultdict(lambda: defaultdict(float))
    projects = defaultdict(lambda: defaultdict(float))
    for s in sessions:
        tot, main = s["toplam"], s.get("ana", {})
        t["oturum"] += 1
        t["ajanli_oturum"] += 1 if s.get("ajanlar") else 0
        t["maliyet"] += tot["maliyet"]
        t["ajansiz"] += tot["ajansiz_tahmin"]
        t["tasarruf"] += tot["tasarruf"]
        t["baglam_disi"] += tot.get("baglam_disi", 0)
        t["ana_token"] += main.get("girdi", 0) + main.get("cikti", 0)
        pr = projects[s["proje"]]
        pr["oturum"] += 1
        pr["maliyet"] += tot["maliyet"]
        pr["tasarruf"] += tot["tasarruf"]
        for a in s.get("ajanlar", {}).values():
            g = agents[(a.get("ajan", "?"), a.get("model") or "?")]
            g["calisma"] += 1
            g["token"] += a.get("girdi", 0) + a.get("cikti", 0)
            g["maliyet"] += a.get("maliyet", 0)
            g["ana_modelde"] += a.get("ana_modelde", 0)
            g["tasarruf"] += a.get("tasarruf", 0)
            g["baglam_disi"] += a.get("baglam_disi", 0)
            t["ajan_calisma"] += 1
            t["ajan_token"] += a.get("girdi", 0) + a.get("cikti", 0)
    judges = defaultdict(lambda: {"n": 0, "puan": 0.0, "gecti": 0})
    for v in verdicts:
        j = judges[v.get("ajan", "?")]
        j["n"] += 1
        j["puan"] += float(v.get("puan") or 0)
        j["gecti"] += 1 if str(v.get("sonuc", "")).upper().startswith("GE") else 0
    dates = sorted(s.get("baslangic", "")[:10] for s in sessions if s.get("baslangic"))
    return t, agents, projects, judges, (dates[0], dates[-1]) if dates else ("—", "—")


def tok(n):
    n = int(n)
    return f"{n / 1e6:.2f}M" if n >= 1e6 else f"{n / 1e3:.1f}K" if n >= 1e3 else str(n)


def pct(a, b):
    return f"%{100 * a / b:.0f}" if b else "—"


def markdown(t, agents, projects, judges, span, short=False):
    out = []
    if not t["oturum"]:
        return "Henüz ölçüm yok. Hook ilk Claude Code oturumunun ilk turunda .claude/olcum/oturumlar/ altına yazmaya başlar."
    out.append(f"## Sub-agent sistemi raporu ({span[0]} → {span[1]})")
    out.append(f"- Oturum: {int(t['oturum'])} (ajan kullanılan: {int(t['ajanli_oturum'])}) · ajan çalışması: {int(t['ajan_calisma'])}")
    out.append(f"- Toplam maliyet (API fiyatıyla): ${t['maliyet']:.2f} · ajansız olsaydı: ~${t['ajansiz']:.2f}"
               f" · tasarruf: ~${t['tasarruf']:.2f} ({pct(t['tasarruf'], t['ajansiz'])})")
    out.append(f"- Ajanlarda işlenen token: {tok(t['ajan_token'])} · ana bağlamdan uzak tutulan: ~{tok(t['baglam_disi'])}")
    out.append("")
    rows = sorted(agents.items(), key=lambda kv: -kv[1]["calisma"])
    if short:
        for (name, model), g in rows:
            j = judges.get(name)
            js = f", yargıç {j['puan'] / j['n']:.1f}/10 ({j['gecti']}/{j['n']} geçti)" if j else ""
            out.append(f"- {name} ({model}): {int(g['calisma'])} iş, ${g['maliyet']:.3f}, tasarruf ${g['tasarruf']:.3f}{js}")
        lonely = [n for n in judges if n not in {k[0] for k in agents}]
        for n in lonely:
            j = judges[n]
            out.append(f"- {n}: yargıç {j['puan'] / j['n']:.1f}/10 ({j['gecti']}/{j['n']} geçti)")
        return "\n".join(out)
    out.append("| ajan | model | çalışma | token | gerçek $ | ana modelde $ | tasarruf $ | bağlam dışı |")
    out.append("|---|---|---:|---:|---:|---:|---:|---:|")
    for (name, model), g in rows:
        out.append(f"| {name} | {model} | {int(g['calisma'])} | {tok(g['token'])} | {g['maliyet']:.3f} | "
                   f"{g['ana_modelde']:.3f} | {g['tasarruf']:.3f} | {tok(g['baglam_disi'])} |")
    if len(projects) > 1:
        out += ["", "| proje | oturum | maliyet $ | tasarruf $ |", "|---|---:|---:|---:|"]
        for p, g in sorted(projects.items()):
            out.append(f"| {p} | {int(g['oturum'])} | {g['maliyet']:.2f} | {g['tasarruf']:.2f} |")
    if judges:
        out += ["", "**Yargıç kararları**", "", "| ajan | değerlendirme | ort. puan | geçti |", "|---|---:|---:|---:|"]
        for n, j in sorted(judges.items(), key=lambda kv: -kv[1]["n"]):
            out.append(f"| {n} | {j['n']} | {j['puan'] / j['n']:.1f} | {pct(j['gecti'], j['n'])} |")
    out += ["", f"_{METHOD}_"]
    return "\n".join(out)


def html_page(t, agents, projects, judges, span):
    e = html.escape
    rows = sorted(agents.items(), key=lambda kv: -kv[1]["calisma"])
    peak = max([g["ana_modelde"] for _, g in rows] + [g["maliyet"] for _, g in rows] + [1e-9])
    bars = "".join(
        f"<div class=row><div class=lbl>{e(n)} <span>{e(m)}</span></div><div class=track>"
        f"<div class='bar cf' style='width:{100 * g['ana_modelde'] / peak:.1f}%'></div>"
        f"<div class='bar real' style='width:{100 * g['maliyet'] / peak:.1f}%'></div></div>"
        f"<div class=val>${g['maliyet']:.3f} / ${g['ana_modelde']:.3f}</div></div>"
        for (n, m), g in rows)
    jrows = "".join(
        f"<tr><td>{e(n)}</td><td>{j['n']}</td><td>{j['puan'] / j['n']:.1f}</td><td>{pct(j['gecti'], j['n'])}</td></tr>"
        for n, j in sorted(judges.items(), key=lambda kv: -kv[1]["n"]))
    tiles = [("Tasarruf (API $)", f"${t['tasarruf']:.2f}", pct(t["tasarruf"], t["ajansiz"]) + " daha ucuz"),
             ("Toplam maliyet", f"${t['maliyet']:.2f}", f"ajansız ~${t['ajansiz']:.2f}"),
             ("Ajan çalışması", str(int(t["ajan_calisma"])), f"{int(t['ajanli_oturum'])}/{int(t['oturum'])} oturumda"),
             ("Bağlam dışı token", tok(t["baglam_disi"]), "ana oturuma girmedi")]
    tile_html = "".join(f"<div class=tile><div class=k>{k}</div><div class=v>{v}</div><div class=s>{s}</div></div>"
                        for k, v, s in tiles)
    return f"""<!DOCTYPE html><html lang=tr><head><meta charset=utf-8><title>Sub-agent raporu</title><style>
body{{font:14px/1.5 system-ui,sans-serif;max-width:900px;margin:32px auto;padding:0 16px;color:#1f2328;background:#fff}}
@media (prefers-color-scheme:dark){{body{{color:#e6e6e6;background:#16181c}} .tile,table{{border-color:#333}} .track{{background:#2a2d33}}}}
h1{{font-size:20px}} .tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin:16px 0 28px}}
.tile{{border:1px solid #ddd;border-radius:10px;padding:12px}} .k{{font-size:12px;opacity:.7}} .v{{font-size:24px;font-weight:600}} .s{{font-size:12px;opacity:.7}}
.row{{display:grid;grid-template-columns:200px 1fr 150px;gap:10px;align-items:center;margin:6px 0}} .lbl span{{opacity:.6;font-size:12px}}
.track{{position:relative;height:16px;background:#eef0f3;border-radius:4px}} .bar{{position:absolute;left:0;top:0;height:100%;border-radius:4px}}
.cf{{background:#c9d4f5}} .real{{background:#3b6fe0}} .val{{font-size:12px;text-align:right;font-variant-numeric:tabular-nums}}
table{{border-collapse:collapse;width:100%;margin-top:8px}} td,th{{border-bottom:1px solid #ddd;padding:6px;text-align:left}} .m{{font-size:12px;opacity:.7;margin-top:28px}}
</style></head><body><h1>Sub-agent sistemi · {e(span[0])} → {e(span[1])}</h1><div class=tiles>{tile_html}</div>
<h2>Ajan başına maliyet</h2><p class=s>Koyu: gerçek maliyet · açık: aynı iş ana modelde</p>{bars or '<p>Henüz ajan çalışması yok.</p>'}
<h2>Yargıç kararları</h2>{'<table><tr><th>ajan</th><th>değerlendirme</th><th>ort. puan</th><th>geçti</th></tr>' + jrows + '</table>' if jrows else '<p>Henüz değerlendirme yok.</p>'}
<p class=m>{e(METHOD)}</p></body></html>"""


def main(argv):
    short = "--ozet" in argv
    out_html = None
    args = [a for a in argv if a != "--ozet"]
    if "--html" in args:
        i = args.index("--html")
        out_html = args[i + 1]
        del args[i:i + 2]
    projects = args or [os.environ.get("CLAUDE_PROJECT_DIR", ".")]
    data = aggregate(*load(projects))
    if out_html:
        with open(out_html, "w") as f:
            f.write(html_page(*data))
        print(f"HTML rapor: {out_html}")
    else:
        print(markdown(*data, short=short))


if __name__ == "__main__":
    main(sys.argv[1:])
