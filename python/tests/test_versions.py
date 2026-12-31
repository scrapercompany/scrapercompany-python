"""The version lives in _version.py (and matches package.json when present)."""

from __future__ import annotations

import json
import re
from pathlib import Path

from scrapercompany import __version__

ROOT = Path(__file__).resolve().parents[2]


def test_version_is_consistent() -> None:
    assert re.match(r"^\d+\.\d+\.\d+", __version__)
    pkg_path = ROOT / "typescript" / "package.json"
    if pkg_path.exists():
        package = json.loads(pkg_path.read_text())
        ts_const = re.search(r"VERSION = '([^']+)'", (ROOT / "typescript" / "src" / "version.ts").read_text())
        assert ts_const is not None
        assert package["version"] == ts_const.group(1) == __version__
