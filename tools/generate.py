#!/usr/bin/env python3
"""Generate the Python and TypeScript SDK sources from ``spec/openapi.json``.

Stdlib only. Run from anywhere:

    python tools/generate.py           # rewrite generated files
    python tools/generate.py --check   # exit 1 if any generated file is stale

What is generated (everything carries an AUTO-GENERATED header):

* ``python/src/scrapercompany/types.py``       TypedDicts + enum aliases for every schema
* ``python/src/scrapercompany/_resources.py``  sync + async resource classes (one method per operation)
* ``typescript/src/generated/types.ts``        interfaces + type aliases
* ``typescript/src/generated/resources.ts``    resource classes
* ``fixtures/manifest.json`` + ``fixtures/responses/*.json``  contract-test fixtures built from the
  spec's own request/response examples
* the method tables between ``<!-- BEGIN:methods -->`` markers in the READMEs

The hand-written layer (transport, retries, errors, response wrapper) lives next to
these files and is never touched here. Naming comes from ``tools/sdk_config.py``.
"""

from __future__ import annotations

import argparse
import json
import keyword
import re
import sys
import textwrap
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sdk_config as cfg  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SPEC_PATH = ROOT / "spec" / "openapi.json"

PY_TYPES = ROOT / "python/src/scrapercompany/types.py"
PY_RESOURCES = ROOT / "python/src/scrapercompany/_resources.py"
TS_TYPES = ROOT / "typescript/src/generated/types.ts"
TS_RESOURCES = ROOT / "typescript/src/generated/resources.ts"
MANIFEST = ROOT / "fixtures/manifest.json"
RESPONSES_DIR = ROOT / "fixtures/responses"
ERRORS_FIXTURE = ROOT / "fixtures/errors.json"
SPEC_GAPS = ROOT / "docs/SPEC_GAPS.md"
README_TARGETS = {
    "python": ROOT / "python/README.md",
    "typescript": ROOT / "typescript/README.md",
}

# Error payload schemas: non-2xx responses raise exceptions, so these never appear
# as return types and would only clash with the exception class names.
EXCLUDED_SCHEMAS = {"ErrorResponse", "HTTPValidationError", "ValidationError"}

HEADER = "AUTO-GENERATED from spec/openapi.json by tools/generate.py. Do not edit by hand."
HTTP_METHODS = ("get", "post", "put", "patch", "delete")


# --------------------------------------------------------------------------------------
# naming helpers
# --------------------------------------------------------------------------------------


def pascal(s: str) -> str:
    parts = re.split(r"[^0-9A-Za-z]+", s)
    return "".join(p[:1].upper() + p[1:] for p in parts if p)


def camel(s: str) -> str:
    p = pascal(s)
    return p[:1].lower() + p[1:]


def is_ident(s: str) -> bool:
    return bool(re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", s)) and not keyword.iskeyword(s)


def one_line(s: Optional[str], limit: int = 0) -> str:
    out = re.sub(r"\s+", " ", (s or "").strip())
    if limit and len(out) > limit:
        out = out[: limit - 1].rstrip() + "…"
    return out


def first_sentence_line(s: Optional[str], limit: int = 110) -> str:
    return one_line((s or "").strip().split("\n\n")[0], limit)


# --------------------------------------------------------------------------------------
# intermediate representation
# --------------------------------------------------------------------------------------


@dataclass
class Ty:
    kind: str  # any str int num bool null list map ref enum union opt
    arg: Any = None
    fmt: Optional[str] = None


@dataclass
class Field:
    name: str
    ty: Ty
    required: bool
    desc: str = ""
    default: Any = None
    has_default: bool = False
    minimum: Any = None
    maximum: Any = None
    example: Any = None
    has_example: bool = False


@dataclass
class ObjDef:
    name: str
    fields: list[Field]
    desc: str = ""
    is_request: bool = False


@dataclass
class AliasDef:
    name: str
    ty: Ty
    desc: str = ""


@dataclass
class Param:
    name: str
    where: str  # path | query | header | body
    ty: Ty
    required: bool
    desc: str = ""
    default: Any = None
    has_default: bool = False
    example: Any = None
    has_example: bool = False
    minimum: Any = None
    maximum: Any = None


@dataclass
class Op:
    op_id: str
    http: str
    path: str
    summary: str
    description: str
    credits: int
    variable: bool
    resource: str
    method: str
    docs_slug: str
    landing: str
    params: list[Param]
    body_ref: Optional[str]
    resp: Optional[Ty]
    status: int
    auto_idem: bool
    response_example: Any
    request_example: Any = None


def ref_name(ref: str) -> str:
    return ref.rsplit("/", 1)[-1]


class Model:
    """Converts JSON-schema fragments to ``Ty`` and owns the named-type registry."""

    def __init__(self, spec: dict):
        self.spec = spec
        self.schemas: dict[str, dict] = spec["components"]["schemas"]
        self.defs: dict[str, Any] = {}  # name -> ObjDef | AliasDef (insertion order = output order)
        self.enum_aliases: dict[tuple, str] = {}  # values -> alias name
        self.enum_alias_defs: dict[str, tuple] = {}
        self.enum_counts: dict[str, int] = {}

    # -- enum aliases ---------------------------------------------------------------
    def enum_alias(self, values: tuple, field_name: str) -> str:
        if values in self.enum_aliases:
            return self.enum_aliases[values]
        base = pascal(field_name) or "Enum"
        name = base
        if name in self.enum_alias_defs or name in self.schemas:
            name = f"{base}{len(values)}"
        n = 2
        while name in self.enum_alias_defs or name in self.schemas:
            name = f"{base}{len(values)}V{n}"
            n += 1
        self.enum_aliases[values] = name
        self.enum_alias_defs[name] = values
        return name

    # -- conversion -----------------------------------------------------------------
    def conv(self, sch: dict, path_name: str, field_name: str) -> Ty:
        if "$ref" in sch:
            return Ty("ref", ref_name(sch["$ref"]))
        if "allOf" in sch:
            parts = sch["allOf"]
            if len(parts) == 1 and "$ref" in parts[0] and len(sch) <= 3:
                return Ty("ref", ref_name(parts[0]["$ref"]))
            return self.hoist_object(sch, path_name)
        for key in ("anyOf", "oneOf"):
            if key in sch:
                opts = sch[key]
                non_null = [o for o in opts if o.get("type") != "null"]
                nullable = len(non_null) < len(opts)
                if "enum" in sch:
                    vals = tuple(v for v in sch["enum"] if v is not None)
                    ty = self.enum_ty(vals, field_name, non_null)
                elif len(non_null) == 1:
                    ty = self.conv(non_null[0], path_name, field_name)
                else:
                    ty = Ty(
                        "union",
                        [self.conv(o, f"{path_name}Option{i + 1}", field_name) for i, o in enumerate(non_null)],
                    )
                return Ty("opt", ty) if nullable else ty
        t = sch.get("type")
        if isinstance(t, list):
            non_null_t = [x for x in t if x != "null"]
            nullable = len(non_null_t) < len(t)
            if len(non_null_t) == 1:
                inner = self.conv({**sch, "type": non_null_t[0]}, path_name, field_name)
            else:
                inner = Ty("union", [self.conv({**sch, "type": x}, path_name, field_name) for x in non_null_t])
            return Ty("opt", inner) if nullable else inner
        if "enum" in sch:
            raw = sch["enum"]
            nullable = None in raw
            ty = self.enum_ty(tuple(v for v in raw if v is not None), field_name, [sch])
            return Ty("opt", ty) if nullable else ty
        if t == "object" or "properties" in sch:
            if sch.get("properties"):
                return self.hoist_object(sch, path_name)
            ap = sch.get("additionalProperties")
            if isinstance(ap, dict) and ap:
                return Ty("map", self.conv(ap, f"{path_name}Value", field_name))
            return Ty("map", Ty("any"))
        if t == "array":
            items = sch.get("items")
            return Ty("list", self.conv(items, f"{path_name}Item", field_name) if items else Ty("any"))
        if t == "string":
            return Ty("str", fmt=sch.get("format"))
        if t == "integer":
            return Ty("int")
        if t == "number":
            return Ty("num")
        if t == "boolean":
            return Ty("bool")
        if t == "null":
            return Ty("null")
        return Ty("any")

    def enum_ty(self, values: tuple, field_name: str, option_schemas: list[dict]) -> Ty:
        if len(values) > cfg.ENUM_ALIAS_THRESHOLD:
            return Ty("enum", values, fmt=self.enum_alias(values, field_name))
        return Ty("enum", values)

    def merge_all_of(self, sch: dict) -> tuple[dict[str, dict], set[str], str]:
        props: dict[str, dict] = {}
        required: set[str] = set()
        desc = sch.get("description", "")
        for part in sch.get("allOf", []):
            if "$ref" in part:
                part = self.schemas[ref_name(part["$ref"])]
            if "allOf" in part:
                p, r, d = self.merge_all_of(part)
            else:
                p, r, d = part.get("properties", {}), set(part.get("required", [])), part.get("description", "")
            props.update(p)
            required |= r
            desc = desc or d
        props.update(sch.get("properties", {}))
        required |= set(sch.get("required", []))
        return props, required, desc

    def hoist_object(self, sch: dict, name: str) -> Ty:
        name = self.unique_name(name)
        self.build_object(name, sch)
        return Ty("ref", name)

    def unique_name(self, name: str) -> str:
        if name not in self.defs and name not in self.schemas:
            return name
        n = 2
        while f"{name}{n}" in self.defs or f"{name}{n}" in self.schemas:
            n += 1
        return f"{name}{n}"

    def build_object(self, name: str, sch: dict) -> ObjDef:
        if "allOf" in sch:
            props, required, desc = self.merge_all_of(sch)
        else:
            props, required, desc = sch.get("properties", {}), set(sch.get("required", [])), sch.get("description", "")
        # Reserve the name first so nested hoists see it.
        obj = ObjDef(name=name, fields=[], desc=desc)
        self.defs[name] = obj
        for pname, psch in props.items():
            ty = self.conv(psch, f"{name}{pascal(pname)}", pname)
            examples = psch.get("examples")
            obj.fields.append(
                Field(
                    name=pname,
                    ty=ty,
                    required=pname in required,
                    desc=psch.get("description", ""),
                    default=psch.get("default"),
                    has_default="default" in psch,
                    minimum=psch.get("minimum"),
                    maximum=psch.get("maximum"),
                    example=examples[0] if isinstance(examples, list) and examples else psch.get("example"),
                    has_example=bool(isinstance(examples, list) and examples) or "example" in psch,
                )
            )
        return obj

    def build_all(self) -> None:
        for name, sch in self.schemas.items():
            if name in EXCLUDED_SCHEMAS:
                continue
            desc = sch.get("description", "")
            if sch.get("properties") or "allOf" in sch:
                self.build_object(name, sch)
            elif "enum" in sch and "anyOf" not in sch and "oneOf" not in sch and isinstance(sch.get("type"), str):
                # The schema itself is the named alias; no second alias for the same list.
                self.defs[name] = AliasDef(name, Ty("enum", tuple(sch["enum"])), desc)
            else:
                self.defs[name] = AliasDef(name, self.conv(sch, name, name), desc)

    # -- reachability (which types are used as request input) -------------------------
    def refs_of(self, ty: Ty) -> set[str]:
        if ty.kind == "ref":
            return {ty.arg}
        if ty.kind in ("list", "map", "opt"):
            return self.refs_of(ty.arg)
        if ty.kind == "union":
            out: set[str] = set()
            for a in ty.arg:
                out |= self.refs_of(a)
            return out
        return set()

    def mark_requests(self, roots: set[str]) -> None:
        seen: set[str] = set()
        stack = list(roots)
        while stack:
            n = stack.pop()
            if n in seen or n not in self.defs:
                continue
            seen.add(n)
            d = self.defs[n]
            if isinstance(d, ObjDef):
                d.is_request = True
                for f in d.fields:
                    stack.extend(self.refs_of(f.ty))
            else:
                stack.extend(self.refs_of(d.ty))


# --------------------------------------------------------------------------------------
# operations
# --------------------------------------------------------------------------------------


def example_for(field_or_param: Any, ty: Ty) -> Any:
    if field_or_param.has_example:
        return field_or_param.example
    if field_or_param.has_default and field_or_param.default is not None:
        return field_or_param.default
    return cfg.FIXTURE_FALLBACKS.get(field_or_param.name)


def load_ops(model: Model) -> list[Op]:
    spec = model.spec
    ops: list[Op] = []
    seen_ids: set[str] = set()
    for path, item in spec["paths"].items():
        for http in HTTP_METHODS:
            if http not in item:
                continue
            o = item[http]
            op_id = o["operationId"]
            seen_ids.add(op_id)
            if op_id not in cfg.OPERATIONS:
                raise SystemExit(
                    f"operation {op_id} ({http.upper()} {path}) is not in tools/sdk_config.py OPERATIONS: "
                    "choose a resource and method name for it"
                )
            conf = cfg.OPERATIONS[op_id]
            resource, method, slug = conf[:3]
            landing = conf[3] if len(conf) > 3 else cfg.RESOURCES[resource]["landing"]
            params: list[Param] = []
            for p in o.get("parameters", []):
                sch = p.get("schema", {})
                ty = model.conv(sch, f"{pascal(op_id)}{pascal(p['name'])}", p["name"])
                ex = sch.get("examples")
                params.append(
                    Param(
                        name=p["name"],
                        where=p["in"],
                        ty=ty,
                        required=bool(p.get("required")),
                        desc=p.get("description") or sch.get("description", ""),
                        default=sch.get("default"),
                        has_default="default" in sch,
                        example=ex[0] if isinstance(ex, list) and ex else p.get("example"),
                        has_example=bool(isinstance(ex, list) and ex) or "example" in p,
                        minimum=sch.get("minimum"),
                        maximum=sch.get("maximum"),
                    )
                )
            body_ref = None
            request_example = None
            rb = o.get("requestBody")
            if rb:
                body_sch = rb["content"]["application/json"]["schema"]
                body_ref = ref_name(body_sch["$ref"])
                bdef = model.defs[body_ref]
                assert isinstance(bdef, ObjDef), body_ref
                for f in bdef.fields:
                    params.append(
                        Param(
                            name=f.name,
                            where="body",
                            ty=f.ty,
                            required=f.required,
                            desc=f.desc,
                            default=f.default,
                            has_default=f.has_default,
                            example=f.example,
                            has_example=f.has_example,
                            minimum=f.minimum,
                            maximum=f.maximum,
                        )
                    )
                exs = model.schemas[body_ref].get("examples")
                if isinstance(exs, list) and exs:
                    request_example = exs[0]
            status = 200
            resp_ty: Optional[Ty] = None
            response_example = None
            for code in ("200", "201", "202"):
                if code in o["responses"]:
                    status = int(code)
                    content = o["responses"][code].get("content", {}).get("application/json", {})
                    sch = content.get("schema", {})
                    if "$ref" in sch:
                        resp_ty = Ty("ref", ref_name(sch["$ref"]))
                    response_example = content.get("example")
                    break
            ops.append(
                Op(
                    op_id=op_id,
                    http=http.upper(),
                    path=path,
                    summary=o.get("summary", ""),
                    description=o.get("description", ""),
                    credits=int(o.get("x-credits", 0)),
                    variable=bool(o.get("x-credits-variable")),
                    resource=resource,
                    method=method,
                    docs_slug=slug,
                    landing=landing,
                    params=params,
                    body_ref=body_ref,
                    resp=resp_ty,
                    status=status,
                    auto_idem=op_id in cfg.AUTO_IDEMPOTENCY,
                    response_example=response_example,
                    request_example=request_example,
                )
            )
    stale = set(cfg.OPERATIONS) - seen_ids
    if stale:
        raise SystemExit(f"tools/sdk_config.py names operations that are not in the spec: {sorted(stale)}")
    for r in {o.resource for o in ops}:
        if r not in cfg.RESOURCES:
            raise SystemExit(f"resource {r} is missing from RESOURCES in tools/sdk_config.py")
    # unique (resource, method)
    names = [(o.resource, o.method) for o in ops]
    dupes = {n for n in names if names.count(n) > 1}
    if dupes:
        raise SystemExit(f"duplicate resource/method names: {sorted(dupes)}")
    return ops


# --------------------------------------------------------------------------------------
# Python rendering
# --------------------------------------------------------------------------------------


def py_literal(v: Any) -> str:
    return json.dumps(v, ensure_ascii=False) if isinstance(v, str) else repr(v)


def py_type(ty: Ty, open_enums: bool = False, ns: Optional[str] = None) -> str:
    def name_ref(n: str) -> str:
        return f'"{n}"' if ns is None else f"{ns}.{n}"

    k = ty.kind
    if k == "any":
        return "Any"
    if k == "str":
        return "str"
    if k == "int":
        return "int"
    if k == "num":
        return "float"
    if k == "bool":
        return "bool"
    if k == "null":
        return "None"
    if k == "list":
        return f"List[{py_type(ty.arg, open_enums, ns)}]"
    if k == "map":
        return f"Dict[str, {py_type(ty.arg, open_enums, ns)}]"
    if k == "ref":
        return name_ref(ty.arg)
    if k == "enum":
        if any(isinstance(v, float) for v in ty.arg):
            return "float"  # typing.Literal cannot hold floats
        inner = name_ref(ty.fmt) if ty.fmt else "Literal[" + ", ".join(py_literal(v) for v in ty.arg) + "]"
        base = "int" if all(isinstance(v, int) and not isinstance(v, bool) for v in ty.arg) else "str"
        return f"Union[{inner}, {base}]" if open_enums else inner
    if k == "union":
        return "Union[" + ", ".join(py_type(a, open_enums, ns) for a in ty.arg) + "]"
    if k == "opt":
        return f"Optional[{py_type(ty.arg, open_enums, ns)}]"
    raise ValueError(k)


def py_param_type(p: Param) -> str:
    ty = p.ty
    inner = ty.arg if ty.kind == "opt" else ty
    t = py_type(inner, open_enums=True, ns="t")
    if p.required and ty.kind != "opt":
        return t
    return f"Optional[{t}]"


def py_comment_lines(desc: str, indent: str) -> list[str]:
    text = first_sentence_line(desc)
    return [f"{indent}# {text}"] if text else []


def render_py_enum_alias(name: str, values: tuple) -> str:
    items = ", ".join(py_literal(v) for v in values)
    lit = f"Literal[{items}]"
    if len(lit) + len(name) + 3 <= 100:
        return f"{name} = {lit}"
    wrapped = "\n    ".join(textwrap.wrap(items, width=92, break_long_words=False, break_on_hyphens=False))
    return f"{name} = Literal[\n    {wrapped},\n]"


def render_py_object(obj: ObjDef) -> str:
    def entry(f: Field, as_class: bool) -> list[str]:
        t = py_type(f.ty, open_enums=obj.is_request)
        pad = "    " if as_class else "        "
        out = py_comment_lines(f.desc, pad)
        if as_class:
            out.append(f"{pad}{f.name}: {t}")
        else:
            out.append(f"{pad}{json.dumps(f.name)}: {t},")
        return out

    req = [f for f in obj.fields if f.required]
    opt = [f for f in obj.fields if not f.required]
    functional = any(not is_ident(f.name) for f in obj.fields)
    doc = first_sentence_line(obj.desc, 200)
    docstring = f'    """{doc}"""\n\n' if doc and not functional else ""

    def part(name: str, fields: list[Field], total: bool) -> str:
        suffix = "" if total else ", total=False"
        if functional:
            body = "\n".join(line for f in fields for line in entry(f, False))
            return f"{name} = TypedDict(\n    {json.dumps(name)},\n    {{\n{body}\n    }}{suffix},\n)"
        body = "\n".join(line for f in fields for line in entry(f, True))
        return f"class {name}(TypedDict{suffix}):\n{body}"

    if not obj.fields:
        return f"class {obj.name}(TypedDict, total=False):\n{docstring}    pass"
    if req and opt:
        a, b = f"_{obj.name}Required", f"_{obj.name}Optional"
        return (
            part(a, req, True)
            + "\n\n\n"
            + part(b, opt, False)
            + "\n\n\n"
            + f"class {obj.name}({a}, {b}):\n"
            + (docstring.rstrip("\n") if docstring else '    """Response model."""')
        )
    only = req or opt
    total = bool(req)
    if functional:
        return part(obj.name, only, total)
    suffix = "" if total else ", total=False"
    body = "\n".join(line for f in only for line in entry(f, True))
    return f"class {obj.name}(TypedDict{suffix}):\n{docstring}{body}"


def indent(text: str, n: int) -> str:
    pad = " " * n
    return "\n".join(pad + line if line else line for line in text.split("\n"))


def render_py_types(model: Model) -> str:
    out = [
        f'"""Response and request models for every ScraperCompany API operation.\n\n{HEADER}\n\n'
        'These are ``TypedDict`` definitions: the SDK returns the parsed JSON as plain ``dict`` objects and\n'
        'does not validate or convert it, so the API can add fields without breaking your code. Enum-valued\n'
        "request parameters accept any ``str`` at runtime so a newly supported value never needs an SDK upgrade.\n"
        '"""\n',
        "# ruff: noqa\n# fmt: off",
        "from typing import Any, Dict, List, Literal, Optional, TypedDict, Union",
    ]
    aliases = []
    for alias_name, values in model.enum_alias_defs.items():
        aliases.append(render_py_enum_alias(alias_name, values))
    out.append("\n".join(aliases))
    bodies = []
    exported = list(model.enum_alias_defs)
    for name, d in model.defs.items():
        if isinstance(d, ObjDef):
            bodies.append(render_py_object(d))
            exported.append(name)
        else:
            bodies.append(f"{name} = {py_type(d.ty, open_enums=name.endswith('Request'))}")
            exported.append(name)
    out.append("\n\n\n".join(bodies))
    exp = ",\n".join(f"    {json.dumps(n)}" for n in exported)
    out.append(f"__all__ = [\n{exp},\n]")
    return "\n\n".join(out[:3]) + "\n\n\n" + "\n\n\n".join(out[3:]) + "\n"


def format_paragraphs(text: str, width: int) -> list[str]:
    """Wrap prose paragraphs; keep lists, tables and code lines exactly as written."""
    lines: list[str] = []
    for para in re.split(r"\n\s*\n", text.strip()):
        raw = [ln.rstrip() for ln in para.split("\n")]
        structured = any(re.match(r"^\s*(?:[-*|`]|\d+\.)", ln) for ln in raw)
        if structured:
            lines.extend(raw)
        else:
            lines.extend(textwrap.wrap(one_line(para), width=width, break_long_words=False, break_on_hyphens=False))
        lines.append("")
    while lines and lines[-1] == "":
        lines.pop()
    return lines


def py_doc_wrap(text: str, indent_: str, width: int = 96) -> list[str]:
    text = text.replace("\\", "\\\\").replace('"""', '\\"\\"\\"')
    return [indent_ + ln if ln else "" for ln in format_paragraphs(text, width - len(indent_))]


def op_docs_url(op: Op) -> str:
    return f"{cfg.SITE}/docs/reference/{op.docs_slug}"


def op_description_body(op: Op) -> str:
    """The spec description, minus a leading line that just repeats the summary."""
    return op.description.strip()


def py_arg_default_doc(p: Param) -> str:
    bits = []
    if p.has_default and p.default is not None and p.default != "":
        bits.append(f"default {json.dumps(p.default) if not isinstance(p.default, str) else repr(p.default)}")
    if p.minimum is not None or p.maximum is not None:
        lo = "" if p.minimum is None else f"{int(p.minimum) if float(p.minimum).is_integer() else p.minimum}"
        hi = "" if p.maximum is None else f"{int(p.maximum) if float(p.maximum).is_integer() else p.maximum}"
        bits.append(f"{lo}..{hi}")
    return f" ({', '.join(bits)})" if bits else ""


def render_py_method(op: Op, is_async: bool) -> str:
    path_params = [p for p in op.params if p.where == "path"]
    other = [p for p in op.params if p.where in ("query", "body")]
    required_first = [p for p in other if p.required] + [p for p in other if not p.required]
    sig = ["self"]
    for p in path_params:
        sig.append(f"{p.name}: {py_param_type(p)}")
    kw = []
    for p in required_first:
        t = py_param_type(p)
        kw.append(f"{p.name}: {t}" if p.required and not t.startswith("Optional[") else f"{p.name}: {t} = None")
    if op.auto_idem:
        kw.append("idempotency_key: Optional[str] = None")
    if kw:
        sig.append("*")
        sig.extend(kw)
    resp_t = f't.{op.resp.arg}' if op.resp else "Dict[str, Any]"
    ret = f'"ApiResponse[{resp_t}]"'
    d = "async def" if is_async else "def"
    aw = "await " if is_async else ""
    sig_text = ",\n        ".join(sig)
    sig_block = f"(\n        {sig_text},\n    )" if len(sig) > 2 else f"({', '.join(sig)})"

    # docstring
    doc: list[str] = [f'        """{op.summary}.' if not op.summary.endswith(".") else f'        """{op.summary}']
    body = op_description_body(op)
    if body:
        doc.append("")
        doc.extend(py_doc_wrap(body, "        "))
    doc.append("")
    if "Credits:" not in op.description:
        doc.append(f"        Credits: {op.credits}{'+' if op.variable else ''} per call. Failed calls are free.")
    doc.append(f"        Reference: {op_docs_url(op)}")
    args = [p for p in path_params + required_first]
    if args or op.auto_idem:
        doc.append("")
        doc.append("        Args:")
        for p in args:
            text = one_line(p.desc) + py_arg_default_doc(p)
            first, *rest = textwrap.wrap(text or p.name, width=88, break_long_words=False) or [p.name]
            doc.append(f"            {p.name}: {first}")
            doc.extend(f"                {r}" for r in rest)
        if op.auto_idem:
            doc.append(
                "            idempotency_key: Unique per logical submission; generated when omitted, and reused "
                "across automatic retries."
            )
    doc.append('        """')

    lines = [f"    {d} {op.method}{sig_block} -> {ret}:"]
    lines.extend(doc)
    path_expr = f'"{op.path}"'
    if path_params:
        path_expr = 'f"' + re.sub(r"\{(\w+)\}", lambda m: "{_quote(" + m.group(1) + ")}", op.path) + '"'
    call_args = [f'"{op.http}"', path_expr]
    pre: list[str] = []
    bodyp = [p for p in other if p.where == "body"]
    queryp = [p for p in other if p.where == "query"]
    if bodyp:
        items = "".join(f'            "{p.name}": {p.name},\n' for p in bodyp)
        pre.append(f"        body = {{\n{items}        }}")
        call_args.append("json=_drop_none(body)")
    if queryp:
        items = "".join(f'            "{p.name}": {p.name},\n' for p in queryp)
        pre.append(f"        query = {{\n{items}        }}")
        call_args.append("params=_drop_none(query)")
    if op.auto_idem:
        call_args.append("idempotency_key=idempotency_key or _new_idempotency_key()")
    lines.extend(pre)
    call = f"self._client.request({', '.join(call_args)})"
    if len(call) > 84:
        inner = ",\n            ".join(call_args)
        call = f"self._client.request(\n            {inner},\n        )"
    lines.append(f"        return {aw}{call}")
    return "\n".join(lines)


def group_ops(ops: list[Op]) -> dict[str, list[Op]]:
    by: dict[str, list[Op]] = {}
    for r in cfg.RESOURCES:
        sel = [o for o in ops if o.resource == r]
        if sel:
            by[r] = sel
    return by


def render_py_resources(ops: list[Op]) -> str:
    by = group_ops(ops)
    out = [
        f'"""Resource classes: one method per API operation.\n\n{HEADER}\n"""\n',
        "# ruff: noqa\n# fmt: off\n",
        "from __future__ import annotations\n",
        "from typing import TYPE_CHECKING, Any, Dict, List, Literal, Optional, Union\n",
        "from . import types as t\nfrom ._transport import AsyncTransport, SyncTransport\nfrom ._utils import _drop_none, _new_idempotency_key, _quote\n",
        "if TYPE_CHECKING:\n    from ._response import ApiResponse\n",
    ]
    classes = []
    for async_ in (False, True):
        for r, rops in by.items():
            cls = ("Async" if async_ else "") + pascal(r)
            meta = cfg.RESOURCES[r]
            landing = f"{cfg.SITE}{meta['landing']}" if meta["landing"] else cfg.SITE
            client_t = "AsyncTransport" if async_ else "SyncTransport"
            head = (
                f"class {cls}:\n"
                f'    """{meta["title"]}: {landing}"""\n\n'
                f"    def __init__(self, client: {client_t}) -> None:\n"
                f"        self._client = client\n"
            )
            methods = "\n\n".join(render_py_method(o, async_) for o in rops)
            classes.append(head + "\n" + methods)
    out.append("\n\n\n".join(classes))
    # attribute mixins
    for async_ in (False, True):
        mixin = "AsyncResources" if async_ else "SyncResources"
        lines = [f"class {mixin}:", '    """Namespaced resources, attached to the client."""', ""]
        client_t = "AsyncTransport" if async_ else "SyncTransport"
        for r in by:
            lines.append(f"    {r}: {('Async' if async_ else '') + pascal(r)}")
        lines += ["", f"    def _init_resources(self, client: {client_t}) -> None:"]
        for r in by:
            lines.append(f"        self.{r} = {('Async' if async_ else '') + pascal(r)}(client)")
        out.append("\n".join(lines))
    return "\n\n\n".join(out) + "\n"


# --------------------------------------------------------------------------------------
# TypeScript rendering
# --------------------------------------------------------------------------------------


def ts_key(name: str) -> str:
    return name if re.match(r"^[A-Za-z_$][A-Za-z0-9_$]*$", name) else json.dumps(name)


def ts_literal(v: Any) -> str:
    if isinstance(v, str):
        return "'" + v.replace("\\", "\\\\").replace("'", "\\'") + "'"
    if isinstance(v, bool):
        return "true" if v else "false"
    return str(v)


def ts_type(ty: Ty, open_enums: bool = False) -> str:
    k = ty.kind
    if k == "any":
        return "unknown"
    if k == "str":
        return "string"
    if k in ("int", "num"):
        return "number"
    if k == "bool":
        return "boolean"
    if k == "null":
        return "null"
    if k == "list":
        inner = ts_type(ty.arg, open_enums)
        return f"Array<{inner}>" if ("|" in inner or "&" in inner) else f"{inner}[]"
    if k == "map":
        return f"Record<string, {ts_type(ty.arg, open_enums)}>"
    if k == "ref":
        return ty.arg
    if k == "enum":
        inner = ty.fmt if ty.fmt else " | ".join(ts_literal(v) for v in ty.arg)
        if open_enums:
            numeric = all(isinstance(v, int) and not isinstance(v, bool) for v in ty.arg)
            inner += " | number" if numeric else " | (string & {})"
        return inner
    if k == "union":
        return " | ".join(ts_type(a, open_enums) for a in ty.arg)
    if k == "opt":
        return f"{ts_type(ty.arg, open_enums)} | null"
    raise ValueError(k)


def tsdoc(desc: str, extra: Optional[list[str]] = None, indent_: str = "  ") -> list[str]:
    lines = format_paragraphs((desc or "").replace("*/", "*\\/"), 96 - len(indent_)) if (desc or "").strip() else []
    if extra:
        if lines:
            lines.append("")
        lines.extend(extra)
    if not lines:
        return []
    if len(lines) == 1:
        return [f"{indent_}/** {lines[0]} */"]
    return [f"{indent_}/**", *[f"{indent_} * {ln}".rstrip() for ln in lines], f"{indent_} */"]


def ts_field_extra(f: Any) -> list[str]:
    extra = []
    if getattr(f, "has_default", False) and f.default is not None and f.default != "":
        extra.append(f"@default {json.dumps(f.default)}")
    if getattr(f, "minimum", None) is not None:
        extra.append(f"@minimum {int(f.minimum) if float(f.minimum).is_integer() else f.minimum}")
    if getattr(f, "maximum", None) is not None:
        extra.append(f"@maximum {int(f.maximum) if float(f.maximum).is_integer() else f.maximum}")
    return extra


def render_ts_object(obj: ObjDef) -> str:
    lines = tsdoc(obj.desc, indent_="")
    lines.append(f"export interface {obj.name} {{")
    for f in obj.fields:
        lines.extend(tsdoc(f.desc, ts_field_extra(f)))
        opt = "" if f.required else "?"
        lines.append(f"  {ts_key(f.name)}{opt}: {ts_type(f.ty, open_enums=obj.is_request)};")
    lines.append("}")
    return "\n".join(lines)


def render_ts_types(model: Model, ops: list[Op]) -> str:
    out = [
        f"// {HEADER}\n// biome-ignore-all lint: generated file\n// biome-ignore-all format: generated file\n"
        "/* eslint-disable */\n",
        "/** A JSON object whose shape the API spec does not describe. */\n"
        "// biome-ignore lint/suspicious/noExplicitAny: shape not described by the spec\n"
        "export type JsonObject = Record<string, any>;\n",
    ]
    aliases = []
    for alias_name, values in model.enum_alias_defs.items():
        body = " | ".join(ts_literal(v) for v in values)
        if len(body) > 90:
            aliases.append(f"export type {alias_name} =\n  | " + "\n  | ".join(ts_literal(v) for v in values) + ";")
        else:
            aliases.append(f"export type {alias_name} = {body};")
    out.append("\n".join(aliases))
    for name, d in model.defs.items():
        if isinstance(d, ObjDef):
            out.append(render_ts_object(d))
        else:
            out.append(f"export type {name} = {ts_type(d.ty, open_enums=name.endswith('Request'))};")
    # parameter interfaces for operations without a request body
    for op in ops:
        if op.body_ref:
            continue
        q = [p for p in op.params if p.where == "query"]
        if not q:
            continue
        name = ts_params_type(op)
        lines = [f"/** Query parameters for `{op.http} {op.path}`. */", f"export interface {name} {{"]
        for p in q:
            lines.extend(tsdoc(p.desc, ts_field_extra(p)))
            lines.append(f"  {ts_key(p.name)}{'' if p.required else '?'}: {ts_type(p.ty, open_enums=True)};")
        lines.append("}")
        out.append("\n".join(lines))
    return "\n\n".join(out) + "\n"


def ts_params_type(op: Op) -> Optional[str]:
    if op.body_ref:
        return op.body_ref
    if any(p.where == "query" for p in op.params):
        return f"{pascal(op.resource)}{pascal(op.method)}Params"
    return None


def render_ts_method(op: Op) -> str:
    path_params = [p for p in op.params if p.where == "path"]
    ptype = ts_params_type(op)
    others = [p for p in op.params if p.where in ("query", "body")]
    params_required = any(p.required for p in others)
    args = [f"{camel(p.name)}: string" for p in path_params]
    if ptype:
        args.append(f"params{'' if params_required else '?'}: {ptype}")
    opt_t = "RequestOptions"
    args.append(f"options?: {opt_t}")
    resp_t = op.resp.arg if op.resp else "JsonObject"
    path_expr = f"'{op.path}'"
    if path_params:
        path_expr = "`" + re.sub(r"\{(\w+)\}", lambda m: "${encodeURIComponent(" + camel(m.group(1)) + ")}", op.path) + "`"
    req_opts = []
    if op.http == "POST" and op.body_ref:
        req_opts.append("body: params")
    elif ptype:
        req_opts.append("query: params")
    if op.auto_idem:
        req_opts.append("idempotent: true")
    optstr = "{ " + ", ".join(req_opts) + " }" if req_opts else "{}"
    summary = op.summary.rstrip(".") + "."
    body = op_description_body(op)
    text = f"{summary}\n\n{body}" if body else summary
    tail = [f"@see {op_docs_url(op)}"]
    if "Credits:" not in op.description:
        tail.insert(0, f"Credits: {op.credits}{'+' if op.variable else ''} per call. Failed calls are free.")
    docl = tsdoc(text, tail, indent_="  ")
    sig = ", ".join(args)
    call = f"this.client.request<{resp_t}>('{op.http}', {path_expr}, {optstr}, options)"
    if len(f"  {camel(op.method)}({sig}): Promise<ApiResponse<{resp_t}>> {{") > 100:
        sig_block = "(\n    " + ",\n    ".join(args) + ",\n  )"
    else:
        sig_block = f"({sig})"
    lines = [
        *docl,
        f"  {camel(op.method)}{sig_block}: Promise<ApiResponse<{resp_t}>> {{",
        f"    return {call};",
        "  }",
    ]
    return "\n".join(lines)


def render_ts_resources(ops: list[Op], model: Model) -> str:
    by = group_ops(ops)
    used_types = sorted({o.resp.arg for o in ops if o.resp} | {ts_params_type(o) for o in ops if ts_params_type(o)})
    used_types = ["JsonObject", *[u for u in used_types if u != "JsonObject"]]
    out = [
        f"// {HEADER}\n// biome-ignore-all lint: generated file\n// biome-ignore-all format: generated file\n"
        "/* eslint-disable */\n",
        "import type { ApiResponse, RequestOptions, Transport } from '../core.js';\n"
        "import type {\n" + "".join(f"  {u},\n" for u in used_types) + "} from './types.js';\n",
    ]
    for r, rops in by.items():
        meta = cfg.RESOURCES[r]
        landing = f"{cfg.SITE}{meta['landing']}" if meta["landing"] else cfg.SITE
        methods = "\n\n".join(render_ts_method(o) for o in rops)
        out.append(
            f"/** {meta['title']}: {landing} */\nexport class {pascal(r)} {{\n"
            f"  constructor(private readonly client: Transport) {{}}\n\n{methods}\n}}"
        )
    lines = ["/** All resources, attached to the client as properties. */", "export class Resources {"]
    for r in by:
        lines.append(f"  readonly {camel(r)}: {pascal(r)};")
    lines += ["", "  constructor(client: Transport) {"]
    for r in by:
        lines.append(f"    this.{camel(r)} = new {pascal(r)}(client);")
    lines += ["  }", "}"]
    out.append("\n".join(lines))
    return "\n\n".join(out) + "\n"


# --------------------------------------------------------------------------------------
# fixtures
# --------------------------------------------------------------------------------------


def build_call(op: Op, model: Model) -> dict:
    path_vals: list[str] = []
    for p in op.params:
        if p.where == "path":
            v = example_for(p, p.ty)
            path_vals.append(str(v if v is not None else "example-id"))
    params: dict[str, Any] = {}
    bodyp = [p for p in op.params if p.where == "body"]
    queryp = [p for p in op.params if p.where == "query"]
    if bodyp:
        if isinstance(op.request_example, dict):
            params = {k: v for k, v in op.request_example.items() if v is not None}
        for p in bodyp:
            if p.name in params:
                continue
            v = example_for(p, p.ty)
            if v is not None and (p.required or p.has_example):
                params[p.name] = v
        missing = [p.name for p in bodyp if p.required and p.name not in params]
        if missing:
            raise SystemExit(f"{op.op_id}: no example value for required fields {missing}")
    for p in queryp:
        v = example_for(p, p.ty)
        if v is not None and (p.required or p.has_example):
            params[p.name] = v
        elif p.required:
            raise SystemExit(f"{op.op_id}: no example value for required query param {p.name}")
    return {"path": path_vals, "params": params}


def render_manifest(ops: list[Op], model: Model) -> tuple[str, dict[str, str]]:
    entries = []
    responses: dict[str, str] = {}
    for op in ops:
        call = build_call(op, model)
        path = op.path
        for p, v in zip([p for p in op.params if p.where == "path"], call["path"]):
            path = path.replace("{" + p.name + "}", v)
        has_body = bool(op.body_ref)
        entries.append(
            {
                "operation_id": op.op_id,
                "resource": op.resource,
                "python_method": op.method,
                "ts_resource": camel(op.resource),
                "ts_method": camel(op.method),
                "http_method": op.http,
                "path": path,
                "status": op.status,
                "credits": op.credits,
                "variable_credits": op.variable,
                "call": call,
                "expect_body": call["params"] if has_body else None,
                "expect_query": None if has_body else call["params"],
                "auto_idempotency": op.auto_idem,
                "response_fixture": f"responses/{op.op_id}.json",
                "typed_response": op.resp is not None,
            }
        )
        if op.response_example is None:
            raise SystemExit(f"{op.op_id}: spec has no response example")
        responses[f"{op.op_id}.json"] = json.dumps(op.response_example, indent=2, ensure_ascii=False) + "\n"
    manifest = {
        "_comment": HEADER,
        "spec_version": model.spec["info"]["version"],
        "operations": entries,
    }
    return json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", responses


def render_errors_fixture(spec: dict) -> str:
    out = {}
    for name, r in spec["components"]["responses"].items():
        content = r.get("content", {}).get("application/json", {})
        if "example" in content:
            out[name] = {"description": r.get("description", ""), "body": content["example"]}
    return json.dumps({"_comment": HEADER, "responses": out}, indent=2, ensure_ascii=False) + "\n"


# --------------------------------------------------------------------------------------
# README method tables
# --------------------------------------------------------------------------------------

BEGIN = "<!-- BEGIN:methods -->"
END = "<!-- END:methods -->"


def render_method_tables(ops: list[Op], lang: str) -> str:
    out: list[str] = [
        f"<!-- {HEADER} -->",
        "",
        "Credits are per successful call; failed calls (4xx/5xx) and empty result pages are free. "
        "`+` means the cost grows with options (see the reference page).",
        "",
    ]
    for gkey, gtitle in cfg.GROUPS:
        gops = [o for o in ops if cfg.RESOURCES[o.resource]["group"] == gkey]
        if not gops:
            continue
        out += [f"#### {gtitle}", "", "| Method | Endpoint | Credits | Page |", "|---|---|---|---|"]
        for r in cfg.RESOURCES:
            for o in [x for x in gops if x.resource == r]:
                name = o.method if lang == "python" else camel(o.method)
                res = r if lang == "python" else camel(r)
                call = f"`client.{res}.{name}()`"
                credits = f"{o.credits}{'+' if o.variable else ''}" if o.credits else "free"
                landing_url = f"{cfg.SITE}{o.landing}" if o.landing else cfg.SITE
                out.append(
                    f"| {call} | `{o.http} {o.path}` | {credits} | [{o.landing or '/'}]({landing_url}) |"
                )
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def splice_readme(path: Path, content: str) -> Optional[str]:
    if not path.exists():
        return None
    text = path.read_text()
    if BEGIN not in text or END not in text:
        return None
    head, rest = text.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{BEGIN}\n{content}{END}{tail}"


# --------------------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------------------


def relax_responses(model: Model, ops: list[Op]) -> list[tuple[str, str, str]]:
    """Make response fields optional where the spec cannot be trusted to guarantee them.

    * A nullable field the spec lists as required may simply be omitted when null, so it becomes
      optional (``X | None`` and possibly absent).
    * A top-level response field the spec lists as required but its own response example omits
      is treated as optional too: the example is the only evidence of what the API really sends.

    Returns (type, field, reason) tuples, written to docs/SPEC_GAPS.md so the spec can be fixed.
    """
    gaps: list[tuple[str, str, str]] = []
    for d in model.defs.values():
        if isinstance(d, ObjDef) and not d.is_request:
            for f in d.fields:
                if f.required and f.ty.kind == "opt":
                    f.required = False
    for op in ops:
        if not op.resp or not isinstance(op.response_example, dict):
            continue
        d = model.defs[op.resp.arg]
        if not isinstance(d, ObjDef):
            continue
        for f in d.fields:
            if f.required and f.name not in op.response_example:
                f.required = False
                gaps.append((d.name, f.name, f"{op.http} {op.path}"))
    return gaps


def render_spec_gaps(gaps: list[tuple[str, str, str]]) -> str:
    lines = [
        f"<!-- {HEADER} -->",
        "# Spec gaps found while generating the SDK",
        "",
        "These response fields are listed as `required` in `spec/openapi.json`, but the spec's own response",
        "example for the operation omits them. The SDK types them as optional so `res.data[\"field\"]` is not",
        "advertised as always present. Fix the example or the `required` list in the spec, regenerate, and",
        "the field becomes required again.",
        "",
        "| Type | Field | Operation |",
        "|---|---|---|",
    ]
    for t_, f_, o_ in sorted(set(gaps)):
        lines.append(f"| `{t_}` | `{f_}` | `{o_}` |")
    return "\n".join(lines) + "\n"


def build_outputs() -> dict[Path, str]:
    spec = json.loads(SPEC_PATH.read_text())
    model = Model(spec)
    model.build_all()
    ops = load_ops(model)  # also hoists GET param enum aliases into the registry
    model.mark_requests({o.body_ref for o in ops if o.body_ref})
    gaps = relax_responses(model, ops)
    outputs: dict[Path, str] = {}
    outputs[PY_TYPES] = render_py_types(model)
    outputs[PY_RESOURCES] = render_py_resources(ops)
    outputs[TS_TYPES] = render_ts_types(model, ops)
    outputs[TS_RESOURCES] = render_ts_resources(ops, model)
    manifest, responses = render_manifest(ops, model)
    outputs[MANIFEST] = manifest
    for fname, body in responses.items():
        outputs[RESPONSES_DIR / fname] = body
    outputs[ERRORS_FIXTURE] = render_errors_fixture(spec)
    outputs[SPEC_GAPS] = render_spec_gaps(gaps)
    # A repository may carry only one of the SDKs: skip languages whose package directory is absent.
    for lang_dir in ("python", "typescript"):
        if not (ROOT / lang_dir).is_dir():
            outputs = {p: t for p, t in outputs.items() if not p.is_relative_to(ROOT / lang_dir)}
    for lang, path in README_TARGETS.items():
        if not path.parent.is_dir():
            continue
        spliced = splice_readme(path, render_method_tables(ops, lang))
        if spliced is not None:
            outputs[path] = spliced
    return outputs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="fail if generated files are out of date")
    args = ap.parse_args()
    outputs = build_outputs()
    stale: list[Path] = []
    for path, text in outputs.items():
        current = path.read_text() if path.exists() else None
        if current != text:
            stale.append(path)
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
    # remove fixtures for operations that no longer exist
    if RESPONSES_DIR.exists():
        expected = {p for p in outputs if p.parent == RESPONSES_DIR}
        for f in RESPONSES_DIR.glob("*.json"):
            if f not in expected:
                stale.append(f)
                if not args.check:
                    f.unlink()
    if args.check:
        if stale:
            print("generated files are out of date; run: python tools/generate.py", file=sys.stderr)
            for p in stale:
                print(f"  {p.relative_to(ROOT)}", file=sys.stderr)
            return 1
        print(f"ok: {len(outputs)} generated files are up to date")
        return 0
    print(f"wrote {len(stale)} of {len(outputs)} generated files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
