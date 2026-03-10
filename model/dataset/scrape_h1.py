#!/usr/bin/env python3
"""
scrape_h1.py — HackerOne Public Disclosure Scraper
Collects ONLY publicly disclosed vulnerability reports for model training.

Only accesses public data at hackerone.com/hacktivity (no authentication required).
Respects rate limits with configurable delay between requests.

Author: Kapelli Rohith | github.com/kapellirohith
"""

import json
import time
import argparse
import urllib.request
import urllib.parse
from pathlib import Path
from datetime import datetime

API_URL = "https://hackerone.com/graphql"
RATE_LIMIT_DELAY = 2.0  # seconds between requests (be a good citizen)

QUERY = """
query HacktivityPageQuery($cursor: String, $orderBy: OrderByInput) {
  hacktivity_items(
    first: 25
    after: $cursor
    order_by: $orderBy
    where: { disclosed: true }
  ) {
    edges {
      node {
        ... on HacktivityItemInterface {
          id
          type: __typename
          reporter { username }
          team { name handle }
          disclosed_at
          severity_rating
          title
          vulnerability_information
        }
      }
    }
    pageInfo { hasNextPage endCursor }
  }
}
"""


def fetch_page(cursor=None, delay=RATE_LIMIT_DELAY):
    """Fetch one page of disclosed reports from HackerOne Hacktivity."""
    variables = {
        "orderBy": {"field": "disclosed_at", "direction": "DESC"},
    }
    if cursor:
        variables["cursor"] = cursor

    payload = json.dumps({"query": QUERY, "variables": variables}).encode()
    req = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "bugbounty-hunter-dataset-scraper/1.0 (educational; github.com/kapellirohith)",
        },
        method="POST"
    )

    time.sleep(delay)  # Rate limiting

    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except Exception as e:
        print(f"  Error fetching page: {e}")
        return None


def format_entry(node: dict) -> dict:
    """Format a raw HackerOne report into a training-ready record."""
    return {
        "id": node.get("id"),
        "title": node.get("title", ""),
        "severity": node.get("severity_rating", "").lower(),
        "program": node.get("team", {}).get("name", ""),
        "reporter": node.get("reporter", {}).get("username", ""),
        "disclosed_at": node.get("disclosed_at", ""),
        "description": node.get("vulnerability_information", ""),
        "source": "hackerone_public_disclosure",
    }


def main():
    parser = argparse.ArgumentParser(description="Scrape HackerOne public disclosures")
    parser.add_argument("--pages", type=int, default=100, help="Number of pages (25 reports/page)")
    parser.add_argument("--output", default="model/data/raw.jsonl", help="Output file")
    parser.add_argument("--delay", type=float, default=2.0, help="Delay between requests (seconds)")
    args = parser.parse_args()

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    print(f"[*] Scraping HackerOne public disclosures (ethical dataset collection)")
    print(f"[*] Pages: {args.pages} (~{args.pages * 25} reports)")
    print(f"[*] Output: {output}")
    print(f"[*] Rate limit: {args.delay}s between requests\n")

    cursor = None
    total = 0

    with open(output, "w") as f:
        for page_num in range(args.pages):
            print(f"  Page {page_num + 1}/{args.pages}... ", end="", flush=True)

            data = fetch_page(cursor, args.delay)
            if not data:
                print("failed, skipping")
                continue

            items = data.get("data", {}).get("hacktivity_items", {})
            edges = items.get("edges", [])
            page_info = items.get("pageInfo", {})

            count = 0
            for edge in edges:
                node = edge.get("node", {})
                if node.get("title"):  # Skip empty entries
                    entry = format_entry(node)
                    f.write(json.dumps(entry) + "\n")
                    count += 1

            total += count
            print(f"{count} reports (total: {total})")

            if not page_info.get("hasNextPage"):
                print("[✓] No more pages available.")
                break

            cursor = page_info.get("endCursor")

    print(f"\n[✓] Saved {total} reports to {output}")
    print(f"[✓] Next step: python model/dataset/prepare.py --input {output}")


if __name__ == "__main__":
    main()
