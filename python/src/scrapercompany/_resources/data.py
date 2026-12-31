"""Datasets, async jobs and account resource classes.

AUTO-GENERATED from spec/openapi.json by tools/generate.py. Do not edit by hand.
"""


# ruff: noqa
# fmt: off


from __future__ import annotations


from typing import TYPE_CHECKING, Any, Dict, List, Literal, Optional, Union


from .. import types as t
from .._transport import AsyncTransport, SyncTransport
from .._utils import _drop_none, _new_idempotency_key, _quote


if TYPE_CHECKING:
    from .._response import ApiResponse


class Datasets:
    """Datasets: https://scrapercompany.com/apis"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def list(self) -> "ApiResponse[Dict[str, Any]]":
        """List the datasets we keep fresh.

        Every dataset with its sources, refresh cadence, item count and the first and last day
        collected. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/datasets-list
        """
        return self._client.request("GET", "/v1/datasets")

    def get(self, name: str) -> "ApiResponse[Dict[str, Any]]":
        """One dataset: columns, freshness and a sample.

        Column documentation, freshness and the first 20 current rows. Free.

        Datasets over ``BIG_ITEMS`` omit the sample (an unfiltered scan is too slow); query
        ``/latest`` with a filter instead.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/datasets-get

        Args:
            name: name
        """
        return self._client.request("GET", f"/v1/datasets/{_quote(name)}")

    def latest(
        self,
        name: str,
        *,
        q: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        include_gone: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Current value of every item in a dataset.

        Each item's newest values with ``value_since`` (the day they last changed). One credit
        per call.

        Filter on any of the dataset's ``filters`` (listed by
        ``GET /v1/datasets/{name}``) with ``f.<column>=<value>``, an exact
        match, e.g. ``f.state=OH&f.code=70551`` on hospital-prices. Datasets
        over 250,000 items need at least one filter.

        Credits: 1 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/datasets-latest

        Args:
            name: name
            q: Substring matched against the text columns.
            limit:  (default 100, 1..1000)
            offset:  (default 0, 0..1000000)
            include_gone: Also return items missing from the newest run. (default false)
        """
        query = {
            "q": q,
            "limit": limit,
            "offset": offset,
            "include_gone": include_gone,
        }
        return self._client.request(
            "GET",
            f"/v1/datasets/{_quote(name)}/latest",
            params=_drop_none(query),
        )

    def history(
        self,
        name: str,
        *,
        item_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Every recorded change for one item.

        The item and its change-only history: one row per period its values held, with
        ``first_seen`` and ``last_seen`` days. One credit per call. Snapshot datasets (the FAA
        registry) keep no history and answer 404.

        Credits: 1 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/datasets-history

        Args:
            name: name
            item_id: item_id
        """
        query = {
            "item_id": item_id,
        }
        return self._client.request(
            "GET",
            f"/v1/datasets/{_quote(name)}/history",
            params=_drop_none(query),
        )

    def download(
        self,
        name: str,
        *,
        day: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Download the full dataset as a SQLite file.

        A signed link (valid 15 minutes) to the gzipped SQLite file: tables
        ``items`` and ``observations``, view ``latest``. Open it with sqlite3,
        DuckDB, pandas or Datasette. Snapshot datasets (the FAA registry) sell
        only the latest file: an older one could name owners since withheld.

        Credits: 500 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/datasets-download

        Args:
            name: name
            day: A past day's file, while kept: the newest 7 days and the first of each of the last 12
                months. Omit for the latest, which holds the whole history.
        """
        query = {
            "day": day,
        }
        return self._client.request(
            "GET",
            f"/v1/datasets/{_quote(name)}/download",
            params=_drop_none(query),
        )


class AsyncJobs:
    """Async jobs, destinations and schedules: https://scrapercompany.com/docs/reference"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def operations(self) -> "ApiResponse[Dict[str, Any]]":
        """Operations an account can run asynchronously.

        The allowlist: every metered operation, its operation id and cost.

        Only operations with an explicit price can be submitted asynchronously. Items are
        charged as they run, exactly as the synchronous call is.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-operations
        """
        return self._client.request("GET", "/v1/async/operations")

    def get_callback_secret(self) -> "ApiResponse[Dict[str, Any]]":
        """Read the account callback signing secret.

        The secret that signs a job callback whose URL is not a registered HTTPS webhook.

        A callback URL that matches an enabled HTTPS endpoint from `POST /v1/webhooks` is signed
        with that endpoint's secret instead. A disabled endpoint does not match. This account
        secret is created on first read and can be read again. `POST
        /v1/async/callback-secret/rotate` replaces it and keeps the previous secret signing for
        24 hours: during that window `x-scrapercompany-signature` lists both HMACs,
        comma-separated. The signature is HMAC-SHA256 of `x-scrapercompany-timestamp` + `.` +
        the raw body. Dedupe retries on `x-scrapercompany-delivery`. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-callback-secret
        """
        return self._client.request("GET", "/v1/async/callback-secret")

    def rotate_callback_secret(self) -> "ApiResponse[Dict[str, Any]]":
        """Rotate the account callback signing secret.

        Replace the account callback secret. The previous value keeps signing for 24 hours. A
        registered enabled HTTPS webhook keeps its own secret, and rotating that endpoint takes
        effect immediately. The new account secret is returned and remains readable. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-callback-secret-rotate
        """
        return self._client.request("POST", "/v1/async/callback-secret/rotate")

    def list(
        self,
        *,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List this account's recent async jobs.

        Recent jobs owned by this account, without their item bodies. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-jobs-list

        Args:
            limit: Jobs per page, newest first. (default 25, 1..100)
            cursor: The `next_cursor` from the previous page.
        """
        query = {
            "limit": limit,
            "cursor": cursor,
        }
        return self._client.request("GET", "/v1/async/jobs", params=_drop_none(query))

    def submit(
        self,
        *,
        items: Optional[List[t.AsyncJobItem]] = None,
        operation: Optional[str] = None,
        method: Optional[str] = None,
        path: Optional[str] = None,
        url: Optional[str] = None,
        body: Optional[Dict[str, Any]] = None,
        query: Optional[Dict[str, Any]] = None,
        label: Optional[str] = None,
        priority: Optional[int] = None,
        callback_url: Optional[str] = None,
        callback: Optional[t.AsyncJobCallback] = None,
        destination_id: Optional[str] = None,
        meta: Optional[Dict[str, Any]] = None,
        max_credits: Optional[int] = None,
        include_results: Optional[bool] = None,
        idempotency_key: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Submit an operation or a batch to run in the background.

        Stores the job and answers 202 at once; a stored job survives a restart on our side.

        Each item names one metered operation (`GET /v1/async/operations`) and carries that
        operation's normal JSON body. Reusing an `Idempotency-Key` with the same work returns
        the same job; the same key with different work is a 409. A callback URL is optional and
        must be public HTTPS.

        Credits: free to submit; each item is charged its own operation's cost as it runs
        (listed in `GET /v1/async/operations`). Failed and cancelled items are free

        Reference: https://scrapercompany.com/docs/reference/async-jobs-submit

        Args:
            items: One to 500 operations. Each keeps its own method, path, body, query and label. Omit when
                submitting a single operation at the top level.
            operation: Single-job shorthand: operation id or `METHOD /path`.
            method: Single-job shorthand: HTTP method for `path`.
            path: Single-job shorthand: route path such as `/v1/calendar`.
            url: Single-job shorthand for the generic scrape endpoint.
            body: Single-job shorthand: the operation's JSON body.
            query: Single-job shorthand: query-string parameters.
            label: Single-job shorthand: label returned with the item.
            priority: Queue priority from 0 (lowest) to 9 (highest). FIFO is preserved among jobs with the
                same priority. (default 5, 0..9)
            callback_url: Optional public HTTPS endpoint. A signed `async_job.completed` event is POSTed after the
                job reaches a terminal state. Verify `x-scrapercompany-signature` (HMAC-SHA256 of
                `x-scrapercompany-timestamp` + `.` + the raw body) with the enabled HTTPS webhook secret
                for this URL, or with `GET /v1/async/callback-secret` when the URL is not an enabled
                registered webhook. For 24 hours after rotating the account secret the header lists both
                HMACs, comma-separated. Dedupe on `x-scrapercompany-delivery`.
            callback: ScraperAPI-style webhook callback object. An alternative to `callback_url`.
            destination_id: Saved S3/GCS destination (`POST /v1/async/destinations`) to upload the finished job to.
                Delivery is independent of the scrape outcome.
            meta: Caller metadata echoed unchanged in status responses and webhooks. Maximum 8 KB.
            max_credits: Stop starting items once this many credits are spent or reserved. An item starts only
                when credits already spent, plus the listed price of items in flight, plus this item's
                listed price, fit under the limit. The listed price is the synchronous route cost; the
                charge is never higher. Items that do not fit are cancelled.
            include_results: When true, the completion webhook includes item response bodies if they fit in 256 KB.
                Otherwise the webhook is a summary plus `results_url`. Polling follows its own
                `include_results` query parameter. (default false)
            idempotency_key: Unique per logical submission; generated when omitted, and reused across automatic retries.
        """
        body = {
            "items": items,
            "operation": operation,
            "method": method,
            "path": path,
            "url": url,
            "body": body,
            "query": query,
            "label": label,
            "priority": priority,
            "callback_url": callback_url,
            "callback": callback,
            "destination_id": destination_id,
            "meta": meta,
            "max_credits": max_credits,
            "include_results": include_results,
        }
        return self._client.request(
            "POST",
            "/v1/async/jobs",
            json=_drop_none(body),
            idempotency_key=idempotency_key or _new_idempotency_key(),
        )

    def get(
        self,
        job_id: str,
        *,
        include_results: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Poll an async job and its per-item results.

        The job's status plus each item's own status and result.

        Results stay available until retention removes the job (seven days by default). Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-jobs-get

        Args:
            job_id: job_id
            include_results: Include each completed item's response body. Leave false for a small status-only
                response. (default false)
        """
        query = {
            "include_results": include_results,
        }
        return self._client.request(
            "GET",
            f"/v1/async/jobs/{_quote(job_id)}",
            params=_drop_none(query),
        )

    def cancel(self, job_id: str) -> "ApiResponse[Dict[str, Any]]":
        """Cancel a queued or running async job.

        Cancel queued and running items. Unfinished work is not billed.

        Credits already captured for an item that was running, or that had started and was put
        back on the queue, are returned. An item that never started is not refunded. The
        completion webhook, when configured, is still delivered. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-jobs-cancel

        Args:
            job_id: job_id
        """
        return self._client.request("DELETE", f"/v1/async/jobs/{_quote(job_id)}")

    def list_destinations(self) -> "ApiResponse[Dict[str, Any]]":
        """List saved S3/GCS destinations.

        This account's destinations; secrets are never included. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-destinations-list
        """
        return self._client.request("GET", "/v1/async/destinations")

    def create_destination(
        self,
        *,
        name: str,
        bucket: str,
        access_key_id: str,
        secret_access_key: str,
        kind: Optional[Union[Literal["s3", "gcs"], str]] = None,
        prefix: Optional[str] = None,
        region: Optional[str] = None,
        endpoint: Optional[str] = None,
        path_style: Optional[bool] = None,
        format: Optional[Union[Literal["json", "jsonl", "csv"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Save an S3 or GCS bucket for job delivery.

        Store a bucket once; jobs and schedules then reference its id.

        Credentials are encrypted at rest by the service and are never returned. For `gcs`, the
        HMAC key is used through GCS's S3-compatibility endpoint.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-destinations-create

        Args:
            name: Display name, unique per account.
            bucket: Bucket name. It must already exist and the credentials must be allowed to write to it.
            access_key_id: S3 access key id, or a GCS HMAC key id.
            secret_access_key: S3 secret access key, or a GCS HMAC secret. Stored encrypted and never returned.
            kind: `s3` for AWS/R2/B2/MinIO and any S3-compatible store; `gcs` for a Google Cloud Storage
                HMAC key (its S3-compatibility endpoint). (default 's3')
            prefix: Optional key prefix inside the bucket, for example `scrapercompany`. A job writes
                `<prefix>/async-jobs/<date>/<job_id>/manifest.json` and one gzipped object per item
                under `items/`.
            region: S3 region (ignored for GCS, which uses `auto`).
            endpoint: Optional custom S3 endpoint (R2, B2, MinIO). It must be public HTTPS: the hostname is
                resolved when the destination is saved and again on every upload, and private, loopback,
                link-local, CGNAT and cloud-metadata addresses are rejected, including after a redirect.
                GCS always uses `https://storage.googleapis.com`.
            path_style: Use path-style addressing, needed by some S3-compatible stores (MinIO, B2). GCS always
                uses virtual-host style. (default false)
            format: How each item object is encoded. `json` and `jsonl` are one gzipped JSON document per
                item; `csv` is one gzipped row. `manifest.json` lists the object keys. (default 'json')
        """
        body = {
            "name": name,
            "kind": kind,
            "bucket": bucket,
            "prefix": prefix,
            "region": region,
            "endpoint": endpoint,
            "path_style": path_style,
            "format": format,
            "access_key_id": access_key_id,
            "secret_access_key": secret_access_key,
        }
        return self._client.request("POST", "/v1/async/destinations", json=_drop_none(body))

    def get_destination(self, destination_id: str) -> "ApiResponse[Dict[str, Any]]":
        """Read a saved S3/GCS destination.

        One saved bucket for this account, with the secret access key withheld.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-destinations-get

        Args:
            destination_id: destination_id
        """
        return self._client.request("GET", f"/v1/async/destinations/{_quote(destination_id)}")

    def delete_destination(self, destination_id: str) -> "ApiResponse[Dict[str, Any]]":
        """Delete a destination.

        Delete the saved bucket. Schedules and jobs that referenced it keep running; future
        deliveries to it stop (a job already delivered keeps its object). Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-destinations-delete

        Args:
            destination_id: destination_id
        """
        return self._client.request("DELETE", f"/v1/async/destinations/{_quote(destination_id)}")

    def list_schedules(self) -> "ApiResponse[Dict[str, Any]]":
        """List async job schedules.

        This account's recurring jobs, with next/last run state. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-schedules-list
        """
        return self._client.request("GET", "/v1/async/schedules")

    def create_schedule(
        self,
        *,
        name: str,
        items: Optional[List[t.AsyncJobItem]] = None,
        operation: Optional[str] = None,
        method: Optional[str] = None,
        path: Optional[str] = None,
        url: Optional[str] = None,
        body: Optional[Dict[str, Any]] = None,
        query: Optional[Dict[str, Any]] = None,
        label: Optional[str] = None,
        priority: Optional[int] = None,
        callback_url: Optional[str] = None,
        callback: Optional[t.AsyncJobCallback] = None,
        destination_id: Optional[str] = None,
        meta: Optional[Dict[str, Any]] = None,
        max_credits: Optional[int] = None,
        include_results: Optional[bool] = None,
        cadence: Optional[Union[Literal["hourly", "every_6h", "twice_daily", "daily", "weekly", "manual"], str]] = None,
        run_hour: Optional[int] = None,
        weekday: Optional[int] = None,
        timezone: Optional[str] = None,
        enabled: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Schedule a recurring async job.

        Store a job template and cadence. Each due slot becomes a normal async job (same
        metering, retries, webhook and optional S3/GCS delivery).

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-schedules-create

        Args:
            name: Display name, unique per account.
            items: One to 500 operations. Each keeps its own method, path, body, query and label. Omit when
                submitting a single operation at the top level.
            operation: Single-job shorthand: operation id or `METHOD /path`.
            method: Single-job shorthand: HTTP method for `path`.
            path: Single-job shorthand: route path such as `/v1/calendar`.
            url: Single-job shorthand for the generic scrape endpoint.
            body: Single-job shorthand: the operation's JSON body.
            query: Single-job shorthand: query-string parameters.
            label: Single-job shorthand: label returned with the item.
            priority: Queue priority from 0 (lowest) to 9 (highest). FIFO is preserved among jobs with the
                same priority. (default 5, 0..9)
            callback_url: Optional public HTTPS endpoint. A signed `async_job.completed` event is POSTed after the
                job reaches a terminal state. Verify `x-scrapercompany-signature` (HMAC-SHA256 of
                `x-scrapercompany-timestamp` + `.` + the raw body) with the enabled HTTPS webhook secret
                for this URL, or with `GET /v1/async/callback-secret` when the URL is not an enabled
                registered webhook. For 24 hours after rotating the account secret the header lists both
                HMACs, comma-separated. Dedupe on `x-scrapercompany-delivery`.
            callback: ScraperAPI-style webhook callback object. An alternative to `callback_url`.
            destination_id: Saved S3/GCS destination (`POST /v1/async/destinations`) to upload the finished job to.
                Delivery is independent of the scrape outcome.
            meta: Caller metadata echoed unchanged in status responses and webhooks. Maximum 8 KB.
            max_credits: Stop starting items once this many credits are spent or reserved. An item starts only
                when credits already spent, plus the listed price of items in flight, plus this item's
                listed price, fit under the limit. The listed price is the synchronous route cost; the
                charge is never higher. Items that do not fit are cancelled.
            include_results: When true, the completion webhook includes item response bodies if they fit in 256 KB.
                Otherwise the webhook is a summary plus `results_url`. Polling follows its own
                `include_results` query parameter. (default false)
            cadence: How often to run. `hourly` is the fastest; `manual` creates a schedule that only `POST
                .../run` starts. Missed slots are skipped, not replayed. (default 'daily')
            run_hour: Hour of the day in `timezone` for `daily`/`weekly`; ignored by interval cadences.
                (default 0, 0..23)
            weekday: Day for `weekly`: 0 = Monday, 6 = Sunday. (default 0, 0..6)
            timezone: IANA timezone for `run_hour`/`weekday` (`America/New_York`). Interval cadences advance
                from the previous run in UTC. (default 'UTC')
            enabled: Pause a schedule (false) without deleting it. (default true)
        """
        body = {
            "items": items,
            "operation": operation,
            "method": method,
            "path": path,
            "url": url,
            "body": body,
            "query": query,
            "label": label,
            "priority": priority,
            "callback_url": callback_url,
            "callback": callback,
            "destination_id": destination_id,
            "meta": meta,
            "max_credits": max_credits,
            "include_results": include_results,
            "name": name,
            "cadence": cadence,
            "run_hour": run_hour,
            "weekday": weekday,
            "timezone": timezone,
            "enabled": enabled,
        }
        return self._client.request("POST", "/v1/async/schedules", json=_drop_none(body))

    def get_schedule(
        self,
        schedule_id: str,
        *,
        include_inputs: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read an async job schedule.

        The schedule's template, cadence, next/last run and last job. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-schedules-get

        Args:
            schedule_id: schedule_id
            include_inputs: Also return the schedule's input rows. (default false)
        """
        query = {
            "include_inputs": include_inputs,
        }
        return self._client.request(
            "GET",
            f"/v1/async/schedules/{_quote(schedule_id)}",
            params=_drop_none(query),
        )

    def update_schedule(
        self,
        schedule_id: str,
        *,
        name: str,
        items: Optional[List[t.AsyncJobItem]] = None,
        operation: Optional[str] = None,
        method: Optional[str] = None,
        path: Optional[str] = None,
        url: Optional[str] = None,
        body: Optional[Dict[str, Any]] = None,
        query: Optional[Dict[str, Any]] = None,
        label: Optional[str] = None,
        priority: Optional[int] = None,
        callback_url: Optional[str] = None,
        callback: Optional[t.AsyncJobCallback] = None,
        destination_id: Optional[str] = None,
        meta: Optional[Dict[str, Any]] = None,
        max_credits: Optional[int] = None,
        include_results: Optional[bool] = None,
        cadence: Optional[Union[Literal["hourly", "every_6h", "twice_daily", "daily", "weekly", "manual"], str]] = None,
        run_hour: Optional[int] = None,
        weekday: Optional[int] = None,
        timezone: Optional[str] = None,
        enabled: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Replace an async job schedule.

        Full replacement: send the complete schedule, as on creation. The next run is recomputed
        from now; a disabled schedule has no next run.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-schedules-update

        Args:
            schedule_id: schedule_id
            name: Display name, unique per account.
            items: One to 500 operations. Each keeps its own method, path, body, query and label. Omit when
                submitting a single operation at the top level.
            operation: Single-job shorthand: operation id or `METHOD /path`.
            method: Single-job shorthand: HTTP method for `path`.
            path: Single-job shorthand: route path such as `/v1/calendar`.
            url: Single-job shorthand for the generic scrape endpoint.
            body: Single-job shorthand: the operation's JSON body.
            query: Single-job shorthand: query-string parameters.
            label: Single-job shorthand: label returned with the item.
            priority: Queue priority from 0 (lowest) to 9 (highest). FIFO is preserved among jobs with the
                same priority. (default 5, 0..9)
            callback_url: Optional public HTTPS endpoint. A signed `async_job.completed` event is POSTed after the
                job reaches a terminal state. Verify `x-scrapercompany-signature` (HMAC-SHA256 of
                `x-scrapercompany-timestamp` + `.` + the raw body) with the enabled HTTPS webhook secret
                for this URL, or with `GET /v1/async/callback-secret` when the URL is not an enabled
                registered webhook. For 24 hours after rotating the account secret the header lists both
                HMACs, comma-separated. Dedupe on `x-scrapercompany-delivery`.
            callback: ScraperAPI-style webhook callback object. An alternative to `callback_url`.
            destination_id: Saved S3/GCS destination (`POST /v1/async/destinations`) to upload the finished job to.
                Delivery is independent of the scrape outcome.
            meta: Caller metadata echoed unchanged in status responses and webhooks. Maximum 8 KB.
            max_credits: Stop starting items once this many credits are spent or reserved. An item starts only
                when credits already spent, plus the listed price of items in flight, plus this item's
                listed price, fit under the limit. The listed price is the synchronous route cost; the
                charge is never higher. Items that do not fit are cancelled.
            include_results: When true, the completion webhook includes item response bodies if they fit in 256 KB.
                Otherwise the webhook is a summary plus `results_url`. Polling follows its own
                `include_results` query parameter. (default false)
            cadence: How often to run. `hourly` is the fastest; `manual` creates a schedule that only `POST
                .../run` starts. Missed slots are skipped, not replayed. (default 'daily')
            run_hour: Hour of the day in `timezone` for `daily`/`weekly`; ignored by interval cadences.
                (default 0, 0..23)
            weekday: Day for `weekly`: 0 = Monday, 6 = Sunday. (default 0, 0..6)
            timezone: IANA timezone for `run_hour`/`weekday` (`America/New_York`). Interval cadences advance
                from the previous run in UTC. (default 'UTC')
            enabled: Pause a schedule (false) without deleting it. (default true)
        """
        body = {
            "items": items,
            "operation": operation,
            "method": method,
            "path": path,
            "url": url,
            "body": body,
            "query": query,
            "label": label,
            "priority": priority,
            "callback_url": callback_url,
            "callback": callback,
            "destination_id": destination_id,
            "meta": meta,
            "max_credits": max_credits,
            "include_results": include_results,
            "name": name,
            "cadence": cadence,
            "run_hour": run_hour,
            "weekday": weekday,
            "timezone": timezone,
            "enabled": enabled,
        }
        return self._client.request(
            "PUT",
            f"/v1/async/schedules/{_quote(schedule_id)}",
            json=_drop_none(body),
        )

    def delete_schedule(self, schedule_id: str) -> "ApiResponse[Dict[str, Any]]":
        """Delete an async job schedule.

        Stop future runs. Jobs already created (including a running one) keep running. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-schedules-delete

        Args:
            schedule_id: schedule_id
        """
        return self._client.request("DELETE", f"/v1/async/schedules/{_quote(schedule_id)}")

    def run_schedule(self, schedule_id: str) -> "ApiResponse[Dict[str, Any]]":
        """Run a schedule now.

        Create one job from the schedule immediately, without changing the cadence. It is
        metered and delivered like any other async job. Free to submit; the items are charged as
        they run.

        Credits: free to submit; each item is charged its own operation's cost as it runs.
        Failed and cancelled items are free

        Reference: https://scrapercompany.com/docs/reference/async-schedules-run

        Args:
            schedule_id: schedule_id
        """
        return self._client.request("POST", f"/v1/async/schedules/{_quote(schedule_id)}/run")


class Markets:
    """Markets: https://scrapercompany.com/docs/reference/markets"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def list(self) -> "ApiResponse[t.MarketsResponse]":
        """List configured markets.

        The markets this deployment is configured for.

        Each entry carries the currency its rates are quoted in and whether that market's
        published rates include tax, so a caller can pick a market without hard-coding either
        fact. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/markets
        """
        return self._client.request("GET", "/v1/markets")


class Account:
    """Usage, request history and billing: https://scrapercompany.com/docs/reference/usage"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def usage(
        self,
        *,
        period: Optional[str] = None,
    ) -> "ApiResponse[t.UsageResponse]":
        """Read this API key's usage.

        Request counts, errors, bytes, and latency for the calling key only.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/usage

        Args:
            period: Aggregation window: 24 hours, 7, 30, or 90 days. (default '30d')
        """
        query = {
            "period": period,
        }
        return self._client.request("GET", "/v1/usage", params=_drop_none(query))

    def list_requests(
        self,
        *,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
        status: Optional[int] = None,
        method: Optional[str] = None,
        path: Optional[str] = None,
    ) -> "ApiResponse[t.RequestHistoryResponse]":
        """List this API key's request history.

        Newest-first metadata with keyset pagination and optional filters.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/requests

        Args:
            limit:  (default 50, 1..200)
            cursor: Opaque `next_cursor` from the previous page.
            status: status
            method: method
            path: Exact normalized route path, such as `/v1/calendar`.
        """
        query = {
            "limit": limit,
            "cursor": cursor,
            "status": status,
            "method": method,
            "path": path,
        }
        return self._client.request("GET", "/v1/requests", params=_drop_none(query))

    def get_request(self, request_id: str) -> "ApiResponse[t.RequestRecord]":
        """Read one request-history record.

        Return 404 for missing records and records owned by another key.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/request-detail

        Args:
            request_id: request_id
        """
        return self._client.request("GET", f"/v1/requests/{_quote(request_id)}")

    def billing(self) -> "ApiResponse[t.BillingSummary]":
        """Plan, credit balance and period.

        Plan, credit balance and when the current period ends.

        The first call a new integration should make: it reports whether the key is metered at
        all, what it has left and what renews when. Free.

        Tip: every metered response also returns `x-credits-charged` and
        `x-credits-remaining` HTTP headers at no extra latency, so you do not need
        to poll `GET /v1/billing` between requests to track your balance.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/billing
        """
        return self._client.request("GET", "/v1/billing")

    def billing_ledger(
        self,
        *,
        limit: Optional[int] = None,
        before: Optional[int] = None,
    ) -> "ApiResponse[t.BillingLedger]":
        """Credit movements, newest first.

        Credit movements newest first, one page at a time.

        Each row names the route and the amount, so a bill can be reconciled
        against the calls that caused it. Paginate with `before` using the
        `next_before` value from the previous page. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/billing-ledger

        Args:
            limit:  (default 50, 1..200)
            before: Return entries with an id below this.
        """
        query = {
            "limit": limit,
            "before": before,
        }
        return self._client.request("GET", "/v1/billing/ledger", params=_drop_none(query))

    def billing_plans(self) -> "ApiResponse[t.BillingPlans]":
        """Plans and per-endpoint credit costs.

        Every plan, plus the credit cost of every endpoint.

        This is the authoritative price list — the same table that meters requests — so a caller
        can cost a workload before spending anything on it. `GET /v1` carries the same
        per-endpoint costs. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/billing-plans
        """
        return self._client.request("GET", "/v1/billing/plans")


class StoredRates:
    """Stored rates: https://scrapercompany.com/docs/reference/stored-rates"""

    def __init__(self, client: SyncTransport) -> None:
        self._client = client

    def list(
        self,
        *,
        token: str,
        start: Optional[str] = None,
        end: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.StoredRatesResponse]":
        """Read current stored rates without scraping.

        Stored-rate lookup with explicit freshness metadata.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stored-rates

        Args:
            token: Google property token whose rates have already been collected into stored rates (for
                example by a `POST /v1/jobs` batch).
            start: Inclusive first stay date.
            end: Inclusive last stay date.
            limit:  (default 500, 1..2000)
        """
        query = {
            "token": token,
            "start": start,
            "end": end,
            "limit": limit,
        }
        return self._client.request("GET", "/v1/rates/stored", params=_drop_none(query))

    def status(self) -> "ApiResponse[Dict[str, Any]]":
        """Inspect stored-rates service status.

        Operational status and record counts for the stored-rates service.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/storage-status
        """
        return self._client.request("GET", "/v1/storage/status")


class AsyncDatasets:
    """Datasets: https://scrapercompany.com/apis"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def list(self) -> "ApiResponse[Dict[str, Any]]":
        """List the datasets we keep fresh.

        Every dataset with its sources, refresh cadence, item count and the first and last day
        collected. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/datasets-list
        """
        return await self._client.request("GET", "/v1/datasets")

    async def get(self, name: str) -> "ApiResponse[Dict[str, Any]]":
        """One dataset: columns, freshness and a sample.

        Column documentation, freshness and the first 20 current rows. Free.

        Datasets over ``BIG_ITEMS`` omit the sample (an unfiltered scan is too slow); query
        ``/latest`` with a filter instead.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/datasets-get

        Args:
            name: name
        """
        return await self._client.request("GET", f"/v1/datasets/{_quote(name)}")

    async def latest(
        self,
        name: str,
        *,
        q: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        include_gone: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Current value of every item in a dataset.

        Each item's newest values with ``value_since`` (the day they last changed). One credit
        per call.

        Filter on any of the dataset's ``filters`` (listed by
        ``GET /v1/datasets/{name}``) with ``f.<column>=<value>``, an exact
        match, e.g. ``f.state=OH&f.code=70551`` on hospital-prices. Datasets
        over 250,000 items need at least one filter.

        Credits: 1 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/datasets-latest

        Args:
            name: name
            q: Substring matched against the text columns.
            limit:  (default 100, 1..1000)
            offset:  (default 0, 0..1000000)
            include_gone: Also return items missing from the newest run. (default false)
        """
        query = {
            "q": q,
            "limit": limit,
            "offset": offset,
            "include_gone": include_gone,
        }
        return await self._client.request(
            "GET",
            f"/v1/datasets/{_quote(name)}/latest",
            params=_drop_none(query),
        )

    async def history(
        self,
        name: str,
        *,
        item_id: str,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Every recorded change for one item.

        The item and its change-only history: one row per period its values held, with
        ``first_seen`` and ``last_seen`` days. One credit per call. Snapshot datasets (the FAA
        registry) keep no history and answer 404.

        Credits: 1 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/datasets-history

        Args:
            name: name
            item_id: item_id
        """
        query = {
            "item_id": item_id,
        }
        return await self._client.request(
            "GET",
            f"/v1/datasets/{_quote(name)}/history",
            params=_drop_none(query),
        )

    async def download(
        self,
        name: str,
        *,
        day: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Download the full dataset as a SQLite file.

        A signed link (valid 15 minutes) to the gzipped SQLite file: tables
        ``items`` and ``observations``, view ``latest``. Open it with sqlite3,
        DuckDB, pandas or Datasette. Snapshot datasets (the FAA registry) sell
        only the latest file: an older one could name owners since withheld.

        Credits: 500 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/datasets-download

        Args:
            name: name
            day: A past day's file, while kept: the newest 7 days and the first of each of the last 12
                months. Omit for the latest, which holds the whole history.
        """
        query = {
            "day": day,
        }
        return await self._client.request(
            "GET",
            f"/v1/datasets/{_quote(name)}/download",
            params=_drop_none(query),
        )


class AsyncAsyncJobs:
    """Async jobs, destinations and schedules: https://scrapercompany.com/docs/reference"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def operations(self) -> "ApiResponse[Dict[str, Any]]":
        """Operations an account can run asynchronously.

        The allowlist: every metered operation, its operation id and cost.

        Only operations with an explicit price can be submitted asynchronously. Items are
        charged as they run, exactly as the synchronous call is.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-operations
        """
        return await self._client.request("GET", "/v1/async/operations")

    async def get_callback_secret(self) -> "ApiResponse[Dict[str, Any]]":
        """Read the account callback signing secret.

        The secret that signs a job callback whose URL is not a registered HTTPS webhook.

        A callback URL that matches an enabled HTTPS endpoint from `POST /v1/webhooks` is signed
        with that endpoint's secret instead. A disabled endpoint does not match. This account
        secret is created on first read and can be read again. `POST
        /v1/async/callback-secret/rotate` replaces it and keeps the previous secret signing for
        24 hours: during that window `x-scrapercompany-signature` lists both HMACs,
        comma-separated. The signature is HMAC-SHA256 of `x-scrapercompany-timestamp` + `.` +
        the raw body. Dedupe retries on `x-scrapercompany-delivery`. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-callback-secret
        """
        return await self._client.request("GET", "/v1/async/callback-secret")

    async def rotate_callback_secret(self) -> "ApiResponse[Dict[str, Any]]":
        """Rotate the account callback signing secret.

        Replace the account callback secret. The previous value keeps signing for 24 hours. A
        registered enabled HTTPS webhook keeps its own secret, and rotating that endpoint takes
        effect immediately. The new account secret is returned and remains readable. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-callback-secret-rotate
        """
        return await self._client.request("POST", "/v1/async/callback-secret/rotate")

    async def list(
        self,
        *,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """List this account's recent async jobs.

        Recent jobs owned by this account, without their item bodies. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-jobs-list

        Args:
            limit: Jobs per page, newest first. (default 25, 1..100)
            cursor: The `next_cursor` from the previous page.
        """
        query = {
            "limit": limit,
            "cursor": cursor,
        }
        return await self._client.request("GET", "/v1/async/jobs", params=_drop_none(query))

    async def submit(
        self,
        *,
        items: Optional[List[t.AsyncJobItem]] = None,
        operation: Optional[str] = None,
        method: Optional[str] = None,
        path: Optional[str] = None,
        url: Optional[str] = None,
        body: Optional[Dict[str, Any]] = None,
        query: Optional[Dict[str, Any]] = None,
        label: Optional[str] = None,
        priority: Optional[int] = None,
        callback_url: Optional[str] = None,
        callback: Optional[t.AsyncJobCallback] = None,
        destination_id: Optional[str] = None,
        meta: Optional[Dict[str, Any]] = None,
        max_credits: Optional[int] = None,
        include_results: Optional[bool] = None,
        idempotency_key: Optional[str] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Submit an operation or a batch to run in the background.

        Stores the job and answers 202 at once; a stored job survives a restart on our side.

        Each item names one metered operation (`GET /v1/async/operations`) and carries that
        operation's normal JSON body. Reusing an `Idempotency-Key` with the same work returns
        the same job; the same key with different work is a 409. A callback URL is optional and
        must be public HTTPS.

        Credits: free to submit; each item is charged its own operation's cost as it runs
        (listed in `GET /v1/async/operations`). Failed and cancelled items are free

        Reference: https://scrapercompany.com/docs/reference/async-jobs-submit

        Args:
            items: One to 500 operations. Each keeps its own method, path, body, query and label. Omit when
                submitting a single operation at the top level.
            operation: Single-job shorthand: operation id or `METHOD /path`.
            method: Single-job shorthand: HTTP method for `path`.
            path: Single-job shorthand: route path such as `/v1/calendar`.
            url: Single-job shorthand for the generic scrape endpoint.
            body: Single-job shorthand: the operation's JSON body.
            query: Single-job shorthand: query-string parameters.
            label: Single-job shorthand: label returned with the item.
            priority: Queue priority from 0 (lowest) to 9 (highest). FIFO is preserved among jobs with the
                same priority. (default 5, 0..9)
            callback_url: Optional public HTTPS endpoint. A signed `async_job.completed` event is POSTed after the
                job reaches a terminal state. Verify `x-scrapercompany-signature` (HMAC-SHA256 of
                `x-scrapercompany-timestamp` + `.` + the raw body) with the enabled HTTPS webhook secret
                for this URL, or with `GET /v1/async/callback-secret` when the URL is not an enabled
                registered webhook. For 24 hours after rotating the account secret the header lists both
                HMACs, comma-separated. Dedupe on `x-scrapercompany-delivery`.
            callback: ScraperAPI-style webhook callback object. An alternative to `callback_url`.
            destination_id: Saved S3/GCS destination (`POST /v1/async/destinations`) to upload the finished job to.
                Delivery is independent of the scrape outcome.
            meta: Caller metadata echoed unchanged in status responses and webhooks. Maximum 8 KB.
            max_credits: Stop starting items once this many credits are spent or reserved. An item starts only
                when credits already spent, plus the listed price of items in flight, plus this item's
                listed price, fit under the limit. The listed price is the synchronous route cost; the
                charge is never higher. Items that do not fit are cancelled.
            include_results: When true, the completion webhook includes item response bodies if they fit in 256 KB.
                Otherwise the webhook is a summary plus `results_url`. Polling follows its own
                `include_results` query parameter. (default false)
            idempotency_key: Unique per logical submission; generated when omitted, and reused across automatic retries.
        """
        body = {
            "items": items,
            "operation": operation,
            "method": method,
            "path": path,
            "url": url,
            "body": body,
            "query": query,
            "label": label,
            "priority": priority,
            "callback_url": callback_url,
            "callback": callback,
            "destination_id": destination_id,
            "meta": meta,
            "max_credits": max_credits,
            "include_results": include_results,
        }
        return await self._client.request(
            "POST",
            "/v1/async/jobs",
            json=_drop_none(body),
            idempotency_key=idempotency_key or _new_idempotency_key(),
        )

    async def get(
        self,
        job_id: str,
        *,
        include_results: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Poll an async job and its per-item results.

        The job's status plus each item's own status and result.

        Results stay available until retention removes the job (seven days by default). Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-jobs-get

        Args:
            job_id: job_id
            include_results: Include each completed item's response body. Leave false for a small status-only
                response. (default false)
        """
        query = {
            "include_results": include_results,
        }
        return await self._client.request(
            "GET",
            f"/v1/async/jobs/{_quote(job_id)}",
            params=_drop_none(query),
        )

    async def cancel(self, job_id: str) -> "ApiResponse[Dict[str, Any]]":
        """Cancel a queued or running async job.

        Cancel queued and running items. Unfinished work is not billed.

        Credits already captured for an item that was running, or that had started and was put
        back on the queue, are returned. An item that never started is not refunded. The
        completion webhook, when configured, is still delivered. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-jobs-cancel

        Args:
            job_id: job_id
        """
        return await self._client.request("DELETE", f"/v1/async/jobs/{_quote(job_id)}")

    async def list_destinations(self) -> "ApiResponse[Dict[str, Any]]":
        """List saved S3/GCS destinations.

        This account's destinations; secrets are never included. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-destinations-list
        """
        return await self._client.request("GET", "/v1/async/destinations")

    async def create_destination(
        self,
        *,
        name: str,
        bucket: str,
        access_key_id: str,
        secret_access_key: str,
        kind: Optional[Union[Literal["s3", "gcs"], str]] = None,
        prefix: Optional[str] = None,
        region: Optional[str] = None,
        endpoint: Optional[str] = None,
        path_style: Optional[bool] = None,
        format: Optional[Union[Literal["json", "jsonl", "csv"], str]] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Save an S3 or GCS bucket for job delivery.

        Store a bucket once; jobs and schedules then reference its id.

        Credentials are encrypted at rest by the service and are never returned. For `gcs`, the
        HMAC key is used through GCS's S3-compatibility endpoint.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-destinations-create

        Args:
            name: Display name, unique per account.
            bucket: Bucket name. It must already exist and the credentials must be allowed to write to it.
            access_key_id: S3 access key id, or a GCS HMAC key id.
            secret_access_key: S3 secret access key, or a GCS HMAC secret. Stored encrypted and never returned.
            kind: `s3` for AWS/R2/B2/MinIO and any S3-compatible store; `gcs` for a Google Cloud Storage
                HMAC key (its S3-compatibility endpoint). (default 's3')
            prefix: Optional key prefix inside the bucket, for example `scrapercompany`. A job writes
                `<prefix>/async-jobs/<date>/<job_id>/manifest.json` and one gzipped object per item
                under `items/`.
            region: S3 region (ignored for GCS, which uses `auto`).
            endpoint: Optional custom S3 endpoint (R2, B2, MinIO). It must be public HTTPS: the hostname is
                resolved when the destination is saved and again on every upload, and private, loopback,
                link-local, CGNAT and cloud-metadata addresses are rejected, including after a redirect.
                GCS always uses `https://storage.googleapis.com`.
            path_style: Use path-style addressing, needed by some S3-compatible stores (MinIO, B2). GCS always
                uses virtual-host style. (default false)
            format: How each item object is encoded. `json` and `jsonl` are one gzipped JSON document per
                item; `csv` is one gzipped row. `manifest.json` lists the object keys. (default 'json')
        """
        body = {
            "name": name,
            "kind": kind,
            "bucket": bucket,
            "prefix": prefix,
            "region": region,
            "endpoint": endpoint,
            "path_style": path_style,
            "format": format,
            "access_key_id": access_key_id,
            "secret_access_key": secret_access_key,
        }
        return await self._client.request("POST", "/v1/async/destinations", json=_drop_none(body))

    async def get_destination(self, destination_id: str) -> "ApiResponse[Dict[str, Any]]":
        """Read a saved S3/GCS destination.

        One saved bucket for this account, with the secret access key withheld.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-destinations-get

        Args:
            destination_id: destination_id
        """
        return await self._client.request("GET", f"/v1/async/destinations/{_quote(destination_id)}")

    async def delete_destination(self, destination_id: str) -> "ApiResponse[Dict[str, Any]]":
        """Delete a destination.

        Delete the saved bucket. Schedules and jobs that referenced it keep running; future
        deliveries to it stop (a job already delivered keeps its object). Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-destinations-delete

        Args:
            destination_id: destination_id
        """
        return await self._client.request("DELETE", f"/v1/async/destinations/{_quote(destination_id)}")

    async def list_schedules(self) -> "ApiResponse[Dict[str, Any]]":
        """List async job schedules.

        This account's recurring jobs, with next/last run state. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-schedules-list
        """
        return await self._client.request("GET", "/v1/async/schedules")

    async def create_schedule(
        self,
        *,
        name: str,
        items: Optional[List[t.AsyncJobItem]] = None,
        operation: Optional[str] = None,
        method: Optional[str] = None,
        path: Optional[str] = None,
        url: Optional[str] = None,
        body: Optional[Dict[str, Any]] = None,
        query: Optional[Dict[str, Any]] = None,
        label: Optional[str] = None,
        priority: Optional[int] = None,
        callback_url: Optional[str] = None,
        callback: Optional[t.AsyncJobCallback] = None,
        destination_id: Optional[str] = None,
        meta: Optional[Dict[str, Any]] = None,
        max_credits: Optional[int] = None,
        include_results: Optional[bool] = None,
        cadence: Optional[Union[Literal["hourly", "every_6h", "twice_daily", "daily", "weekly", "manual"], str]] = None,
        run_hour: Optional[int] = None,
        weekday: Optional[int] = None,
        timezone: Optional[str] = None,
        enabled: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Schedule a recurring async job.

        Store a job template and cadence. Each due slot becomes a normal async job (same
        metering, retries, webhook and optional S3/GCS delivery).

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-schedules-create

        Args:
            name: Display name, unique per account.
            items: One to 500 operations. Each keeps its own method, path, body, query and label. Omit when
                submitting a single operation at the top level.
            operation: Single-job shorthand: operation id or `METHOD /path`.
            method: Single-job shorthand: HTTP method for `path`.
            path: Single-job shorthand: route path such as `/v1/calendar`.
            url: Single-job shorthand for the generic scrape endpoint.
            body: Single-job shorthand: the operation's JSON body.
            query: Single-job shorthand: query-string parameters.
            label: Single-job shorthand: label returned with the item.
            priority: Queue priority from 0 (lowest) to 9 (highest). FIFO is preserved among jobs with the
                same priority. (default 5, 0..9)
            callback_url: Optional public HTTPS endpoint. A signed `async_job.completed` event is POSTed after the
                job reaches a terminal state. Verify `x-scrapercompany-signature` (HMAC-SHA256 of
                `x-scrapercompany-timestamp` + `.` + the raw body) with the enabled HTTPS webhook secret
                for this URL, or with `GET /v1/async/callback-secret` when the URL is not an enabled
                registered webhook. For 24 hours after rotating the account secret the header lists both
                HMACs, comma-separated. Dedupe on `x-scrapercompany-delivery`.
            callback: ScraperAPI-style webhook callback object. An alternative to `callback_url`.
            destination_id: Saved S3/GCS destination (`POST /v1/async/destinations`) to upload the finished job to.
                Delivery is independent of the scrape outcome.
            meta: Caller metadata echoed unchanged in status responses and webhooks. Maximum 8 KB.
            max_credits: Stop starting items once this many credits are spent or reserved. An item starts only
                when credits already spent, plus the listed price of items in flight, plus this item's
                listed price, fit under the limit. The listed price is the synchronous route cost; the
                charge is never higher. Items that do not fit are cancelled.
            include_results: When true, the completion webhook includes item response bodies if they fit in 256 KB.
                Otherwise the webhook is a summary plus `results_url`. Polling follows its own
                `include_results` query parameter. (default false)
            cadence: How often to run. `hourly` is the fastest; `manual` creates a schedule that only `POST
                .../run` starts. Missed slots are skipped, not replayed. (default 'daily')
            run_hour: Hour of the day in `timezone` for `daily`/`weekly`; ignored by interval cadences.
                (default 0, 0..23)
            weekday: Day for `weekly`: 0 = Monday, 6 = Sunday. (default 0, 0..6)
            timezone: IANA timezone for `run_hour`/`weekday` (`America/New_York`). Interval cadences advance
                from the previous run in UTC. (default 'UTC')
            enabled: Pause a schedule (false) without deleting it. (default true)
        """
        body = {
            "items": items,
            "operation": operation,
            "method": method,
            "path": path,
            "url": url,
            "body": body,
            "query": query,
            "label": label,
            "priority": priority,
            "callback_url": callback_url,
            "callback": callback,
            "destination_id": destination_id,
            "meta": meta,
            "max_credits": max_credits,
            "include_results": include_results,
            "name": name,
            "cadence": cadence,
            "run_hour": run_hour,
            "weekday": weekday,
            "timezone": timezone,
            "enabled": enabled,
        }
        return await self._client.request("POST", "/v1/async/schedules", json=_drop_none(body))

    async def get_schedule(
        self,
        schedule_id: str,
        *,
        include_inputs: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Read an async job schedule.

        The schedule's template, cadence, next/last run and last job. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-schedules-get

        Args:
            schedule_id: schedule_id
            include_inputs: Also return the schedule's input rows. (default false)
        """
        query = {
            "include_inputs": include_inputs,
        }
        return await self._client.request(
            "GET",
            f"/v1/async/schedules/{_quote(schedule_id)}",
            params=_drop_none(query),
        )

    async def update_schedule(
        self,
        schedule_id: str,
        *,
        name: str,
        items: Optional[List[t.AsyncJobItem]] = None,
        operation: Optional[str] = None,
        method: Optional[str] = None,
        path: Optional[str] = None,
        url: Optional[str] = None,
        body: Optional[Dict[str, Any]] = None,
        query: Optional[Dict[str, Any]] = None,
        label: Optional[str] = None,
        priority: Optional[int] = None,
        callback_url: Optional[str] = None,
        callback: Optional[t.AsyncJobCallback] = None,
        destination_id: Optional[str] = None,
        meta: Optional[Dict[str, Any]] = None,
        max_credits: Optional[int] = None,
        include_results: Optional[bool] = None,
        cadence: Optional[Union[Literal["hourly", "every_6h", "twice_daily", "daily", "weekly", "manual"], str]] = None,
        run_hour: Optional[int] = None,
        weekday: Optional[int] = None,
        timezone: Optional[str] = None,
        enabled: Optional[bool] = None,
    ) -> "ApiResponse[Dict[str, Any]]":
        """Replace an async job schedule.

        Full replacement: send the complete schedule, as on creation. The next run is recomputed
        from now; a disabled schedule has no next run.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-schedules-update

        Args:
            schedule_id: schedule_id
            name: Display name, unique per account.
            items: One to 500 operations. Each keeps its own method, path, body, query and label. Omit when
                submitting a single operation at the top level.
            operation: Single-job shorthand: operation id or `METHOD /path`.
            method: Single-job shorthand: HTTP method for `path`.
            path: Single-job shorthand: route path such as `/v1/calendar`.
            url: Single-job shorthand for the generic scrape endpoint.
            body: Single-job shorthand: the operation's JSON body.
            query: Single-job shorthand: query-string parameters.
            label: Single-job shorthand: label returned with the item.
            priority: Queue priority from 0 (lowest) to 9 (highest). FIFO is preserved among jobs with the
                same priority. (default 5, 0..9)
            callback_url: Optional public HTTPS endpoint. A signed `async_job.completed` event is POSTed after the
                job reaches a terminal state. Verify `x-scrapercompany-signature` (HMAC-SHA256 of
                `x-scrapercompany-timestamp` + `.` + the raw body) with the enabled HTTPS webhook secret
                for this URL, or with `GET /v1/async/callback-secret` when the URL is not an enabled
                registered webhook. For 24 hours after rotating the account secret the header lists both
                HMACs, comma-separated. Dedupe on `x-scrapercompany-delivery`.
            callback: ScraperAPI-style webhook callback object. An alternative to `callback_url`.
            destination_id: Saved S3/GCS destination (`POST /v1/async/destinations`) to upload the finished job to.
                Delivery is independent of the scrape outcome.
            meta: Caller metadata echoed unchanged in status responses and webhooks. Maximum 8 KB.
            max_credits: Stop starting items once this many credits are spent or reserved. An item starts only
                when credits already spent, plus the listed price of items in flight, plus this item's
                listed price, fit under the limit. The listed price is the synchronous route cost; the
                charge is never higher. Items that do not fit are cancelled.
            include_results: When true, the completion webhook includes item response bodies if they fit in 256 KB.
                Otherwise the webhook is a summary plus `results_url`. Polling follows its own
                `include_results` query parameter. (default false)
            cadence: How often to run. `hourly` is the fastest; `manual` creates a schedule that only `POST
                .../run` starts. Missed slots are skipped, not replayed. (default 'daily')
            run_hour: Hour of the day in `timezone` for `daily`/`weekly`; ignored by interval cadences.
                (default 0, 0..23)
            weekday: Day for `weekly`: 0 = Monday, 6 = Sunday. (default 0, 0..6)
            timezone: IANA timezone for `run_hour`/`weekday` (`America/New_York`). Interval cadences advance
                from the previous run in UTC. (default 'UTC')
            enabled: Pause a schedule (false) without deleting it. (default true)
        """
        body = {
            "items": items,
            "operation": operation,
            "method": method,
            "path": path,
            "url": url,
            "body": body,
            "query": query,
            "label": label,
            "priority": priority,
            "callback_url": callback_url,
            "callback": callback,
            "destination_id": destination_id,
            "meta": meta,
            "max_credits": max_credits,
            "include_results": include_results,
            "name": name,
            "cadence": cadence,
            "run_hour": run_hour,
            "weekday": weekday,
            "timezone": timezone,
            "enabled": enabled,
        }
        return await self._client.request(
            "PUT",
            f"/v1/async/schedules/{_quote(schedule_id)}",
            json=_drop_none(body),
        )

    async def delete_schedule(self, schedule_id: str) -> "ApiResponse[Dict[str, Any]]":
        """Delete an async job schedule.

        Stop future runs. Jobs already created (including a running one) keep running. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/async-schedules-delete

        Args:
            schedule_id: schedule_id
        """
        return await self._client.request("DELETE", f"/v1/async/schedules/{_quote(schedule_id)}")

    async def run_schedule(self, schedule_id: str) -> "ApiResponse[Dict[str, Any]]":
        """Run a schedule now.

        Create one job from the schedule immediately, without changing the cadence. It is
        metered and delivered like any other async job. Free to submit; the items are charged as
        they run.

        Credits: free to submit; each item is charged its own operation's cost as it runs.
        Failed and cancelled items are free

        Reference: https://scrapercompany.com/docs/reference/async-schedules-run

        Args:
            schedule_id: schedule_id
        """
        return await self._client.request("POST", f"/v1/async/schedules/{_quote(schedule_id)}/run")


class AsyncMarkets:
    """Markets: https://scrapercompany.com/docs/reference/markets"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def list(self) -> "ApiResponse[t.MarketsResponse]":
        """List configured markets.

        The markets this deployment is configured for.

        Each entry carries the currency its rates are quoted in and whether that market's
        published rates include tax, so a caller can pick a market without hard-coding either
        fact. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/markets
        """
        return await self._client.request("GET", "/v1/markets")


class AsyncAccount:
    """Usage, request history and billing: https://scrapercompany.com/docs/reference/usage"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def usage(
        self,
        *,
        period: Optional[str] = None,
    ) -> "ApiResponse[t.UsageResponse]":
        """Read this API key's usage.

        Request counts, errors, bytes, and latency for the calling key only.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/usage

        Args:
            period: Aggregation window: 24 hours, 7, 30, or 90 days. (default '30d')
        """
        query = {
            "period": period,
        }
        return await self._client.request("GET", "/v1/usage", params=_drop_none(query))

    async def list_requests(
        self,
        *,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
        status: Optional[int] = None,
        method: Optional[str] = None,
        path: Optional[str] = None,
    ) -> "ApiResponse[t.RequestHistoryResponse]":
        """List this API key's request history.

        Newest-first metadata with keyset pagination and optional filters.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/requests

        Args:
            limit:  (default 50, 1..200)
            cursor: Opaque `next_cursor` from the previous page.
            status: status
            method: method
            path: Exact normalized route path, such as `/v1/calendar`.
        """
        query = {
            "limit": limit,
            "cursor": cursor,
            "status": status,
            "method": method,
            "path": path,
        }
        return await self._client.request("GET", "/v1/requests", params=_drop_none(query))

    async def get_request(self, request_id: str) -> "ApiResponse[t.RequestRecord]":
        """Read one request-history record.

        Return 404 for missing records and records owned by another key.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/request-detail

        Args:
            request_id: request_id
        """
        return await self._client.request("GET", f"/v1/requests/{_quote(request_id)}")

    async def billing(self) -> "ApiResponse[t.BillingSummary]":
        """Plan, credit balance and period.

        Plan, credit balance and when the current period ends.

        The first call a new integration should make: it reports whether the key is metered at
        all, what it has left and what renews when. Free.

        Tip: every metered response also returns `x-credits-charged` and
        `x-credits-remaining` HTTP headers at no extra latency, so you do not need
        to poll `GET /v1/billing` between requests to track your balance.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/billing
        """
        return await self._client.request("GET", "/v1/billing")

    async def billing_ledger(
        self,
        *,
        limit: Optional[int] = None,
        before: Optional[int] = None,
    ) -> "ApiResponse[t.BillingLedger]":
        """Credit movements, newest first.

        Credit movements newest first, one page at a time.

        Each row names the route and the amount, so a bill can be reconciled
        against the calls that caused it. Paginate with `before` using the
        `next_before` value from the previous page. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/billing-ledger

        Args:
            limit:  (default 50, 1..200)
            before: Return entries with an id below this.
        """
        query = {
            "limit": limit,
            "before": before,
        }
        return await self._client.request("GET", "/v1/billing/ledger", params=_drop_none(query))

    async def billing_plans(self) -> "ApiResponse[t.BillingPlans]":
        """Plans and per-endpoint credit costs.

        Every plan, plus the credit cost of every endpoint.

        This is the authoritative price list — the same table that meters requests — so a caller
        can cost a workload before spending anything on it. `GET /v1` carries the same
        per-endpoint costs. Free.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/billing-plans
        """
        return await self._client.request("GET", "/v1/billing/plans")


class AsyncStoredRates:
    """Stored rates: https://scrapercompany.com/docs/reference/stored-rates"""

    def __init__(self, client: AsyncTransport) -> None:
        self._client = client

    async def list(
        self,
        *,
        token: str,
        start: Optional[str] = None,
        end: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> "ApiResponse[t.StoredRatesResponse]":
        """Read current stored rates without scraping.

        Stored-rate lookup with explicit freshness metadata.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/stored-rates

        Args:
            token: Google property token whose rates have already been collected into stored rates (for
                example by a `POST /v1/jobs` batch).
            start: Inclusive first stay date.
            end: Inclusive last stay date.
            limit:  (default 500, 1..2000)
        """
        query = {
            "token": token,
            "start": start,
            "end": end,
            "limit": limit,
        }
        return await self._client.request("GET", "/v1/rates/stored", params=_drop_none(query))

    async def status(self) -> "ApiResponse[Dict[str, Any]]":
        """Inspect stored-rates service status.

        Operational status and record counts for the stored-rates service.

        Credits: 0 (failed requests are free)

        Reference: https://scrapercompany.com/docs/reference/storage-status
        """
        return await self._client.request("GET", "/v1/storage/status")
