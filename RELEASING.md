# Releasing

The package has not been published yet. `scrapercompany` was unclaimed on PyPI when this repository was created; re-check before the first release.

## Before the first release

| Item | Why |
|---|---|
| A PyPI account for ScraperCompany with 2FA (https://pypi.org/account/register/) | Owns the `scrapercompany` project |
| Trusted publishing (recommended) or an API token | On PyPI add a *pending publisher*: project `scrapercompany`, owner `scrapercompany`, repository `scrapercompany-python`, workflow `publish.yml`, environment `pypi`. Then add a workflow with `permissions: id-token: write` that builds `python/` and runs `pypa/gh-action-pypi-publish`. No stored token needed. |
| This repository public | The package metadata links here; a private repository 404s for users. |

Keep tokens out of the repository, shell history and CI logs.

## Every release

```bash
# 1. Name still free? (first release only; 404 = free)
curl -s -o /dev/null -w "pypi %{http_code}\n" https://pypi.org/pypi/scrapercompany/json

# 2. Refresh from the live spec and regenerate, then review the diff
python tools/fetch_spec.py && python tools/generate.py && git diff --stat

# 3. Bump python/src/scrapercompany/_version.py and date the entry in python/CHANGELOG.md

# 4. Everything green?
python tools/generate.py --check
(cd python && uv sync --group dev && uv run ruff check . && uv run ruff format --check . && uv run mypy && uv run pytest)
tools/smoke/run.sh
python tools/check_links.py

# 5. Build and check
cd python && rm -rf dist && uv build && uvx twine check dist/*
tar tzf dist/*.tar.gz        # make sure only the package files are in the sdist

# 6. Upload (PyPI never accepts the same version twice)
uvx twine upload dist/*      # or via the trusted-publishing workflow
git tag vX.Y.Z && git push --tags
```
