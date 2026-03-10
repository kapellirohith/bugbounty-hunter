"""
Tests for scripts/scope/check_scope.py
"""
import sys
sys.path.insert(0, ".")
from scripts.scope.check_scope import check, matches_pattern, extract_host

def test_extract_host():
    assert extract_host("https://api.example.com/path?foo=bar") == "api.example.com"
    assert extract_host("http://admin.example.com:8080/") == "admin.example.com"
    assert extract_host("example.com") == "example.com"

def test_matches_pattern_exact():
    assert matches_pattern("example.com", "example.com") is True
    assert matches_pattern("other.com", "example.com") is False

def test_matches_pattern_wildcard():
    assert matches_pattern("api.example.com", "*.example.com") is True
    assert matches_pattern("example.com", "*.example.com") is True
    assert matches_pattern("other.com", "*.example.com") is False
    assert matches_pattern("api.other.com", "*.example.com") is False

def test_check_known_program():
    result = check("https://hackerone.com", "hackerone")
    assert result["host"] == "hackerone.com"
    assert any(m["in_scope"] for m in result["matches"])

def test_check_unknown_host():
    result = check("https://randomsite.xyz", "hackerone")
    assert result["matches"] == []
