#!/usr/bin/env python3
"""
check_scope.py — Scope Validator
Validates whether a target URL is in-scope for a bug bounty program before testing.

Usage:
  python scripts/scope/check_scope.py --url https://api.example.com
  python scripts/scope/check_scope.py --url https://admin.example.com --program hackerone
  python scripts/scope/check_scope.py --list urls.txt --program bugcrowd
"""
import argparse, json, re, sys, urllib.parse
from pathlib import Path

# Community-maintained scope patterns for known programs
# Add more by submitting a PR to resources/scopes/
KNOWN_PROGRAMS = {
    "hackerone": {
        "name": "HackerOne",
        "url": "https://hackerone.com/security",
        "in_scope": ["*.hackerone.com", "hackerone.com", "api.hackerone.com"],
        "out_scope": ["*.marketing.hackerone.com"]
    },
    "bugcrowd": {
        "name": "Bugcrowd",
        "url": "https://bugcrowd.com/bugcrowd",
        "in_scope": ["*.bugcrowd.com", "bugcrowd.com", "api.bugcrowd.com"],
        "out_scope": []
    },
    "discord": {
        "name": "Discord",
        "url": "https://discord.com/security",
        "in_scope": ["*.discord.com", "discord.com", "*.discordapp.com"],
        "out_scope": ["status.discord.com", "support.discord.com"]
    },
}

def extract_host(url: str) -> str:
    if not url.startswith("http"):
        url = "https://" + url
    return urllib.parse.urlparse(url).netloc.lower().split(":")[0]

def matches_pattern(host: str, pattern: str) -> bool:
    pattern = pattern.lower().strip()
    if pattern.startswith("*."):
        suffix = pattern[2:]
        return host == suffix or host.endswith("." + suffix)
    return host == pattern

def check(url: str, program_key: str = None) -> dict:
    host = extract_host(url)
    results = []

    programs = {program_key: KNOWN_PROGRAMS[program_key]} if program_key and program_key in KNOWN_PROGRAMS else KNOWN_PROGRAMS

    for key, prog in programs.items():
        in_scope = any(matches_pattern(host, p) for p in prog["in_scope"])
        out_scope = any(matches_pattern(host, p) for p in prog.get("out_scope", []))
        if in_scope:
            results.append({
                "program": prog["name"],
                "key": key,
                "in_scope": not out_scope,
                "reason": "Matches out-of-scope rule" if out_scope else "Matches in-scope pattern",
                "program_url": prog.get("url", "")
            })

    return {"host": host, "url": url, "matches": results}

def main():
    parser = argparse.ArgumentParser(description="Bug bounty scope validator")
    parser.add_argument("--url", "-u", help="Single URL to check")
    parser.add_argument("--list", "-l", help="File with one URL per line")
    parser.add_argument("--program", "-p", choices=list(KNOWN_PROGRAMS.keys()), help="Specific program")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    urls = []
    if args.url:
        urls.append(args.url)
    elif args.list:
        urls = [l.strip() for l in Path(args.list).read_text().splitlines() if l.strip()]
    else:
        parser.print_help(); sys.exit(1)

    all_results = [check(u, args.program) for u in urls]

    if args.json:
        print(json.dumps(all_results, indent=2))
        return

    print()
    for r in all_results:
        print(f"  URL: {r['url']}")
        print(f"  Host: {r['host']}")
        if not r["matches"]:
            print(f"  ⚠  No matching programs in local database.")
            print(f"     Always verify scope directly on the program's page.\n")
        for m in r["matches"]:
            icon = "✅" if m["in_scope"] else "❌"
            label = "IN SCOPE" if m["in_scope"] else "OUT OF SCOPE"
            print(f"  {icon} {label} — {m['program']} ({m['key']})")
            print(f"     Reason: {m['reason']}")
            print(f"     Program page: {m['program_url']}\n")

    print("  ⚠  Always verify scope on the program's official page before testing.\n")

if __name__ == "__main__":
    main()
