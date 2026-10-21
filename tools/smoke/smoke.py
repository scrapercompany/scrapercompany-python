"""Smoke test for the *installed* Python package against tools/fake_api.py (real HTTP)."""

import os
import sys

import scrapercompany as sc

base = os.environ["SMOKE_BASE_URL"]
client = sc.ScraperCompany("sk_smoke", base_url=base)

search = client.google_hotels.find_property(name="Hilton Chicago", city="Chicago")
assert search.data["matches"], search.data
assert (search.credits_charged, search.credits_remaining) == (2, 4242), search

cal = client.google_hotels.calendar(token=search.data["matches"][0]["token"], days=30)
assert cal.data["rates"] and cal.credits_charged > 0 and cal.request_id == "req_smoke", cal

try:
    sc.ScraperCompany("sk_wrong", base_url=base).markets.list()
except sc.AuthenticationError as err:
    assert err.status_code == 401 and err.request_id == "req_smoke", err
else:
    raise AssertionError("expected AuthenticationError")

flaky = client.request("GET", "/v1/_smoke/flaky", params={"id": "python"})
assert flaky.data == {"ok": True} and flaky.attempts == 2, flaky

# A response whose body is cut off after the headers arrived must not be retried (it may have been charged).
try:
    client.request("GET", "/v1/_smoke/truncated", params={"id": "python"})
except sc.APIConnectionError:
    pass
else:
    raise AssertionError("expected APIConnectionError for a truncated body")
assert client.request("GET", "/v1/_smoke/hits", params={"id": "python"}).data == {"hits": 1}

# Redirects are never followed (the key would travel with them).
try:
    client.request("GET", "/v1/_smoke/redirect")
except sc.APIStatusError as err:
    assert err.status_code == 308, err
else:
    raise AssertionError("expected APIStatusError for a redirect")

print(f"python smoke ok (scrapercompany {sc.__version__}, python {sys.version.split()[0]})")
