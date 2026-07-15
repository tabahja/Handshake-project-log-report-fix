import json
from pathlib import Path

import pytest


REPORT = Path("/app/report.json")
EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


@pytest.fixture(scope="module")
def report():
    """Load the submitted report and require valid JSON."""
    assert REPORT.is_file(), "missing required artifact: /app/report.json"
    try:
        return json.loads(REPORT.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        pytest.fail(f"report.json must contain valid UTF-8 JSON: {exc}")


def test_report_schema(report):
    """The artifact has exactly the documented keys and value types."""
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report) == set(EXPECTED), (
        f"expected exactly these fields: {sorted(EXPECTED)}"
    )
    assert type(report["total_requests"]) is int
    assert type(report["unique_ips"]) is int
    assert type(report["top_path"]) is str


@pytest.mark.parametrize("field", EXPECTED)
def test_report_value(report, field):
    """Each summary value is computed correctly from access.log."""
    assert report[field] == EXPECTED[field], (
        f"incorrect {field}: expected {EXPECTED[field]!r}, got {report[field]!r}"
    )
