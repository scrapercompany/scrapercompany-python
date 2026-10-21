#!/usr/bin/env bash
# Build the wheel, install it into a throwaway environment and run the smoke test against
# tools/fake_api.py over real HTTP. Usage: tools/smoke/run.sh
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
WORK="$(mktemp -d)"
trap 'kill "${SERVER_PID:-}" 2>/dev/null || true; rm -rf "$WORK"' EXIT

echo "== build python"
(cd "$ROOT/python" && rm -rf dist && uv build --out-dir dist >/dev/null)
uv venv "$WORK/py" -q
uv pip install -q --python "$WORK/py/bin/python" "$ROOT"/python/dist/scrapercompany-*.whl

echo "== start fake API"
python3 "$ROOT/tools/fake_api.py" >"$WORK/port" &
SERVER_PID=$!
disown
for _ in $(seq 1 50); do [ -s "$WORK/port" ] && break; sleep 0.1; done
export SMOKE_BASE_URL="http://127.0.0.1:$(cat "$WORK/port")"

cd "$WORK"
"$WORK/py/bin/python" -W error "$ROOT/tools/smoke/smoke.py"
