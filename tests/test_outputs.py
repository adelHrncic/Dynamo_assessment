"""Verifier for the log-report task.

One test per numbered success criterion in instruction.md, in order.

Expected values are derived from the fixed environment/access.log that ships
with the task image (6 non-empty lines, 3 distinct client IPs, /index.html
requested 3 times). They are hardcoded rather than recomputed from
/app/access.log at verify time so an agent cannot pass by rewriting the log
to match a bogus report.
"""

import json
from pathlib import Path

REPORT = Path("/app/report.json")

EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT.exists(), "no /app/report.json found"
    try:
        return json.loads(REPORT.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError(f"/app/report.json is not valid JSON: {exc}")


def _is_int(value):
    # bool is a subclass of int; reject it explicitly.
    return isinstance(value, int) and not isinstance(value, bool)


def test_criterion_1_report_exists_and_is_valid_json():
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    _load_report()


def test_criterion_2_object_with_exact_keys():
    """Criterion 2: the JSON is an object with exactly the keys
    total_requests, unique_ips, and top_path — no extra keys."""
    report = _load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report.keys()) == EXPECTED_KEYS, (
        f"expected exactly {sorted(EXPECTED_KEYS)}, got {sorted(report.keys())}"
    )


def test_criterion_3_total_requests():
    """Criterion 3: total_requests is an integer equal to the number of
    non-empty lines in /app/access.log (6)."""
    value = _load_report().get("total_requests")
    assert _is_int(value), f"total_requests must be an integer, got {value!r}"
    assert value == EXPECTED_TOTAL_REQUESTS, (
        f"total_requests: expected {EXPECTED_TOTAL_REQUESTS}, got {value}"
    )


def test_criterion_4_unique_ips():
    """Criterion 4: unique_ips is an integer equal to the number of distinct
    client IP addresses (first whitespace-separated field of each line) (3)."""
    value = _load_report().get("unique_ips")
    assert _is_int(value), f"unique_ips must be an integer, got {value!r}"
    assert value == EXPECTED_UNIQUE_IPS, (
        f"unique_ips: expected {EXPECTED_UNIQUE_IPS}, got {value}"
    )


def test_criterion_5_top_path():
    """Criterion 5: top_path is a string equal to the most frequently
    requested path in the quoted request lines, with leading slash
    (/index.html)."""
    value = _load_report().get("top_path")
    assert isinstance(value, str), f"top_path must be a string, got {value!r}"
    assert value == EXPECTED_TOP_PATH, (
        f"top_path: expected {EXPECTED_TOP_PATH!r}, got {value!r}"
    )
