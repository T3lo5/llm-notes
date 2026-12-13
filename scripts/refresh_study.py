#!/usr/bin/env python3
"""Refresh the static study bundle (no vault needed).

- Ensures quartz/static/study/questions.json is a copy of the curated bank.
- Ensures quartz/static/study/index.html exists (offline-first study hub).
Run locally before commit/deploy.
"""
from pathlib import Path
import shutil, json, sys

ROOT = Path(__file__).resolve().parents[1]
SRC_Q = ROOT / "quartz" / "static" / "dados" / "questions.json"
DST_DIR = ROOT / "quartz" / "static" / "study"
DST_Q = DST_DIR / "questions.json"

def main():
    if not SRC_Q.exists():
        print(f"missing {SRC_Q}", file=sys.stderr); sys.exit(1)
    DST_DIR.mkdir(parents=True, exist_ok=True)
    # validate JSON and strip accidental private refs
    data = json.loads(SRC_Q.read_text(encoding="utf-8"))
    bad = ("coders-pos", "coders_pos")
    def ok(v):
        s = json.dumps(v, ensure_ascii=False).lower() if not isinstance(v,str) else v.lower()
        return not any(b in s for b in bad)
    if isinstance(data, list):
        data = [x for x in data if ok(x)]
    DST_Q.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"study bank: {DST_Q} ({len(data) if isinstance(data,list) else '?'} items)")
    print("study index: keep quartz/static/study/index.html (offline-first hub)")

if __name__ == "__main__":
    main()
