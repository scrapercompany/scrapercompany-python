#!/usr/bin/env python3
"""Refresh spec/openapi.json from the live API docs.

    python tools/fetch_spec.py           # download, rewrite spec/openapi.json, print a summary
    python tools/fetch_spec.py --check   # exit 1 if the live spec differs from the snapshot (CI drift check)

After refreshing, run ``python tools/generate.py`` and review the diff.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

URL = "https://scrapercompany.com/openapi.json"
SNAPSHOT = Path(__file__).resolve().parent.parent / "spec" / "openapi.json"


def fetch() -> dict:
    req = urllib.request.Request(URL, headers={"User-Agent": "scrapercompany-spec-sync"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def canonical(spec: dict) -> str:
    return json.dumps(spec, indent=2, ensure_ascii=False) + "\n"


def operations(spec: dict) -> set[str]:
    return {
        o["operationId"]
        for item in spec["paths"].values()
        for verb, o in item.items()
        if verb in ("get", "post", "put", "patch", "delete")
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="fail if the live spec differs from the snapshot")
    args = ap.parse_args()
    live = fetch()
    text = canonical(live)
    old = json.loads(SNAPSHOT.read_text()) if SNAPSHOT.exists() else {"paths": {}}
    added, removed = sorted(operations(live) - operations(old)), sorted(operations(old) - operations(live))
    same = SNAPSHOT.exists() and SNAPSHOT.read_text() == text
    if args.check:
        if same:
            print(f"ok: spec/openapi.json matches {URL}")
            return 0
        print(f"spec/openapi.json is out of date with {URL}", file=sys.stderr)
        print(f"  operations added: {added or 'none'}; removed: {removed or 'none'}", file=sys.stderr)
        print("  run: python tools/fetch_spec.py && python tools/generate.py", file=sys.stderr)
        return 1
    SNAPSHOT.write_text(text)
    print(f"{'unchanged' if same else 'updated'} {SNAPSHOT.name} (sha256 of canonical form: {hashlib.sha256(text.encode()).hexdigest()[:16]})")
    print(f"operations added: {added or 'none'}; removed: {removed or 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
