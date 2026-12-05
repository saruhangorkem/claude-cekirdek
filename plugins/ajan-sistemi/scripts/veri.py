#!/usr/bin/env python3
"""Small CLI the agents call to read/write their per-project learning data.

  veri.py --veri DIR ders <agent> "<one-line lesson>"     add a lesson to an agent
  veri.py --veri DIR dersler <agent>                        print an agent's lessons
  veri.py --veri DIR degerlendirme '<json>'                 append a judge verdict
  veri.py --veri DIR tur-bitti                              mark an improvement cycle as done today

DIR is the project's data directory; the SubagentStart hook hands each agent the exact command.
"""
import json
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ortak  # noqa: E402


def main(argv):
    if len(argv) < 3 or argv[0] != "--veri":
        print(__doc__)
        return 2
    pdata, cmd, rest = argv[1], argv[2], argv[3:]
    os.makedirs(pdata, exist_ok=True)
    if cmd == "ders" and len(rest) >= 2:
        print(ortak.add_lesson(pdata, rest[0], " ".join(rest[1:])))
    elif cmd == "dersler" and rest:
        print("\n".join(ortak.read_lessons(pdata, rest[0])) or "henüz ders yok")
    elif cmd == "degerlendirme" and rest:
        try:
            v = json.loads(" ".join(rest))
        except ValueError as e:
            print(f"geçersiz JSON: {e}")
            return 1
        v.setdefault("tarih", date.today().isoformat())
        v["ajan"] = ortak.short_agent(v.get("ajan"))
        with open(os.path.join(pdata, "degerlendirmeler.jsonl"), "a") as f:
            f.write(json.dumps(v, ensure_ascii=False) + "\n")
        print("değerlendirme kaydedildi")
    elif cmd == "tur-bitti":
        with open(os.path.join(pdata, "son-tur"), "w") as f:
            f.write(date.today().isoformat() + "\n")
        print("gelişim turu kaydedildi")
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
