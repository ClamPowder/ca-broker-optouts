#!/usr/bin/env python3
"""Build dist/brokers.json from data/brokers.yaml, folding in status/links.json."""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent


def load() -> list[dict]:
    brokers = yaml.safe_load((ROOT / "data" / "brokers.yaml").read_text(encoding="utf-8"))["brokers"]
    for b in brokers:
        if isinstance(b.get("verified"), date):
            b["verified"] = b["verified"].isoformat()
        b["domains"] = [d.lower().removeprefix("www.") for d in b.get("domains", [])]
    return brokers


def build() -> dict:
    links_path = ROOT / "status" / "links.json"
    links = json.loads(links_path.read_text()) if links_path.exists() else {}
    brokers = load()
    for b in brokers:
        st = links.get(b.get("url", ""))
        if st:
            b["link"] = {k: st[k] for k in ("status", "checked", "final_url") if k in st}
    brokers.sort(key=lambda b: (b["category"], b["id"]))
    return {"version": 1, "count": len(brokers), "brokers": brokers}


def main() -> None:
    out = build()
    (ROOT / "dist").mkdir(exist_ok=True)
    (ROOT / "dist" / "brokers.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"built {out['count']} brokers")


if __name__ == "__main__":
    main()
