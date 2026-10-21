#!/usr/bin/env python3
"""Check that every scrapercompany.com URL the SDK links to resolves (needs network).

Covers the landing pages and docs reference pages in tools/sdk_config.py and every
https://scrapercompany.com URL written in the READMEs and docs.
"""

from __future__ import annotations

import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sdk_config as cfg  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def urls() -> set[str]:
    found = {f"{cfg.SITE}{r['landing']}" for r in cfg.RESOURCES.values() if r["landing"]}
    found.add(f"{cfg.SITE}{cfg.HOTEL_REVIEWS_LANDING}")
    found |= {f"{cfg.SITE}/docs/reference/{op[2]}" for op in cfg.OPERATIONS.values()}
    for path in [*ROOT.glob("*.md"), *ROOT.glob("*/README.md"), *ROOT.glob("docs/*.md")]:
        found |= set(re.findall(r"https://(?:www\.)?(?:scrapercompany\.com|status\.scrapercompany\.com)[^\s)>\]\"'`<]*", path.read_text()))
    pyproject_path = ROOT / "python/pyproject.toml"
    if pyproject_path.exists():
        pyproject = pyproject_path.read_text()
        found |= set(re.findall(r"https://(?:scrapercompany\.com|status\.scrapercompany\.com)[^\s\"]*", pyproject))
    return {u.rstrip(".,/") for u in found}


def check(url: str) -> tuple[str, int | str]:
    req = urllib.request.Request(url, headers={"User-Agent": "scrapercompany-link-check"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return url, r.status
    except urllib.error.HTTPError as e:
        return url, e.code
    except Exception as e:  # noqa: BLE001
        return url, f"{type(e).__name__}: {e}"


def main() -> int:
    targets = sorted(urls())
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(check, targets))
    bad = [(u, s) for u, s in results if s != 200]
    for u, s in bad:
        print(f"{s}  {u}")
    print(f"{len(results) - len(bad)}/{len(results)} URLs OK")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
