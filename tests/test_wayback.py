"""Basic tests for the Wayback integration."""

import pytest

from thetul.wayback import find_earliest_captures, build_archive_url


def test_find_earliest_captures_returns_data():
    """Smoke test against the live CDX API (requires internet)."""
    records = find_earliest_captures(
        "https://en.wikipedia.org/wiki/Wayback_Machine",
        limit=3,
        collapse="digest",
    )
    assert isinstance(records, list)
    if records:  # Network may be flaky in CI, so don't hard-fail
        assert "timestamp" in records[0]
        assert "_parsed_timestamp" in records[0]
        archive = build_archive_url(records[0])
        assert archive.startswith("https://web.archive.org/web/")


def test_build_archive_url_format():
    rec = {
        "timestamp": "20040507164309",
        "original": "http://example.com/page",
    }
    url = build_archive_url(rec)
    assert "20040507164309id_" in url
    assert "http://example.com/page" in url
