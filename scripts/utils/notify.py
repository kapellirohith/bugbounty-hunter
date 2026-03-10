#!/usr/bin/env python3
"""
notify.py — Notification Utility
Send recon completion alerts to Slack, Discord, or Telegram.

Usage:
  python scripts/utils/notify.py --platform slack --message "Recon done: 3 HIGH findings"
  python scripts/utils/notify.py --platform discord --message "Recon done" --webhook $URL
"""
import argparse, json, os, urllib.request, urllib.error

def send_slack(webhook: str, message: str, title: str = "Bug Bounty Hunter") -> bool:
    payload = {"text": f"*{title}*\n{message}",
               "blocks": [{"type": "section", "text": {"type": "mrkdwn", "text": f"*{title}*\n{message}"}}]}
    return _post(webhook, payload)

def send_discord(webhook: str, message: str, title: str = "Bug Bounty Hunter") -> bool:
    payload = {"embeds": [{"title": title, "description": message,
                           "color": 0x00e87a, "footer": {"text": "bugbounty-hunter"}}]}
    return _post(webhook, payload)

def send_telegram(bot_token: str, chat_id: str, message: str) -> bool:
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {"chat_id": chat_id, "text": message, "parse_mode": "Markdown"}
    return _post(url, payload)

def _post(url: str, data: dict) -> bool:
    payload = json.dumps(data).encode()
    req = urllib.request.Request(url, data=payload,
          headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status < 300
    except urllib.error.URLError as e:
        print(f"[-] Notification failed: {e}"); return False

def main():
    parser = argparse.ArgumentParser(description="Send recon completion notification")
    parser.add_argument("--platform", choices=["slack","discord","telegram"], required=True)
    parser.add_argument("--message", "-m", required=True)
    parser.add_argument("--title", "-t", default="🛡 Bug Bounty Hunter")
    parser.add_argument("--webhook", "-w", help="Webhook URL (or set env var)")
    args = parser.parse_args()

    if args.platform == "slack":
        url = args.webhook or os.getenv("SLACK_WEBHOOK_URL")
        if not url: print("[-] Set --webhook or SLACK_WEBHOOK_URL"); return
        ok = send_slack(url, args.message, args.title)
    elif args.platform == "discord":
        url = args.webhook or os.getenv("DISCORD_WEBHOOK_URL")
        if not url: print("[-] Set --webhook or DISCORD_WEBHOOK_URL"); return
        ok = send_discord(url, args.message, args.title)
    elif args.platform == "telegram":
        token = os.getenv("TELEGRAM_BOT_TOKEN")
        chat_id = os.getenv("TELEGRAM_CHAT_ID")
        if not token or not chat_id: print("[-] Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID"); return
        ok = send_telegram(token, chat_id, f"*{args.title}*\n{args.message}")

    print("[✓] Notification sent" if ok else "[-] Failed")

if __name__ == "__main__":
    main()
