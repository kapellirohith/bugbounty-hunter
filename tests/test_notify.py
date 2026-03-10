"""
Tests for scripts/utils/notify.py
"""
import sys
sys.path.insert(0, ".")

def test_import():
    from scripts.utils.notify import send_slack, send_discord
    assert callable(send_slack)
    assert callable(send_discord)

def test_send_slack_invalid_webhook():
    from scripts.utils.notify import send_slack
    # Should return False for invalid webhook, not raise
    result = send_slack("http://invalid-webhook-url", "test")
    assert result is False
