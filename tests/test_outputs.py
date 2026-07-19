import json
from pathlib import Path

import pytest

REPORT = Path("/app/report.json")


@pytest.fixture(scope="module")
def report():
    # Load the report once; parsing failure here fails criterion 1.
    assert REPORT.exists(), "no /app/report.json found"
    with REPORT.open() as f:
        data = json.load(f)
    return data


def test_report_is_json_object(report):
    """Criterion 1: /app/report.json exists and is a single valid JSON object."""
    assert isinstance(report, dict), "report.json is not a JSON object"
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in report, f"missing key: {key}"


def test_total_requests(report):
    """Criterion 2: total_requests equals the number of request lines (6)."""
    assert report["total_requests"] == 6


def test_unique_ips(report):
    """Criterion 3: unique_ips equals the number of distinct client IPs (3)."""
    assert report["unique_ips"] == 3


def test_top_path(report):
    """Criterion 4: top_path is the most frequently requested path (/index.html)."""
    assert report["top_path"] == "/index.html"
