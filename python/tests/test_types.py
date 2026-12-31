"""The generated TypedDicts agree with the spec's own response examples."""

from __future__ import annotations

import json
from typing import Any, Dict

import pytest

from scrapercompany import types as t

from .conftest import FIXTURES, OPERATIONS

SPEC = json.loads((FIXTURES.parent / "spec" / "openapi.json").read_text())


def response_schema_name(op_id: str) -> Any:
    for item in SPEC["paths"].values():
        for verb, o in item.items():
            if verb in ("get", "post", "put", "patch", "delete") and o["operationId"] == op_id:
                for code in ("200", "201", "202"):
                    if code in o["responses"]:
                        schema = o["responses"][code]["content"]["application/json"]["schema"]
                        return schema.get("$ref", "").rsplit("/", 1)[-1] or None
    return None


TYPED = [(o, response_schema_name(o["operation_id"])) for o in OPERATIONS]
TYPED = [(o, name) for o, name in TYPED if name]


@pytest.mark.parametrize(("op", "name"), TYPED, ids=lambda x: x if isinstance(x, str) else x["operation_id"])
def test_response_example_has_every_required_key(op: Dict[str, Any], name: str) -> None:
    typed = getattr(t, name)
    example = json.loads((FIXTURES / op["response_fixture"]).read_text())
    missing = typed.__required_keys__ - set(example)
    assert not missing, f"{name}: spec example lacks required keys {sorted(missing)}"


def test_every_exported_name_exists() -> None:
    assert all(hasattr(t, n) for n in t.__all__)
