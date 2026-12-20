#!/usr/bin/env python3
"""Validate dist/brokers.json against the schema plus cross-record rules. Exit 1 on any problem."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent


def problems(data: dict) -> list[str]:
    schema = json.loads((ROOT / "schema" / "broker.schema.json").read_text())
    v = Draft202012Validator(schema, format_checker=FormatChecker())
    errs: list[str] = []
    ids: set[str] = set()
    domains: dict[str, tuple] = {}
    for b in data["brokers"]:
        bid = b.get("id", "?")
        errs += [f"{bid}: {e.message}" for e in v.iter_errors(b)]
        if bid in ids:
            errs.append(f"{bid}: duplicate id")
        ids.add(bid)
        for d in b.get("domains", []):
            other = domains.get(d)
            if other and (other[1] is None or other[1] != b.get("parent")):  # one company may list several opt-outs on its domain
                errs.append(f"{bid}: domain {d} already used by {other[0]}")
            domains.setdefault(d, (bid, b.get("parent")))
        m = b.get("method")
        if m == "form" and not b.get("url"):
            errs.append(f"{bid}: method form needs url")
        if m == "email" and not b.get("email"):
            errs.append(f"{bid}: method email needs email")
        if m in ("mail", "phone", "carrier", "in_person", "none") and not (b.get("url") or b.get("phone")):
            errs.append(f"{bid}: needs a url or phone telling people how")
    for b in data["brokers"]:
        for c in b.get("covers", []):
            if c not in ids:
                errs.append(f"{b['id']}: covers unknown id {c}")
    return errs


def main() -> int:
    data = json.loads((ROOT / "dist" / "brokers.json").read_text(encoding="utf-8"))
    errs = problems(data)
    for e in errs:
        print(e)
    print(f"{data['count']} brokers, {len(errs)} problems")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
