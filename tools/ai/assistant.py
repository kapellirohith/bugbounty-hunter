#!/usr/bin/env python3
"""
assistant.py — AI-Powered Bug Bounty Assistant
Bug Bounty Hunter Framework | github.com/kapellirohith/bugbounty-hunter

Interactive CLI assistant powered by local LLMs via Ollama.
All analysis runs locally — your findings never leave your machine.

Commands:
  /analyze  <finding>    — Classify and assess a security finding
  /report   <finding>    — Generate a draft professional report
  /cvss     <finding>    — Estimate CVSS 3.1 score
  /impact   <finding>    — Write a business impact statement
  /remediate <finding>   — Write a remediation recommendation
  /chain    <finding>    — Suggest attack chain possibilities
  /bounty   <finding>    — Estimate bounty range
  /help                  — Show this help
  /quit                  — Exit

Author: Kapelli Rohith <github.com/kapellirohith>
License: MIT
"""

import json
import sys
import urllib.request
import urllib.error
import datetime
from pathlib import Path
from typing import Optional

# ─────────────────────────────────────────────
# Constants
# ─────────────────────────────────────────────

VERSION = "1.0.0"
OLLAMA_BASE = "http://localhost:11434"
DEFAULT_MODEL = "qwen3:14b"
HISTORY_FILE = Path.home() / ".bbhunter" / "chat_history.jsonl"

BANNER = """
\033[38;5;82m
  ╔═══════════════════════════════════════════════════╗
  ║   Bug Bounty Hunter — AI Assistant v{version}          ║
  ║   Local LLM · Your data stays on your machine     ║
  ╠═══════════════════════════════════════════════════╣
  ║   Type /help for commands · /quit to exit         ║
  ╚═══════════════════════════════════════════════════╝
\033[0m""".format(version=VERSION)

SYSTEM_PROMPT = """You are an elite bug bounty hunter with 10+ years of experience on HackerOne and Bugcrowd. 
You have earned hundreds of thousands of dollars in bounties across programs at Google, Microsoft, Apple, Meta, and more.

Your role is to help security researchers:
1. Classify and assess potential vulnerability findings
2. Write professional, compelling bug reports
3. Estimate CVSS scores accurately
4. Articulate business impact clearly
5. Suggest valid attack chains
6. Estimate realistic bounty ranges

Your style:
- Be direct and technically precise
- Use correct security terminology
- Cite OWASP, CWE, and CVE references when relevant
- Always recommend testing only on authorized systems
- Format responses clearly with sections

When analyzing findings:
- Consider the full attack scenario, not just the immediate impact
- Think about chaining with other vulnerabilities
- Consider the target's industry and data sensitivity
- Flag if the finding is likely out-of-scope or a known false positive"""


COMMAND_PROMPTS = {
    "/analyze": """Analyze this security finding and provide:

1. **Vulnerability Classification** — Type, CWE, OWASP category
2. **Severity Assessment** — Critical/High/Medium/Low with justification
3. **CVSS 3.1 Estimate** — Base score with vector string
4. **Exploitability** — How easy is this to exploit? What skill level required?
5. **False Positive Check** — Is this likely real or a false positive?
6. **Quick Verification** — How to confirm this is a genuine vulnerability
7. **Similar Findings** — Related bug classes to check simultaneously

Finding: {input}""",

    "/report": """Write a professional bug bounty report for this finding.
Format it for HackerOne submission. Be thorough and compelling.

Structure:
## Summary
## Vulnerability Details
## Steps to Reproduce
## Proof of Concept
## Impact
## Remediation
## References

Finding: {input}""",

    "/cvss": """Calculate the CVSS 3.1 Base Score for this finding.

Provide:
1. Each metric with your chosen value and reasoning:
   - Attack Vector (AV)
   - Attack Complexity (AC)
   - Privileges Required (PR)
   - User Interaction (UI)
   - Scope (S)
   - Confidentiality Impact (C)
   - Integrity Impact (I)
   - Availability Impact (A)
2. Final Base Score
3. Vector String (e.g., CVSS:3.1/AV:N/AC:L/...)
4. Severity Rating

Finding: {input}""",

    "/impact": """Write a compelling business impact statement for this finding.
Focus on real-world consequences that a non-technical program manager will understand.
Include: who is affected, what data/functionality is at risk, potential financial/reputational damage.

Finding: {input}""",

    "/remediate": """Write a detailed remediation recommendation for this finding.
Include:
1. Root cause analysis
2. Short-term mitigation (immediate fix)
3. Long-term remediation (proper fix)
4. Code example if applicable
5. Testing guidance to verify the fix
6. Relevant security standards/frameworks

Finding: {input}""",

    "/chain": """Analyze this finding for attack chain opportunities.
Consider:
1. What other vulnerabilities could this be combined with?
2. What does a full exploitation scenario look like?
3. What is the maximum impact if chained?
4. What additional recon should be performed?

Finding: {input}""",

    "/bounty": """Estimate the likely bounty range for this finding across major programs.
Base your estimate on:
- HackerOne public payout data
- Bugcrowd taxonomy ranges
- Program type (private/public, company size, industry)
- Severity and real-world exploitability

Provide ranges for: Tech Giants (Google/Meta/Microsoft), Mid-size programs, and average programs.

Finding: {input}""",
}


# ─────────────────────────────────────────────
# Ollama client
# ─────────────────────────────────────────────

def check_ollama() -> tuple[bool, list[str]]:
    """Check if Ollama is running and return available models."""
    try:
        req = urllib.request.Request(f"{OLLAMA_BASE}/api/tags")
        with urllib.request.urlopen(req, timeout=5) as r:
            data = json.loads(r.read().decode())
            models = [m["name"] for m in data.get("models", [])]
            return True, models
    except Exception:
        return False, []


def stream_ollama(prompt: str, model: str, system: str) -> str:
    """Stream a response from Ollama, printing tokens as they arrive."""
    payload = json.dumps({
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt}
        ],
        "stream": True
    }).encode()

    req = urllib.request.Request(
        f"{OLLAMA_BASE}/api/chat",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    full_response = []
    print(f"\033[38;5;82m", end="", flush=True)

    try:
        with urllib.request.urlopen(req, timeout=180) as response:
            for line in response:
                line = line.strip()
                if not line:
                    continue
                try:
                    chunk = json.loads(line.decode())
                    token = chunk.get("message", {}).get("content", "")
                    if token:
                        print(token, end="", flush=True)
                        full_response.append(token)
                    if chunk.get("done"):
                        break
                except json.JSONDecodeError:
                    pass
    except urllib.error.URLError as e:
        print(f"\n\033[31mConnection error: {e}\033[0m")
        return ""
    finally:
        print("\033[0m")

    return "".join(full_response)


def query_ollama(prompt: str, model: str, system: str) -> Optional[str]:
    """Non-streaming query to Ollama."""
    payload = json.dumps({
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt}
        ],
        "stream": False
    }).encode()

    req = urllib.request.Request(
        f"{OLLAMA_BASE}/api/chat",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read().decode())["message"]["content"]
    except Exception:
        return None


# ─────────────────────────────────────────────
# History
# ─────────────────────────────────────────────

def save_to_history(command: str, input_text: str, response: str) -> None:
    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "command": command,
        "input": input_text,
        "response": response
    }
    with open(HISTORY_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")


# ─────────────────────────────────────────────
# Template fallback
# ─────────────────────────────────────────────

def template_analyze(finding: str) -> str:
    """Template-based analysis when no AI is available."""
    kw = finding.lower()
    classification = {
        ("sql", "injection", "' or", "1=1", "union select"): ("SQL Injection", "Critical", "CWE-89"),
        ("xss", "script", "alert(", "javascript:", "onerror="): ("XSS (Cross-Site Scripting)", "High", "CWE-79"),
        ("idor", "insecure direct", "user_id=", "account_id="): ("IDOR / Broken Access Control", "High", "CWE-639"),
        ("ssrf", "server-side request", "169.254", "127.0.0.1", "internal"): ("SSRF", "High", "CWE-918"),
        ("xxe", "xml external", "<!entity", "<!doctype"): ("XXE Injection", "High", "CWE-611"),
        ("rce", "remote code", "exec(", "system(", "eval("): ("Remote Code Execution", "Critical", "CWE-78"),
        ("redirect", "open redirect", "url=http", "next=http"): ("Open Redirect", "Medium", "CWE-601"),
        ("csrf", "cross-site request", "missing token", "no csrf"): ("CSRF", "Medium", "CWE-352"),
        ("path traversal", "../", "directory traversal"): ("Path Traversal", "High", "CWE-22"),
    }

    vuln_type, severity, cwe = "Security Finding", "Medium", "CWE-Unknown"
    for keywords, (vt, sev, c) in classification.items():
        if any(k in kw for k in keywords):
            vuln_type, severity, cwe = vt, sev, c
            break

    return f"""
## Analysis (Template Mode)

> Install Ollama + pull a model for full AI-powered analysis.
> Recommended: `ollama pull qwen3:14b`

**Vulnerability Type:** {vuln_type}
**Estimated Severity:** {severity}
**CWE Reference:** [{cwe}](https://cwe.mitre.org/data/definitions/{cwe.split('-')[-1]}.html)

### Recommended Next Steps
1. Verify scope — check program's in-scope assets
2. Document exact reproduction steps
3. Assess real-world impact
4. Write report using `/templates/reports/` in this repo
5. Submit via the bug bounty platform

### Resources
- OWASP: https://owasp.org/www-project-top-ten/
- PortSwigger: https://portswigger.net/web-security
- PayloadsAllTheThings: https://github.com/swisskyrepo/PayloadsAllTheThings

⚠️ Only test systems you have explicit authorization to test.
"""


# ─────────────────────────────────────────────
# Main REPL
# ─────────────────────────────────────────────

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Bug Bounty AI Assistant")
    parser.add_argument("--model", "-m", default=DEFAULT_MODEL, help="Ollama model name")
    parser.add_argument("--no-stream", action="store_true", help="Disable streaming output")
    args = parser.parse_args()

    print(BANNER)

    # Check Ollama
    ollama_ok, available_models = check_ollama()
    if ollama_ok:
        print(f"  \033[32m✓\033[0m  Ollama connected")
        if available_models:
            print(f"  \033[32m✓\033[0m  Models: {', '.join(available_models[:5])}")
        if args.model not in available_models:
            print(f"  \033[33m⚠\033[0m  Model '{args.model}' not found. Run: ollama pull {args.model}")
            if available_models:
                args.model = available_models[0]
                print(f"  \033[33m→\033[0m  Using: {args.model}")
    else:
        print("  \033[33m⚠\033[0m  Ollama not running — using template mode")
        print("       Install Ollama: https://ollama.com")
        print()

    print(f"\n  Model: \033[36m{args.model}\033[0m\n")

    COMMANDS = list(COMMAND_PROMPTS.keys()) + ["/help", "/quit", "/history"]

    while True:
        try:
            user_input = input("\033[36mbb-hunter\033[0m \033[90m›\033[0m ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\033[90mBye.\033[0m")
            break

        if not user_input:
            continue

        # Parse command
        parts = user_input.split(" ", 1)
        cmd = parts[0].lower()
        rest = parts[1].strip() if len(parts) > 1 else ""

        if cmd == "/quit":
            print("\033[90mBye.\033[0m")
            break

        elif cmd == "/help":
            print("""
  \033[36mCommands:\033[0m
    /analyze  <finding>   — Classify and assess a finding
    /report   <finding>   — Generate a draft report
    /cvss     <finding>   — Estimate CVSS score
    /impact   <finding>   — Write impact statement
    /remediate <finding>  — Write remediation advice
    /chain    <finding>   — Suggest attack chains
    /bounty   <finding>   — Estimate bounty range
    /history              — Show recent queries
    /quit                 — Exit
""")

        elif cmd == "/history":
            if HISTORY_FILE.exists():
                entries = HISTORY_FILE.read_text().strip().splitlines()[-5:]
                for e in entries:
                    try:
                        d = json.loads(e)
                        print(f"  \033[90m{d['timestamp'][:16]}\033[0m {d['command']}: {d['input'][:60]}...")
                    except Exception:
                        pass
            else:
                print("  No history yet.")

        elif cmd in COMMAND_PROMPTS:
            if not rest:
                print(f"  Usage: {cmd} <your finding description>")
                continue

            prompt_template = COMMAND_PROMPTS[cmd]
            prompt = prompt_template.format(input=rest)

            print(f"\n\033[90m{'─'*60}\033[0m\n")

            if ollama_ok and args.model in available_models:
                if args.no_stream:
                    response = query_ollama(prompt, args.model, SYSTEM_PROMPT)
                    if response:
                        print(f"\033[38;5;82m{response}\033[0m")
                else:
                    response = stream_ollama(prompt, args.model, SYSTEM_PROMPT)
            else:
                response = template_analyze(rest)
                print(response)

            if response:
                save_to_history(cmd, rest, response)

            print(f"\n\033[90m{'─'*60}\033[0m\n")

        else:
            # Free-form question
            if ollama_ok and args.model in available_models:
                print(f"\n\033[90m{'─'*60}\033[0m\n")
                stream_ollama(user_input, args.model, SYSTEM_PROMPT)
                print(f"\n\033[90m{'─'*60}\033[0m\n")
            else:
                print(f"  Unknown command '{cmd}'. Type /help for commands.")


if __name__ == "__main__":
    main()
