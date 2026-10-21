# Developing the Python SDK

## Layout

| Path | What it is | Edit by hand? |
|---|---|---|
| `spec/openapi.json` | Snapshot of `https://scrapercompany.com/openapi.json` | No: `python tools/fetch_spec.py` |
| `tools/sdk_config.py` | Where each operation lives (`client.<resource>.<method>`), docs slugs, landing pages | **Yes** |
| `tools/generate.py` | Spec → Python models and resource classes, fixtures, README method tables (it skips a language whose directory is absent) | Yes (it is the generator) |
| `python/src/scrapercompany/types.py`, `_resources.py` | Generated | No |
| `python/src/scrapercompany/_client.py`, `_errors.py`, `_retry.py`, `_response.py`, `_transport.py`, `_utils.py` | The hand-written client | Yes |
| `fixtures/` | Contract-test fixtures from the spec's examples | No: generated |
| `docs/SPEC_GAPS.md` | Spec problems the generator worked around | No: generated |

Everything generated carries an `AUTO-GENERATED` header, and CI fails if it is stale (`python tools/generate.py --check`).

## Setup

```bash
# Python 3.9+ (developed on 3.12)
cd python && uv venv && uv pip install -e . pytest pytest-asyncio ruff mypy build twine
```

## The loop

```bash
python tools/generate.py                       # after touching the spec, sdk_config.py or generate.py
(cd python && .venv/bin/ruff check . && .venv/bin/ruff format --check . && .venv/bin/mypy && .venv/bin/python -m pytest)
tools/smoke/run.sh                             # build the wheel, install it, talk to a fake API over HTTP
python tools/check_links.py                    # every scrapercompany.com link resolves (needs network)
```

## When the API changes

1. `python tools/fetch_spec.py` (it prints operations added/removed).
2. If it names a new operation, `python tools/generate.py` stops and asks you to add it to `OPERATIONS` in `tools/sdk_config.py`: pick a resource and method name and the docs slug (`https://scrapercompany.com/docs/reference/<slug>`).
3. `python tools/generate.py`, then read `git diff` of the generated files and `docs/SPEC_GAPS.md`.
4. Run the loop above. The contract tests cover every operation in the spec, so a new one without a fixture example fails loudly.
5. Update `python/CHANGELOG.md`, bump versions if releasing (see [RELEASING.md](../RELEASING.md)).

The weekly `spec-drift` workflow fails when the live spec differs from the snapshot, which is the reminder to do this.

## How the tests work

- **Contract tests** (`python/tests/test_contract.py`): for every operation in the spec, call the generated method with the spec's own request example against a recorded response (the spec's response example), and assert the verb, path, body or query, auth header, returned data and credit headers. Python also runs each one through the async client. No network and no real API keys: all HTTP is an in-memory transport.
- **Behaviour tests**: error mapping per status (using the spec's error examples), retry/backoff (injected sleep or fake timers), idempotency keys, timeouts, environment variables, `with_options`.
- **README tests**: the README code blocks run against the fixtures (executed), and every `client.x.y()` the README mentions must exist.
- **Smoke test** (`tools/smoke/run.sh`): builds the wheel, installs it into a scratch environment and runs them against `tools/fake_api.py` over real HTTP, including a 429-then-200 retry, a body cut off after the headers (must not be retried) and a 308 (must not be followed).
- **Type tests**: `mypy --strict` over the generated code.

## Conventions

- Parameter and field names are the API's own (snake_case) in both languages, so the API reference applies one-to-one. Method names are snake_case, from `tools/sdk_config.py`. The Node.js SDK (`scrapercompany/scrapercompany-node`) uses the same generator and config: when you add an operation here, add it there too.
- The SDKs do not validate requests or responses; the server owns validation. `None`/`undefined` arguments are dropped so server defaults apply, and enum parameters accept any string.
- Hand-written code stays small and boring; anything derivable from the spec belongs in the generator.
