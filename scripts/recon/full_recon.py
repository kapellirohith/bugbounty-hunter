#!/usr/bin/env python3
"""
full_recon.py — Automated Recon Pipeline
Bug Bounty Hunter Framework | github.com/kapellirohith/bugbounty-hunter

Orchestrates a complete reconnaissance pipeline:
  1. Subdomain enumeration (passive + active)
  2. HTTP probing and fingerprinting
  3. Screenshot capture
  4. JavaScript endpoint extraction
  5. Secret scanning
  6. Nuclei vulnerability scanning
  7. HTML report generation

Usage:
  python scripts/recon/full_recon.py --target example.com
  python scripts/recon/full_recon.py --target example.com --passive --notify slack
  python scripts/recon/full_recon.py --target example.com --active --threads 50

Author: Kapelli Rohith <github.com/kapellirohith>
License: MIT
"""

import argparse
import json
import logging
import os
import subprocess
import sys
import time
import datetime
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Optional
from concurrent.futures import ThreadPoolExecutor, as_completed

# ─────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────

VERSION = "1.0.0"
DEFAULT_THREADS = 20
DEFAULT_TIMEOUT = 300  # seconds per tool

BANNER = f"""
\033[38;5;82m
╔══════════════════════════════════════════════════════════╗
║          Bug Bounty Hunter — Recon Engine v{VERSION}          ║
║     github.com/kapellirohith/bugbounty-hunter            ║
╠══════════════════════════════════════════════════════════╣
║  ⚠  Only test systems you are authorized to test.        ║
╚══════════════════════════════════════════════════════════╝
\033[0m"""

# ─────────────────────────────────────────────
# Data classes
# ─────────────────────────────────────────────

@dataclass
class ReconConfig:
    target: str
    output_dir: Path
    passive: bool = True
    active: bool = False
    threads: int = DEFAULT_THREADS
    timeout: int = DEFAULT_TIMEOUT
    skip_screenshots: bool = False
    skip_nuclei: bool = False
    notify: Optional[str] = None
    wordlist: Optional[str] = None


@dataclass
class ReconResult:
    target: str
    start_time: str = field(default_factory=lambda: datetime.datetime.now().isoformat())
    end_time: Optional[str] = None
    subdomains: list = field(default_factory=list)
    live_hosts: list = field(default_factory=list)
    vulnerabilities: list = field(default_factory=list)
    secrets: list = field(default_factory=list)
    js_endpoints: list = field(default_factory=list)
    errors: list = field(default_factory=list)
    tool_versions: dict = field(default_factory=dict)


# ─────────────────────────────────────────────
# Logging setup
# ─────────────────────────────────────────────

def setup_logging(output_dir: Path, verbose: bool = False) -> logging.Logger:
    log_level = logging.DEBUG if verbose else logging.INFO
    logger = logging.getLogger("bbhunter.recon")
    logger.setLevel(log_level)

    fmt = logging.Formatter(
        "\033[90m%(asctime)s\033[0m  %(levelname)s  %(message)s",
        datefmt="%H:%M:%S"
    )

    ch = logging.StreamHandler()
    ch.setFormatter(fmt)
    logger.addHandler(ch)

    fh = logging.FileHandler(output_dir / "recon.log")
    fh.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.addHandler(fh)

    return logger


# ─────────────────────────────────────────────
# Tool helpers
# ─────────────────────────────────────────────

def is_installed(tool: str) -> bool:
    """Check whether a binary is on PATH."""
    return subprocess.run(
        f"which {tool}", shell=True, capture_output=True
    ).returncode == 0


def run_tool(
    cmd: str,
    description: str,
    logger: logging.Logger,
    timeout: int = DEFAULT_TIMEOUT,
    capture: bool = True,
) -> tuple[bool, str]:
    """
    Execute a shell command and return (success, stdout).
    Logs duration and errors.
    """
    logger.info(f"⚙  {description}")
    t0 = time.time()
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=capture,
            text=True,
            timeout=timeout,
        )
        elapsed = time.time() - t0
        if result.returncode == 0:
            logger.info(f"✓  {description} ({elapsed:.1f}s)")
            return True, result.stdout.strip() if capture else ""
        else:
            logger.warning(f"✗  {description} returned code {result.returncode}")
            return False, ""
    except subprocess.TimeoutExpired:
        logger.warning(f"⏱  {description} timed out after {timeout}s")
        return False, ""
    except Exception as exc:
        logger.error(f"!  {description} error: {exc}")
        return False, ""


def get_tool_version(tool: str) -> str:
    """Best-effort tool version string."""
    for flag in ["--version", "-version", "version"]:
        r = subprocess.run(
            f"{tool} {flag}", shell=True, capture_output=True, text=True, timeout=5
        )
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip().splitlines()[0]
    return "unknown"


# ─────────────────────────────────────────────
# Pipeline stages
# ─────────────────────────────────────────────

def enumerate_subdomains(cfg: ReconConfig, result: ReconResult, logger: logging.Logger) -> Path:
    """
    Stage 1: Subdomain enumeration using multiple passive/active sources.
    Returns path to deduplicated subdomain list.
    """
    logger.info("\n━━━  Stage 1: Subdomain Enumeration  ━━━")
    subdomains: set[str] = set()
    out = cfg.output_dir

    # --- Subfinder (passive) ---
    if is_installed("subfinder"):
        sf_out = out / "subfinder.txt"
        ok, _ = run_tool(
            f"subfinder -d {cfg.target} -silent -o {sf_out}",
            "Subfinder passive enumeration",
            logger
        )
        if ok and sf_out.exists():
            subs = sf_out.read_text().splitlines()
            subdomains.update(s.strip() for s in subs if s.strip())
            logger.info(f"   subfinder: {len(subs)} subdomains")
    else:
        logger.warning("subfinder not found — skipping (see tools/setup/install_tools.sh)")

    # --- crt.sh (certificate transparency) ---
    try:
        import urllib.request
        url = f"https://crt.sh/?q=%25.{cfg.target}&output=json"
        with urllib.request.urlopen(url, timeout=30) as r:
            data = json.loads(r.read().decode())
            crt_subs = {
                entry["name_value"].lower().strip()
                for entry in data
                if "*" not in entry.get("name_value", "")
            }
            subdomains.update(crt_subs)
            logger.info(f"   crt.sh: {len(crt_subs)} unique entries")
    except Exception as e:
        logger.warning(f"   crt.sh query failed: {e}")

    # --- Amass passive ---
    if not cfg.passive and is_installed("amass"):
        amass_out = out / "amass.txt"
        run_tool(
            f"amass enum -passive -d {cfg.target} -o {amass_out}",
            "Amass passive enumeration",
            logger,
            timeout=600
        )
        if amass_out.exists():
            a_subs = amass_out.read_text().splitlines()
            subdomains.update(s.strip() for s in a_subs if s.strip())
            logger.info(f"   amass: {len(a_subs)} subdomains")

    # --- Write deduplicated output ---
    deduped = sorted(subdomains)
    subdomain_file = out / "subdomains.txt"
    subdomain_file.write_text("\n".join(deduped))
    result.subdomains = deduped
    logger.info(f"✓  Total unique subdomains: {len(deduped)} → {subdomain_file}")
    return subdomain_file


def probe_http(cfg: ReconConfig, subdomain_file: Path, result: ReconResult, logger: logging.Logger) -> Path:
    """
    Stage 2: HTTP probing — identify live web services.
    """
    logger.info("\n━━━  Stage 2: HTTP Probing  ━━━")
    live_file = cfg.output_dir / "live_hosts.txt"

    if is_installed("httpx"):
        run_tool(
            f"httpx -l {subdomain_file} -silent -title -tech-detect -status-code "
            f"-o {live_file} -threads {cfg.threads}",
            "HTTPx probing",
            logger
        )
        if live_file.exists():
            hosts = live_file.read_text().splitlines()
            result.live_hosts = hosts
            logger.info(f"✓  Live hosts: {len(hosts)}")
    else:
        logger.warning("httpx not found — writing raw subdomains as fallback")
        import shutil
        shutil.copy(subdomain_file, live_file)

    return live_file


def capture_screenshots(cfg: ReconConfig, live_file: Path, logger: logging.Logger) -> None:
    """Stage 3: Screenshot capture for visual review."""
    if cfg.skip_screenshots:
        return
    logger.info("\n━━━  Stage 3: Screenshot Capture  ━━━")
    screenshots_dir = cfg.output_dir / "screenshots"
    screenshots_dir.mkdir(exist_ok=True)

    if is_installed("gowitness"):
        run_tool(
            f"gowitness file -f {live_file} -P {screenshots_dir} --threads {cfg.threads}",
            "Gowitness screenshot capture",
            logger
        )
    else:
        logger.warning("gowitness not found — skipping screenshots")


def extract_js_endpoints(cfg: ReconConfig, live_file: Path, result: ReconResult, logger: logging.Logger) -> None:
    """Stage 4: JavaScript crawling and endpoint extraction."""
    logger.info("\n━━━  Stage 4: JavaScript Analysis  ━━━")
    js_dir = cfg.output_dir / "js"
    js_dir.mkdir(exist_ok=True)

    if is_installed("katana"):
        run_tool(
            f"katana -l {live_file} -silent -js-crawl -o {js_dir}/endpoints.txt "
            f"-c {cfg.threads}",
            "Katana JS crawling",
            logger
        )

    if is_installed("gospider"):
        run_tool(
            f"gospider -S {live_file} -o {js_dir}/gospider -t {cfg.threads} --js --sitemap",
            "GoSpider web crawling",
            logger
        )

    # Aggregate JS endpoints
    endpoints: set[str] = set()
    for f in js_dir.rglob("*.txt"):
        endpoints.update(f.read_text().splitlines())
    result.js_endpoints = sorted(endpoints)
    logger.info(f"✓  JS endpoints found: {len(endpoints)}")


def scan_secrets(cfg: ReconConfig, result: ReconResult, logger: logging.Logger) -> None:
    """Stage 5: Secret and credential scanning."""
    logger.info("\n━━━  Stage 5: Secret Scanning  ━━━")
    secrets_file = cfg.output_dir / "secrets.json"

    if is_installed("trufflehog"):
        ok, out = run_tool(
            f"trufflehog filesystem {cfg.output_dir}/js --json 2>/dev/null",
            "TruffleHog secret scanning",
            logger
        )
        if ok:
            secrets_file.write_text(out)
            try:
                for line in out.splitlines():
                    item = json.loads(line)
                    result.secrets.append(item)
                if result.secrets:
                    logger.warning(f"🔑 SECRETS FOUND: {len(result.secrets)} — review {secrets_file}")
            except Exception:
                pass
    else:
        logger.warning("trufflehog not found — skipping secret scan")


def run_nuclei(cfg: ReconConfig, live_file: Path, result: ReconResult, logger: logging.Logger) -> None:
    """Stage 6: Nuclei vulnerability scanning with curated templates."""
    if cfg.skip_nuclei:
        return
    logger.info("\n━━━  Stage 6: Nuclei Vulnerability Scan  ━━━")
    nuclei_out = cfg.output_dir / "nuclei_results.txt"
    nuclei_json = cfg.output_dir / "nuclei_results.json"

    if is_installed("nuclei"):
        run_tool(
            f"nuclei -l {live_file} "
            f"-severity low,medium,high,critical "
            f"-o {nuclei_out} -jsonl -output {nuclei_json} "
            f"-silent -c {cfg.threads}",
            "Nuclei scanning (low→critical)",
            logger,
            timeout=600
        )

        if nuclei_json.exists():
            vulns = []
            for line in nuclei_json.read_text().splitlines():
                try:
                    vulns.append(json.loads(line))
                except Exception:
                    pass
            result.vulnerabilities = vulns
            if vulns:
                crit = [v for v in vulns if v.get("info", {}).get("severity") == "critical"]
                high = [v for v in vulns if v.get("info", {}).get("severity") == "high"]
                logger.warning(f"🚨 Nuclei findings: {len(vulns)} total | {len(crit)} critical | {len(high)} high")
            else:
                logger.info("✓  No high/critical Nuclei findings")
    else:
        logger.warning("nuclei not found — skipping vulnerability scan")


# ─────────────────────────────────────────────
# Report generation
# ─────────────────────────────────────────────

def generate_html_report(cfg: ReconConfig, result: ReconResult) -> Path:
    """Generate a polished HTML report from recon results."""
    result.end_time = datetime.datetime.now().isoformat()
    duration = "N/A"
    try:
        start = datetime.datetime.fromisoformat(result.start_time)
        end = datetime.datetime.fromisoformat(result.end_time)
        secs = int((end - start).total_seconds())
        duration = f"{secs // 60}m {secs % 60}s"
    except Exception:
        pass

    crit = [v for v in result.vulnerabilities if v.get("info", {}).get("severity") == "critical"]
    high = [v for v in result.vulnerabilities if v.get("info", {}).get("severity") == "high"]

    vuln_rows = ""
    for v in result.vulnerabilities[:100]:
        info = v.get("info", {})
        sev = info.get("severity", "info")
        color = {"critical": "#ff4455", "high": "#ff8800", "medium": "#ffcc00",
                 "low": "#00cc66", "info": "#8888aa"}.get(sev, "#8888aa")
        vuln_rows += f"""
        <tr>
          <td><span style="color:{color};font-weight:700">{sev.upper()}</span></td>
          <td>{info.get('name','—')}</td>
          <td style="font-family:monospace;font-size:0.8em">{v.get('matched-at','—')[:80]}</td>
        </tr>"""

    subdomain_list = "".join(f"<li>{s}</li>" for s in result.subdomains[:200])

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Recon Report — {cfg.target}</title>
<style>
  :root {{
    --bg: #0a0e17; --surface: #111827; --border: #1e2d3d;
    --green: #00ff88; --blue: #00aaff; --red: #ff4455;
    --text: #c9d1d9; --muted: #6e7681;
    --font-mono: 'JetBrains Mono', 'Fira Code', monospace;
    --font-sans: 'IBM Plex Sans', system-ui, sans-serif;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ background: var(--bg); color: var(--text); font-family: var(--font-sans); padding: 2rem; line-height: 1.6; }}
  .header {{ border-bottom: 1px solid var(--border); padding-bottom: 1.5rem; margin-bottom: 2rem; }}
  .header h1 {{ font-size: 1.8rem; color: var(--green); font-family: var(--font-mono); }}
  .header .meta {{ color: var(--muted); font-size: 0.85rem; margin-top: 0.5rem; }}
  .stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 1rem; margin-bottom: 2rem; }}
  .stat {{ background: var(--surface); border: 1px solid var(--border); border-radius: 8px; padding: 1rem; text-align: center; }}
  .stat .num {{ font-size: 2rem; font-weight: 700; color: var(--green); font-family: var(--font-mono); }}
  .stat .label {{ color: var(--muted); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.1em; }}
  .stat.danger .num {{ color: var(--red); }}
  .stat.warn .num {{ color: #ff8800; }}
  h2 {{ color: var(--blue); font-family: var(--font-mono); font-size: 1rem; letter-spacing: 0.1em; text-transform: uppercase; margin: 2rem 0 1rem; border-left: 3px solid var(--blue); padding-left: 0.75rem; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 0.85rem; margin-bottom: 2rem; }}
  th {{ background: var(--surface); color: var(--muted); font-weight: 600; padding: 0.6rem 0.75rem; text-align: left; border-bottom: 1px solid var(--border); }}
  td {{ padding: 0.5rem 0.75rem; border-bottom: 1px solid var(--border); vertical-align: top; }}
  ul.subdomains {{ columns: 3; list-style: none; font-family: var(--font-mono); font-size: 0.8rem; }}
  ul.subdomains li {{ padding: 0.15rem 0; color: var(--text); }}
  ul.subdomains li:before {{ content: "→ "; color: var(--green); }}
  .footer {{ margin-top: 3rem; padding-top: 1rem; border-top: 1px solid var(--border); color: var(--muted); font-size: 0.8rem; }}
  .tag {{ display: inline-block; padding: 0.1rem 0.5rem; border-radius: 4px; font-size: 0.75rem; font-family: var(--font-mono); }}
</style>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
</head>
<body>

<div class="header">
  <h1>🛡 Recon Report // {cfg.target}</h1>
  <div class="meta">
    Started: {result.start_time} &nbsp;·&nbsp; Duration: {duration} &nbsp;·&nbsp;
    Generated by Bug Bounty Hunter — <a href="https://github.com/kapellirohith/bugbounty-hunter" style="color:var(--blue)">github.com/kapellirohith/bugbounty-hunter</a>
  </div>
</div>

<div class="stats">
  <div class="stat"><div class="num">{len(result.subdomains)}</div><div class="label">Subdomains</div></div>
  <div class="stat"><div class="num">{len(result.live_hosts)}</div><div class="label">Live Hosts</div></div>
  <div class="stat {'danger' if crit else ''}"><div class="num">{len(crit)}</div><div class="label">Critical</div></div>
  <div class="stat {'warn' if high else ''}"><div class="num">{len(high)}</div><div class="label">High</div></div>
  <div class="stat"><div class="num">{len(result.vulnerabilities)}</div><div class="label">Total Findings</div></div>
  <div class="stat"><div class="num">{len(result.secrets)}</div><div class="label">Secrets</div></div>
  <div class="stat"><div class="num">{len(result.js_endpoints)}</div><div class="label">JS Endpoints</div></div>
</div>

{"<h2>⚠ Vulnerability Findings</h2><table><thead><tr><th>Severity</th><th>Name</th><th>Matched At</th></tr></thead><tbody>" + vuln_rows + "</tbody></table>" if result.vulnerabilities else ""}

<h2>Subdomains ({len(result.subdomains)})</h2>
<ul class="subdomains">{subdomain_list}</ul>

<h2>Next Steps</h2>
<table>
<tr><th>#</th><th>Action</th></tr>
<tr><td>1</td><td>Review all nuclei_results.txt findings manually</td></tr>
<tr><td>2</td><td>Investigate secrets.json for leaked credentials</td></tr>
<tr><td>3</td><td>Browse screenshots/ for interesting admin panels, login pages</td></tr>
<tr><td>4</td><td>Manually test live hosts for business logic flaws</td></tr>
<tr><td>5</td><td>Run bug_analyzer.py on any interesting findings</td></tr>
</table>

<div class="footer">
  ⚠ Only test systems you are explicitly authorized to test. Unauthorized access is illegal.
  &nbsp;·&nbsp; Bug Bounty Hunter v{VERSION} by Kapelli Rohith
</div>
</body>
</html>"""

    report_file = cfg.output_dir / "report.html"
    report_file.write_text(html)

    # Also save JSON summary
    json_file = cfg.output_dir / "summary.json"
    json_file.write_text(json.dumps(asdict(result), indent=2))

    return report_file


# ─────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────

def parse_args():
    parser = argparse.ArgumentParser(
        description="Bug Bounty Hunter — Full Recon Pipeline",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Example:\n  python full_recon.py --target hackerone.com --passive"
    )
    parser.add_argument("--target", "-t", required=True, help="Target domain (e.g. example.com)")
    parser.add_argument("--output", "-o", default="results", help="Base output directory (default: results/)")
    parser.add_argument("--passive", action="store_true", default=True, help="Passive mode only (default)")
    parser.add_argument("--active", action="store_true", help="Enable active scanning (port scan, etc.)")
    parser.add_argument("--threads", type=int, default=DEFAULT_THREADS, help="Concurrent threads")
    parser.add_argument("--skip-screenshots", action="store_true", help="Skip gowitness screenshots")
    parser.add_argument("--skip-nuclei", action="store_true", help="Skip Nuclei scan")
    parser.add_argument("--notify", choices=["slack", "discord", "telegram"], help="Send completion notification")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose logging")
    return parser.parse_args()


def main():
    args = parse_args()
    print(BANNER)

    # Validate target
    target = args.target.lower().strip().removeprefix("https://").removeprefix("http://").rstrip("/")

    # Setup output directory
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = Path(args.output) / target / ts
    output_dir.mkdir(parents=True, exist_ok=True)

    cfg = ReconConfig(
        target=target,
        output_dir=output_dir,
        passive=args.passive,
        active=args.active,
        threads=args.threads,
        skip_screenshots=args.skip_screenshots,
        skip_nuclei=args.skip_nuclei,
        notify=args.notify,
    )
    result = ReconResult(target=target)
    logger = setup_logging(output_dir, args.verbose)

    logger.info(f"Target:     {target}")
    logger.info(f"Mode:       {'Passive' if cfg.passive and not cfg.active else 'Active'}")
    logger.info(f"Output:     {output_dir}")
    logger.info(f"Threads:    {cfg.threads}")

    print()
    print(f"\033[90m  ⚠  REMINDER: Only test systems you are authorized to test.\033[0m\n")

    # ── Run pipeline ──
    try:
        subdomain_file = enumerate_subdomains(cfg, result, logger)
        live_file = probe_http(cfg, subdomain_file, result, logger)
        capture_screenshots(cfg, live_file, logger)
        extract_js_endpoints(cfg, live_file, result, logger)
        scan_secrets(cfg, result, logger)
        run_nuclei(cfg, live_file, result, logger)
        report = generate_html_report(cfg, result)
    except KeyboardInterrupt:
        logger.warning("\nInterrupted. Partial results saved.")
        report = generate_html_report(cfg, result)

    # ── Summary ──
    print(f"""
\033[38;5;82m
  ╔══════════════════════════════════════════╗
  ║            Recon Complete                ║
  ╠══════════════════════════════════════════╣
  ║  Target:        {target:<25} ║
  ║  Subdomains:    {len(result.subdomains):<25} ║
  ║  Live hosts:    {len(result.live_hosts):<25} ║
  ║  Vulns found:   {len(result.vulnerabilities):<25} ║
  ║  Secrets:       {len(result.secrets):<25} ║
  ║  Results dir:   {str(output_dir)[:25]:<25} ║
  ╚══════════════════════════════════════════╝
\033[0m
  Open report: \033[34m{report}\033[0m
""")


if __name__ == "__main__":
    main()
