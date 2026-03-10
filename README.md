<!-- markdownlint-disable MD033 MD041 -->
<div align="center">

```
██████╗ ██████╗ ███████╗██╗  ██╗    ██╗  ██╗██╗   ██╗███╗   ██╗████████╗███████╗██████╗
██╔══██╗██╔══██╗██╔════╝██║  ██║    ██║  ██║██║   ██║████╗  ██║╚══██╔══╝██╔════╝██╔══██╗
██████╔╝██████╔╝█████╗  ███████║    ███████║██║   ██║██╔██╗ ██║   ██║   █████╗  ██████╔╝
██╔══██╗██╔══██╗██╔══╝  ██╔══██║    ██╔══██║██║   ██║██║╚██╗██║   ██║   ██╔══╝  ██╔══██╗
██████╔╝██║  ██║███████╗██║  ██║    ██║  ██║╚██████╔╝██║ ╚████║   ██║   ███████╗██║  ██║
╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
```

**The professional bug bounty framework trusted by hunters worldwide.**

*From your first subdomain to your first critical — structured, automated, and battle-tested.*

---

[![Release](https://img.shields.io/github/v/release/kapellirohith/bugbounty-hunter?color=00ff88&label=latest&style=flat-square)](https://github.com/kapellirohith/bugbounty-hunter/releases)
[![Stars](https://img.shields.io/github/stars/kapellirohith/bugbounty-hunter?color=00ff88&style=flat-square)](https://github.com/kapellirohith/bugbounty-hunter/stargazers)
[![Forks](https://img.shields.io/github/forks/kapellirohith/bugbounty-hunter?color=00aaff&style=flat-square)](https://github.com/kapellirohith/bugbounty-hunter/network)
[![Issues](https://img.shields.io/github/issues/kapellirohith/bugbounty-hunter?color=ff4455&style=flat-square)](https://github.com/kapellirohith/bugbounty-hunter/issues)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-00ff88?style=flat-square)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-00aaff?style=flat-square)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-00ff88?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![CI](https://img.shields.io/github/actions/workflow/status/kapellirohith/bugbounty-hunter/ci.yml?style=flat-square&label=CI)](https://github.com/kapellirohith/bugbounty-hunter/actions)
[![Docker](https://img.shields.io/badge/docker-ready-00aaff?style=flat-square&logo=docker&logoColor=white)](tools/docker/)
[![Made in India](https://img.shields.io/badge/made%20in-India%20🇮🇳-ff9933?style=flat-square)](https://github.com/kapellirohith)

<br/>

[**🚀 Quick Start**](#-quick-start) &nbsp;·&nbsp;
[**📖 Documentation**](https://kapellirohith.github.io/bugbounty-hunter) &nbsp;·&nbsp;
[**🗺️ Roadmap**](#-6-month-learning-roadmap) &nbsp;·&nbsp;
[**🤖 AI Tools**](#-ai-powered-tools) &nbsp;·&nbsp;
[**💬 Community**](#-community) &nbsp;·&nbsp;
[**💖 Sponsors**](#-sponsors)

</div>

---

## 📌 What Is This?

`bugbounty-hunter` is a **production-grade, open-source framework** for ethical security researchers at every level. It combines:

- A **structured 6-month curriculum** built from real-world experience
- **Automated recon pipelines** that do in 5 minutes what takes hours manually
- An **AI-powered assistant** (runs locally — your data never leaves your machine)
- **Professional report templates** used by top-ranked hunters
- A **model fine-tuning pipeline** trained on 10,000+ public HackerOne disclosures

Whether you're submitting your first report or chasing your hundredth critical, this toolkit accelerates every step of your workflow.

> ⚠️ **Ethics First.** This framework is for **authorized security testing only**. Always have explicit written permission before testing any system you don't own. Unauthorized access is illegal regardless of intent.

---

## 📋 Table of Contents

- [Why This Exists](#-why-this-exists)
- [Quick Start](#-quick-start)
- [Features](#-features)
- [6-Month Learning Roadmap](#-6-month-learning-roadmap)
- [Automation Scripts](#-automation-scripts)
- [AI-Powered Tools](#-ai-powered-tools)
- [Report Templates](#-report-templates)
- [Tool Setup](#-tool-setup)
- [Docker](#-docker)
- [Model Training](#-model-training)
- [Contributing](#-contributing)
- [Sponsors](#-sponsors)
- [Community](#-community)

---

## 💡 Why This Exists

I started bug bounty hunting with no roadmap. Every resource I found was either paywalled, outdated, or assumed I already knew what I was doing. After months of stitching together guides from Reddit threads and YouTube comments, I finally found my footing — and made my first valid submission.

This repo is everything I wish existed when I started.

**It is designed to:**
- Remove the "I don't know where to start" paralysis
- Automate the tedious parts of recon so you can focus on the interesting parts
- Give you the same tools and templates used by experienced hunters
- Build toward a community-maintained, AI-augmented hunting workflow

---

## 🚀 Quick Start

### Option 1 — Clone & Run (Recommended)

```bash
git clone https://github.com/kapellirohith/bugbounty-hunter.git
cd bugbounty-hunter

# Install Python dependencies
pip install -r requirements.txt

# Run the interactive setup wizard
python tools/setup/wizard.py

# Install all recon tools (Go required)
bash tools/setup/install_tools.sh

# Run your first recon
python scripts/recon/full_recon.py --target hackerone.com --passive
```

### Option 2 — Docker (No setup required)

```bash
docker pull ghcr.io/kapellirohith/bugbounty-hunter:latest
docker run -it --rm \
  -v $(pwd)/results:/app/results \
  ghcr.io/kapellirohith/bugbounty-hunter \
  python scripts/recon/full_recon.py --target hackerone.com --passive
```

### Option 3 — AI Assistant Only

```bash
# Requires Ollama (https://ollama.com)
ollama pull qwen3:14b

python tools/ai/assistant.py
# > Analyze this finding: [describe what you found]
```

---

## ✨ Features

<table>
<tr>
<td width="50%">

### 🔍 Recon Automation
- Passive + active subdomain enumeration
- HTTP probing and screenshot capture
- JavaScript endpoint extraction
- Parameter discovery
- Secret scanning (API keys, tokens)
- Technology fingerprinting
- Port scanning integration
- Generates structured HTML reports

</td>
<td width="50%">

### 🤖 AI-Powered Analysis
- Local LLM integration (Ollama/LM Studio)
- Vulnerability classification engine
- CVSS score estimation
- Impact analysis generator
- Professional report writer
- Works 100% offline
- Supports Qwen3, DeepSeek-R1, Llama 3.3

</td>
</tr>
<tr>
<td width="50%">

### 📄 Report Templates
- Severity-tiered templates (Critical → Info)
- Program-specific templates (HackerOne, Bugcrowd)
- CVSS calculator integration
- CWE/CVE cross-reference
- Proof-of-concept sections
- Remediation recommendations
- One-command PDF export

</td>
<td width="50%">

### 🧠 Learning Framework
- Structured 6-month curriculum
- Curated lab list with difficulty ratings
- Weekly challenge structure
- Public writeup index (10,000+ entries)
- Progress tracking CLI
- Mentor-level code comments throughout

</td>
</tr>
</table>

---

## 🗺️ 6-Month Learning Roadmap

> This is the path. Follow it in order. Skip nothing in the first 3 months.

### 📍 Phase 0 — How the Web Works (Weeks 1–3)

Before you touch a single hacking tool, you need to understand the web at a protocol level. Most beginners skip this. Don't.

| Topic | Resource | Est. Time |
|-------|----------|-----------|
| HTTP/1.1 deep dive | [MDN HTTP Guide](https://developer.mozilla.org/en-US/docs/Web/HTTP) | 3 days |
| DNS fundamentals | [Cloudflare Learning](https://www.cloudflare.com/learning/dns/what-is-dns/) | 1 day |
| TLS/SSL basics | [TLS 1.3 explained](https://tls13.xargs.org/) | 2 days |
| Cookies, sessions, auth | [PortSwigger Auth](https://portswigger.net/web-security/authentication) | 3 days |
| Browser DevTools mastery | [Chrome DevTools Docs](https://developer.chrome.com/docs/devtools/) | 2 days |
| Set up Burp Suite | [Official Tutorial](https://portswigger.net/burp/documentation/desktop/getting-started) | 1 day |

**Checkpoint:** You should be able to intercept any HTTPS request with Burp, read it completely, and modify it.

---

### 📍 Phase 1 — Core Vulnerability Classes (Weeks 4–12)

Work through these in order. Each builds on the previous.

| # | Vulnerability | Labs | Notes |
|---|---------------|------|-------|
| 1 | SQL Injection | [PortSwigger SQLi](https://portswigger.net/web-security/sql-injection) | Complete ALL 18 labs |
| 2 | Cross-Site Scripting | [PortSwigger XSS](https://portswigger.net/web-security/cross-site-scripting) | Complete ALL 30 labs |
| 3 | CSRF | [PortSwigger CSRF](https://portswigger.net/web-security/csrf) | Focus on token bypass |
| 4 | IDOR / BAC | [PortSwigger Access Control](https://portswigger.net/web-security/access-control) | Most bounties come from here |
| 5 | SSRF | [PortSwigger SSRF](https://portswigger.net/web-security/ssrf) | Including blind SSRF |
| 6 | XXE Injection | [PortSwigger XXE](https://portswigger.net/web-security/xxe) | Often chained with other bugs |
| 7 | Insecure Deserialization | [PortSwigger Deserial.](https://portswigger.net/web-security/deserialization) | Complex but high value |
| 8 | Business Logic Flaws | [PortSwigger Logic](https://portswigger.net/web-security/logic-flaws) | Cannot be automated |
| 9 | OAuth 2.0 Flaws | [PortSwigger OAuth](https://portswigger.net/web-security/oauth) | Growing attack surface |
| 10 | HTTP Request Smuggling | [PortSwigger HRS](https://portswigger.net/web-security/request-smuggling) | Advanced, very high bounties |

**Checkpoint:** You can complete 80%+ of PortSwigger labs without hints.

---

### 📍 Phase 2 — Recon Mastery (Weeks 13–16)

The best hunters find bugs others miss because they find attack surface others miss.

```
Attack Surface Discovery
├── Asset Discovery
│   ├── Subdomain Enumeration (subfinder, amass, assetfinder, crt.sh)
│   ├── IP Range Mapping (ASN lookup, BGP data)
│   └── Acquisition Tracking (Crunchbase, LinkedIn)
├── Service Enumeration
│   ├── HTTP Probing (httpx)
│   ├── Port Scanning (nmap, masscan)
│   └── Technology Detection (wappalyzer, whatweb)
├── Content Discovery
│   ├── Directory Fuzzing (ffuf + SecLists)
│   ├── Parameter Discovery (arjun, paramspider)
│   └── JavaScript Analysis (linkfinder, secretfinder, trufflehog)
└── Historical Data
    ├── Wayback Machine (waybackurls, gau)
    ├── GitHub Dorking (gitrob, trufflehog)
    └── Shodan/Censys (internet-exposed services)
```

**Recommended reading:** [The Bug Hunter's Methodology](https://github.com/jhaddix/tbhm) by Jason Haddix

---

### 📍 Phase 3 — First Programs (Weeks 17–20)

You're ready to hunt. Start here:

| Platform | Best for Beginners | Link |
|----------|-------------------|------|
| **HackerOne** | Largest program selection, great triage | [hackerone.com](https://hackerone.com) |
| **Bugcrowd** | Good for beginners, clear scope pages | [bugcrowd.com](https://bugcrowd.com) |
| **YesWeHack** | Strong in India & Europe | [yeswehack.com](https://yeswehack.com) |
| **Intigriti** | European focus, fair triagers | [intigriti.com](https://intigriti.com) |
| **Open Bug Bounty** | No vetting needed, start immediately | [openbugbounty.org](https://openbugbounty.org) |

**First program advice:** Pick a large company with a wide scope. Read every disclosed report on their HackerOne page. Understand their architecture. Then hunt.

---

### 📍 Phase 4 — Specialization (Month 5–6+)

Once you have a few valid reports, pick a lane:

| Specialty | Why | Resources |
|-----------|-----|-----------|
| **API Security** | Massive attack surface, often undertested | [OWASP API Top 10](https://owasp.org/www-project-api-security/) |
| **Mobile (Android/iOS)** | Less competition, high payouts | [HackTricks Mobile](https://book.hacktricks.xyz/mobile-pentesting) |
| **Cloud Misconfigs** | S3, Azure, GCP — lucrative | [flaws.cloud](http://flaws.cloud), [flaws2.cloud](http://flaws2.cloud) |
| **OAuth/SSO Flaws** | Complex, high value | [OAuth Security Workshop](https://oauth.secworkshop.events/) |
| **Smart Contracts** | Emerging field, massive bounties | [Ethernaut](https://ethernaut.openzeppelin.com/) |

---

## 🛠️ Automation Scripts

### Full Recon Pipeline

```bash
# Complete automated recon
python scripts/recon/full_recon.py \
  --target example.com \
  --passive \           # No active scanning (safe for prod)
  --output ./results \
  --notify slack        # Get notified when done
```

**Pipeline stages:**

```
[1] Subdomain Enumeration   → subfinder + amass + crt.sh
[2] DNS Resolution          → massdns
[3] HTTP Probing            → httpx (title, status, tech)
[4] Screenshot Capture      → gowitness
[5] Port Scanning           → nmap (optional, --active flag)
[6] JS Endpoint Extraction  → katana + linkfinder
[7] Secret Scanning         → trufflehog
[8] Vulnerability Scan      → nuclei (curated templates)
[9] Report Generation       → HTML + JSON output
```

### Targeted Scripts

```bash
# Subdomain enumeration only
python scripts/recon/subdomains.py --target example.com --all-sources

# JavaScript analysis
python scripts/recon/js_analysis.py --url https://example.com --secrets

# Parameter discovery
python scripts/recon/params.py --url https://example.com/api/v1/

# Scope validation
python scripts/scope/check.py --url https://target.example.com --platform hackerone

# Generate report from findings
python scripts/reporting/generate.py \
  --findings results/nuclei_results.txt \
  --template templates/reports/critical.md \
  --output report.pdf
```

---

## 🤖 AI-Powered Tools

All AI tools run **100% locally** using Ollama. Your findings never leave your machine.

### Interactive Assistant

```bash
python tools/ai/assistant.py

# Available commands:
# /analyze  [description]  — Classify and assess a finding
# /report   [finding]      — Generate a draft report
# /cvss     [finding]      — Estimate CVSS score
# /impact   [finding]      — Write impact statement
# /remediate [finding]     — Write remediation advice
# /chain    [finding]      — Suggest attack chain possibilities
# /bounty   [finding]      — Estimate bounty range
```

### Batch Analysis

```bash
# Analyze multiple findings from a file
python tools/ai/batch_analyze.py --input findings.txt --output analysis.json

# Auto-generate reports for all findings
python tools/ai/auto_report.py --findings analysis.json --output reports/
```

### Recommended Models (for your M3 Pro / RTX setup)

| Model | Size | Best For | Command |
|-------|------|----------|---------|
| `qwen3:30b-a3b` | ~8GB | Best balance (recommended) | `ollama pull qwen3:30b-a3b` |
| `qwen3:14b` | ~9GB | Fast everyday use | `ollama pull qwen3:14b` |
| `deepseek-r1:32b` | ~20GB | Complex reasoning tasks | `ollama pull deepseek-r1:32b` |
| `llama3.3:70b` | ~42GB | Maximum capability | `ollama pull llama3.3:70b` |

---

## 📄 Report Templates

Professional templates aligned with HackerOne and Bugcrowd submission standards.

| Template | Severity | File |
|----------|----------|------|
| Critical RCE | 🔴 Critical | [templates/reports/critical.md](templates/reports/critical.md) |
| High Severity | 🟠 High | [templates/reports/high.md](templates/reports/high.md) |
| Medium Severity | 🟡 Medium | [templates/reports/medium.md](templates/reports/medium.md) |
| Low / Info | 🟢 Low | [templates/reports/low.md](templates/reports/low.md) |
| API Vulnerability | 🔵 API | [templates/reports/api.md](templates/reports/api.md) |
| Full Detail | ⚪ Any | [templates/reports/full.md](templates/reports/full.md) |

**A good report includes:**
1. Clear one-paragraph summary (what, where, impact)
2. Exact reproduction steps (numbered, no assumptions)
3. Proof of concept (request/response or code)
4. Business impact (who is affected and how)
5. Concrete remediation recommendation

---

## ⚙️ Tool Setup

```bash
# One-command install (requires Go 1.21+)
bash tools/setup/install_tools.sh
```

### Full Toolkit Reference

| Category | Tool | Purpose | Install |
|----------|------|---------|---------|
| **Proxy** | Burp Suite Pro/Community | Traffic interception & analysis | [portswigger.net](https://portswigger.net/burp) |
| **Subdomain** | Subfinder | Fast passive enumeration | `go install ...subfinder@latest` |
| **Subdomain** | Amass | Deep OSINT enumeration | `go install ...amass/v4/...@master` |
| **Probing** | HTTPx | HTTP probing + fingerprinting | `go install ...httpx@latest` |
| **Scanning** | Nuclei | Template-based vuln scanning | `go install ...nuclei@latest` |
| **Crawling** | Katana | Next-gen web crawler | `go install ...katana@latest` |
| **Fuzzing** | ffuf | Fast web fuzzer | `go install ...ffuf/v2@latest` |
| **Screenshots** | Gowitness | Headless screenshots | `go install ...gowitness@latest` |
| **Secrets** | TruffleHog | Secret & credential scanning | [trufflesecurity.com](https://trufflesecurity.com) |
| **JS Analysis** | LinkFinder | Extract endpoints from JS | `pip install linkfinder` |
| **Wordlists** | SecLists | Comprehensive wordlist collection | `git clone ...SecLists` |
| **Payloads** | PayloadsAllTheThings | Exploit payload library | `git clone ...PayloadsAllTheThings` |

---

## 🐳 Docker

Run the entire toolkit without installing anything locally.

```bash
# Build
docker build -t bugbounty-hunter -f tools/docker/Dockerfile .

# Run recon
docker run -it --rm \
  -v $(pwd)/results:/app/results \
  bugbounty-hunter \
  python scripts/recon/full_recon.py --target example.com --passive

# Interactive shell
docker run -it --rm bugbounty-hunter bash

# Docker Compose (with AI assistant)
cd tools/docker && docker-compose up
```

---

## 🧠 Model Training

Train your own bug bounty AI assistant on real-world disclosed vulnerabilities.

```bash
# Step 1: Scrape public HackerOne disclosures (ethical, publicly available)
python model/dataset/scrape_h1.py --pages 500 --output data/h1_reports.jsonl

# Step 2: Clean and format dataset
python model/dataset/prepare.py --input data/h1_reports.jsonl --output data/train.jsonl

# Step 3: Fine-tune with Unsloth (4-bit, runs on consumer hardware)
python model/training/finetune.py \
  --base-model unsloth/Qwen2.5-14B-Instruct \
  --dataset data/train.jsonl \
  --output model/checkpoints/bbhunter-v1

# Step 4: Run inference
python model/inference/run.py --model model/checkpoints/bbhunter-v1 --interactive
```

**Training hardware requirements:**
- Minimum: 16GB RAM, 8GB VRAM (RTX 3080 / M2 Pro)
- Recommended: 32GB RAM, 16GB VRAM (RTX 4090 / M3 Max)
- Cloud: Use vast.ai (~$0.30/hr for RTX 4090)

---

## 🤝 Contributing

This project exists because of the community. Every contribution matters.

```bash
# Fork → Clone → Branch → Commit → PR
git clone https://github.com/YOUR_USERNAME/bugbounty-hunter.git
git checkout -b feat/your-feature
# ... make changes ...
git commit -m "feat: add your feature"
git push origin feat/your-feature
# Open a Pull Request on GitHub
```

### What We Welcome

| Type | Examples |
|------|---------|
| 📝 Writeups | Add public disclosed writeups to `resources/writeups/` |
| 🛠️ Scripts | New automation scripts in `scripts/` |
| 📚 Resources | Cheatsheets, wordlists, payloads |
| 🐛 Bug fixes | Fix issues, improve error handling |
| 📖 Docs | Improve guides, fix typos |
| 🌍 Translations | README in other languages |
| 🧪 Tests | Add test coverage in `tests/` |

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a PR.

---

## 💖 Sponsors

This project is free and open source. If it helped you land a bounty, consider sponsoring to keep it maintained and growing.

<div align="center">

### 🥇 Gold Sponsors

*Your logo here — [Become a Gold Sponsor](https://github.com/sponsors/kapellirohith)*

### 🥈 Silver Sponsors

*Your logo here — [Become a Silver Sponsor](https://github.com/sponsors/kapellirohith)*

### 🥉 Bronze Sponsors & Backers

*Your name here — [Become a Backer](https://opencollective.com/bugbounty-hunter)*

---

**Sponsorship tiers:**

| Tier | Monthly | Benefits |
|------|---------|----------|
| ☕ Backer | $5 | Name in README |
| 🥉 Bronze | $25 | Name + link in README |
| 🥈 Silver | $100 | Logo in README + early access to new features |
| 🥇 Gold | $500 | Logo + link on website + acknowledgment in all releases |
| 💎 Diamond | $1,000 | Everything above + 1hr/month consulting call |

[**→ Sponsor on GitHub**](https://github.com/sponsors/kapellirohith) &nbsp;·&nbsp;
[**→ Sponsor on Open Collective**](https://opencollective.com/bugbounty-hunter)

</div>

---

## 💬 Community

<div align="center">

| Platform | Link | Purpose |
|----------|------|---------|
| 💬 GitHub Discussions | [Discuss](https://github.com/kapellirohith/bugbounty-hunter/discussions) | Questions, ideas, showcases |
| 🐛 GitHub Issues | [Issues](https://github.com/kapellirohith/bugbounty-hunter/issues) | Bug reports, feature requests |
| 🐦 Twitter/X | [@kapellirohith](https://twitter.com/kapellirohith) | Updates and tips |
| 💼 LinkedIn | [kapelli-rohith](https://linkedin.com/in/kapelli-rohith-2789a1316) | Professional network |

</div>

---

## 📊 Repository Statistics

<div align="center">

![Repobeats](https://repobeats.axiom.co/api/embed/bugbounty-hunter.svg)

</div>

---

## 🏆 Hall of Fame

*Hunters who found their first bug using this framework — [add yours](https://github.com/kapellirohith/bugbounty-hunter/discussions/categories/hall-of-fame)*

---

## 📄 License

MIT License © 2025 [Kapelli Rohith](https://github.com/kapellirohith)

See [LICENSE](LICENSE) for full text.

---

## ⚖️ Legal Disclaimer

This toolkit is intended for **authorized security testing and educational purposes only**. The author is not responsible for any misuse. By using this software, you agree to only test systems for which you have explicit written authorization.

Unauthorized computer access is illegal under India's IT Act 2000, the US Computer Fraud and Abuse Act, the UK Computer Misuse Act, and equivalent laws worldwide.

---

<div align="center">

**If this repo helped you — a ⭐ star takes 2 seconds and helps others discover it.**

*Built by [Kapelli Rohith](https://github.com/kapellirohith) · SRM University, B.Tech ECE · India 🇮🇳*

</div>
