import json
from pathlib import Path

import build
import validate

ROOT = Path(__file__).resolve().parent.parent


def test_dist_matches_source():
    assert json.loads((ROOT / "dist" / "brokers.json").read_text(encoding="utf-8")) == build.build()


def test_no_problems():
    assert validate.problems(build.build()) == []


def test_every_entry_has_a_way_out():
    for b in build.build()["brokers"]:
        assert b.get("url") or b.get("email") or b.get("phone"), b["id"]


def test_validator_catches_bad_records():
    bad = {"brokers": [
        {"id": "a", "name": "A", "category": "people_search", "domains": ["a.ca"], "method": "email",
         "source": "https://a.ca", "verified": None},
        {"id": "b", "name": "B", "category": "people_search", "domains": ["a.ca"], "method": "form",
         "url": "https://b.ca", "covers": ["nope"], "source": "https://b.ca", "verified": None},
    ]}
    errs = validate.problems(bad)
    assert any("needs email" in e for e in errs)
    assert any("already used" in e for e in errs)
    assert any("unknown id nope" in e for e in errs)
