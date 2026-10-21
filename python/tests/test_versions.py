"""The version is declared once and read by the build; check it is a valid release string."""

from __future__ import annotations

import re
from pathlib import Path

from scrapercompany import __version__

ROOT = Path(__file__).resolve().parents[1]


def test_version_is_semver() -> None:
    assert re.fullmatch(r"\d+\.\d+\.\d+(?:[.-]?(?:a|b|rc|dev)\d*)?", __version__)


def test_changelog_mentions_version() -> None:
    assert f"[{__version__}]" in (ROOT / "CHANGELOG.md").read_text()
