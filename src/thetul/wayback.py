"""
Wayback Machine integration for The Túl.

Primary goal for Phase 1: Given candidate URLs (or URL patterns), find the
earliest known public captures and verify whether specific claim text appears.

This is the most reliable public source of historical timestamps on the open web.

CDX API reference: https://github.com/internetarchive/wayback/blob/master/wayback-cdx-server/README.md
"""

from __future__ import annotations

import re
from datetime import datetime
from typing import Any, Optional

import httpx
from dateutil import parser as date_parser

from thetul.models import CaptureLevel, Sighting


CDX_API = "https://web.archive.org/cdx/search/cdx"
WAYBACK_BASE = "https://web.archive.org/web"


def _parse_cdx_timestamp(ts: str) -> datetime:
    """CDX timestamps are YYYYMMDDhhmmss (UTC)."""
    return datetime.strptime(ts, "%Y%m%d%H%M%S")


def find_earliest_captures(
    url: str,
    *,
    match_type: str = "exact",
    limit: int = 100,
    from_date: Optional[str] = None,   # YYYYMMDD
    to_date: Optional[str] = None,
    collapse: str = "digest",          # collapse identical content versions
    client: Optional[httpx.Client] = None,
) -> list[dict[str, Any]]:
    """
    Query the Wayback CDX server for captures of a URL.

    Returns raw CDX records (dicts) sorted from oldest to newest.
    Use `collapse=digest` to avoid duplicate content versions.
    """
    params: dict[str, Any] = {
        "url": url,
        "matchType": match_type,
        "output": "json",
        "filter": "statuscode:200",
        "fl": "timestamp,original,mimetype,statuscode,digest,length",
        "collapse": collapse,
        "limit": limit,
    }
    if from_date:
        params["from"] = from_date
    if to_date:
        params["to"] = to_date

    http = client or httpx.Client(timeout=30.0)
    try:
        resp = http.get(CDX_API, params=params)
        resp.raise_for_status()
        data = resp.json()
    except Exception as exc:
        raise RuntimeError(f"CDX query failed for {url}: {exc}") from exc

    if not data:
        return []

    # First row is the header
    header = data[0]
    records = []
    for row in data[1:]:
        rec = dict(zip(header, row))
        rec["_parsed_timestamp"] = _parse_cdx_timestamp(rec["timestamp"])
        records.append(rec)

    # Already roughly chronological from CDX; ensure sort
    records.sort(key=lambda r: r["_parsed_timestamp"])
    return records


def build_archive_url(cdx_record: dict[str, Any], *, id_: bool = True) -> str:
    """Construct a usable archived URL from a CDX record."""
    ts = cdx_record["timestamp"]
    original = cdx_record["original"]
    suffix = "id_" if id_ else ""
    return f"{WAYBACK_BASE}/{ts}{suffix}/{original}"


def create_sighting_from_cdx(
    cdx_record: dict[str, Any],
    *,
    query_context: str = "",
    capture_level: CaptureLevel = CaptureLevel.METADATA_ONLY,
    discovered_via: str = "wayback-cdx",
) -> Sighting:
    """Turn a CDX record into a The Túl Sighting (without content verification yet)."""
    ts = cdx_record["_parsed_timestamp"]
    archive = build_archive_url(cdx_record)

    return Sighting(
        url=cdx_record["original"],
        captured_at=ts,
        first_captured_at=ts,
        archive_url=archive,
        content_hash=cdx_record.get("digest"),
        capture_level=capture_level,
        discovered_via=discovered_via,
        platform="web",
        excerpt=query_context[:200] if query_context else None,
    )


def verify_text_in_snapshot(
    archive_url: str,
    search_text: str,
    *,
    client: Optional[httpx.Client] = None,
    timeout: float = 25.0,
) -> bool:
    """
    Fetch a Wayback snapshot and check whether the search_text appears in it.

    This is the critical "did this narrative actually exist at this time?" step.
    Simple substring match for v1 (we can improve with normalization later).
    """
    http = client or httpx.Client(timeout=timeout, follow_redirects=True)
    try:
        resp = http.get(archive_url)
        resp.raise_for_status()
        html = resp.text
    except Exception:
        return False

    # Very naive for now — real version will strip tags, normalize whitespace, etc.
    clean_text = re.sub(r"<[^>]+>", " ", html)
    clean_text = re.sub(r"\s+", " ", clean_text).lower()
    return search_text.lower() in clean_text


def find_and_verify_earliest(
    url: str,
    search_text: str,
    *,
    max_candidates: int = 30,
    from_date: Optional[str] = None,
) -> list[Sighting]:
    """
    High-level helper: find the earliest captures of `url` and verify that
    `search_text` actually appears in them.

    Returns a list of Sightings that passed verification, oldest first.
    """
    records = find_earliest_captures(
        url,
        match_type="prefix" if "*" in url else "exact",
        limit=max_candidates,
        from_date=from_date,
        collapse="digest",
    )

    verified: list[Sighting] = []
    for rec in records:
        archive = build_archive_url(rec)
        if verify_text_in_snapshot(archive, search_text):
            sighting = create_sighting_from_cdx(
                rec,
                query_context=search_text,
                capture_level=CaptureLevel.TEXT_EVIDENCE,
            )
            verified.append(sighting)

    return verified
