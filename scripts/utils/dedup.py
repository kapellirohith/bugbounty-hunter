#!/usr/bin/env python3
"""
dedup.py — Deduplicate and merge tool output files.
Useful for combining subdomain lists from multiple sources.

Usage:
  python scripts/utils/dedup.py subfinder.txt amass.txt crt_sh.txt -o subdomains.txt
  python scripts/utils/dedup.py results/*.txt -o merged.txt --sort
"""
import argparse, sys
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Deduplicate and merge text files")
    parser.add_argument("files", nargs="+", help="Input files")
    parser.add_argument("--output", "-o", required=True, help="Output file")
    parser.add_argument("--sort", "-s", action="store_true", help="Sort output")
    parser.add_argument("--filter", "-f", help="Keep only lines containing this string")
    parser.add_argument("--exclude", "-e", help="Exclude lines containing this string")
    args = parser.parse_args()

    lines: set[str] = set()
    for path in args.files:
        p = Path(path)
        if not p.exists():
            print(f"[-] File not found: {path}"); continue
        count = 0
        for line in p.read_text().splitlines():
            line = line.strip()
            if not line: continue
            if args.filter and args.filter not in line: continue
            if args.exclude and args.exclude in line: continue
            lines.add(line)
            count += 1
        print(f"[+] {path}: {count} lines")

    result = sorted(lines) if args.sort else list(lines)
    Path(args.output).write_text("\n".join(result) + "\n")
    print(f"\n[✓] {len(result)} unique lines → {args.output}")

if __name__ == "__main__":
    main()
