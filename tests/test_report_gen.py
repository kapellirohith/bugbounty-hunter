"""
Tests for scripts/reporting/generate_report.py
"""
import sys
sys.path.insert(0, ".")
from scripts.reporting.generate_report import build_report

def test_build_report_basic():
    data = {
        "title": "IDOR in User Profile",
        "severity": "high",
        "vuln_type": "IDOR",
        "cwe": "CWE-639",
        "summary": "User profile endpoint lacks authorization checks.",
        "endpoint": "https://example.com/api/users/123",
        "impact": "Attacker can read any user profile.",
        "remediation": "Verify resource ownership on every request.",
    }
    report = build_report(data)
    assert "IDOR in User Profile" in report
    assert "CWE-639" in report
    assert "high" in report.lower()
    assert "https://example.com/api/users/123" in report

def test_build_report_defaults():
    report = build_report({})
    assert "Bug Report" in report
    assert "Remediation" in report
