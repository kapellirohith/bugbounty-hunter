#!/usr/bin/env python3
"""
wizard.py — Interactive Setup Wizard
Checks installation status and guides first-time setup.

Usage:
  python tools/setup/wizard.py
  python tools/setup/wizard.py --check-only
"""
import subprocess, sys, os, argparse
from pathlib import Path

GO_TOOLS = [
    ("subfinder",  "Subdomain enumeration",  "go install github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest"),
    ("httpx",      "HTTP probing",            "go install github.com/projectdiscovery/httpx/cmd/httpx@latest"),
    ("nuclei",     "Vulnerability scanning",  "go install github.com/projectdiscovery/nuclei/v3/cmd/nuclei@latest"),
    ("katana",     "Web crawling",            "go install github.com/projectdiscovery/katana/cmd/katana@latest"),
    ("ffuf",       "Directory fuzzing",       "go install github.com/ffuf/ffuf/v2@latest"),
    ("gowitness",  "Screenshots",             "go install github.com/sensepost/gowitness@latest"),
    ("amass",      "Deep recon",              "go install github.com/owasp-amass/amass/v4/...@master"),
    ("anew",       "Deduplication",           "go install github.com/tomnomnom/anew@latest"),
]
PYTHON_PKGS = ["requests", "httpx", "rich", "dnspython", "click"]
OTHER_TOOLS = [("go", "Go language runtime"), ("git", "Git"), ("nmap", "Nmap"), ("ollama", "Ollama (AI)")]

def check(cmd): return subprocess.run(f"which {cmd}", shell=True, capture_output=True).returncode == 0

def version(cmd):
    try:
        r = subprocess.run(f"{cmd} --version", shell=True, capture_output=True, text=True, timeout=5)
        return r.stdout.strip().splitlines()[0][:40] if r.returncode == 0 else "installed"
    except: return "installed"

def check_python_pkg(pkg):
    try: __import__(pkg.replace("-","_")); return True
    except ImportError: return False

def print_row(name, desc, installed, install_cmd=None):
    icon = "\033[32m✓\033[0m" if installed else "\033[31m✗\033[0m"
    status = "\033[32mOK\033[0m" if installed else "\033[33mMISSING\033[0m"
    print(f"  {icon}  {name:<20} {desc:<30} {status}")
    if not installed and install_cmd:
        print(f"     \033[90m→ {install_cmd}\033[0m")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    print("\n\033[32m╔══════════════════════════════════════════════╗")
    print("║   Bug Bounty Hunter — Setup Wizard v1.0     ║")
    print("╚══════════════════════════════════════════════╝\033[0m\n")

    print("\033[1mCore Tools:\033[0m")
    for cmd, desc in OTHER_TOOLS:
        print_row(cmd, desc, check(cmd))

    print("\n\033[1mRecon Tools (Go):\033[0m")
    missing_go = []
    for cmd, desc, install_cmd in GO_TOOLS:
        inst = check(cmd)
        print_row(cmd, desc, inst, install_cmd)
        if not inst: missing_go.append(cmd)

    print("\n\033[1mPython Packages:\033[0m")
    missing_py = []
    for pkg in PYTHON_PKGS:
        inst = check_python_pkg(pkg)
        print_row(pkg, f"pip install {pkg}", inst, f"pip install {pkg}")
        if not inst: missing_py.append(pkg)

    total_missing = len(missing_go) + len(missing_py)
    print(f"\n{'─'*55}")
    if total_missing == 0:
        print("\n  \033[32m✓  All tools installed! You're ready to hunt.\033[0m")
    else:
        print(f"\n  \033[33m⚠  {total_missing} tools missing.\033[0m")
        print(f"     Run: bash tools/setup/install_tools.sh\n")

    if not args.check_only:
        print("\n\033[1mQuick Start:\033[0m")
        print("  python scripts/recon/full_recon.py --target example.com --passive")
        print("  python tools/ai/assistant.py")

    print(f"\n  \033[31m⚠  Only test systems you are authorized to test.\033[0m\n")

if __name__ == "__main__":
    main()
