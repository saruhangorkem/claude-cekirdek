#!/usr/bin/env python3
"""SessionStart + SubagentStart hook: inject context so the system works without touching the repo.

SessionStart  -> the routing/quality rules (kurallar.md) plus this project's data paths.
SubagentStart -> the agent's lessons learned in this project plus the exact commands it may use
                 to record new lessons or verdicts. Built-in agents are skipped.
"""
import json
import os
import sys
from datetime import date, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ortak  # noqa: E402


def q(path):
    return '"' + path.replace('"', '\\"') + '"'


def session_context(proj, pdata, root):
    with open(os.path.join(root, "kurallar.md")) as f:
        rules = f.read().strip()
    last = None
    try:
        with open(os.path.join(pdata, "son-tur")) as f:
            last = datetime.strptime(f.read().strip(), "%Y-%m-%d").date()
    except (OSError, ValueError):
        pass
    due = last is None or (date.today() - last).days >= 7
    cycle = (f"son tur {last.isoformat()}" if last else "hiç yapılmadı") + (
        " → zamanı geldi: bu oturumda büyük bir iş bitince gelistirici'yi arka planda çalıştır." if due else "")
    return (f"{rules}\n\n# Bu oturum\n- Proje: {ortak.project_name(proj)}\n"
            f"- Öğrenme verisi (repo dışında, sadece bu bilgisayarda): {pdata}\n"
            f"- Gelişim turu: {cycle}\n")


def agent_context(agent, pdata, root):
    veri = f"python3 {q(os.path.join(root, 'scripts', 'veri.py'))} --veri {q(pdata)}"
    lessons = ortak.read_lessons(pdata, agent)
    parts = [f"# Bu projede öğrendiğin dersler ({agent})",
             "\n".join(lessons) if lessons else "Henüz ders yok.",
             "Bunları uygula. İş sonunda bu projede tekrar işe yarayacak yeni bir ders öğrendiysen tek satırla kaydet:",
             f"`{veri} ders {agent} \"<ders>\"`"]
    if agent == "yargic":
        parts += ["", "# Yargıç kayıt komutları",
                  f"- Her değerlendirme: `{veri} degerlendirme '{{\"ajan\":\"<değerlendirilen>\",\"is\":\"<5-8 kelime>\",\"puan\":N,\"sonuc\":\"GEÇTİ|KALDI\",\"ders\":\"<tek cümle ya da boş>\"}}'`",
                  f"- Aynı ajanda tekrar eden hata: `{veri} ders <değerlendirilen-ajan> \"Yargıç dersi: <kural>\"`",
                  f"- Geçmiş kararlar: `tail -n 20 {q(os.path.join(pdata, 'degerlendirmeler.jsonl'))}`"]
    if agent == "gelistirici":
        rapor = f"python3 {q(os.path.join(root, 'scripts', 'olcum-rapor.py'))} --proje-veri {q(pdata)} --ozet"
        parts += ["", "# Gelişim turu yolları",
                  f"- Ölçüm özeti: `{rapor}`",
                  f"- Yargıç kararları: `tail -n 50 {q(os.path.join(pdata, 'degerlendirmeler.jsonl'))}`",
                  f"- Ajan dersleri: `ls {q(os.path.join(pdata, 'dersler'))}` ve gerekirse `{veri} dersler <ajan>`",
                  f"- Öneri dosyası (en üste yeni bölüm ekle): {os.path.join(pdata, 'oneriler.md')}",
                  f"- Tur bitince: `{veri} tur-bitti`"]
    return "\n".join(parts)


def main():
    inp = ortak.read_json_stdin() or {}
    proj = ortak.project_dir(inp)
    pdata = ortak.project_data(proj)
    root = ortak.plugin_root()
    event = inp.get("hook_event_name")
    if event == "SessionStart":
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart",
                                                 "additionalContext": session_context(proj, pdata, root)}},
                         ensure_ascii=False))
    elif event == "SubagentStart":
        agent_type = inp.get("agent_type") or ""
        if agent_type in ortak.BUILTIN_AGENTS:
            return
        agent = ortak.short_agent(agent_type)
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "SubagentStart",
                                                 "additionalContext": agent_context(agent, pdata, root)}},
                         ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
