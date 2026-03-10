# Bug Bounty Methodology

> This document describes a systematic, repeatable approach to bug bounty hunting.
> Adapt it to your style, but don't skip steps — especially early in a program.

## The Core Loop

```
Understand → Recon → Map → Attack → Verify → Report
     ↑                                              |
     └──────────────── Learn ←─────────────────────┘
```

---

## Phase 1 — Understand the Target

Before opening Burp Suite, spend time *understanding the business*.

**Questions to answer:**
- What does this company do? What is their core product?
- What data do they handle? (PII, financial, health, etc.)
- What would be the most damaging breach scenario?
- What is in scope? (Read the scope page 3 times)
- What is explicitly out of scope?
- What is the bounty range and triage SLA?

**Where to research:**
- The company's website and blog
- Their engineering blog (Medium, Substack)
- GitHub organization page
- LinkedIn (tech stack, team size)
- Shodan/Censys (internet exposure)
- CrunchBase (acquisitions — acquired companies often have older, less-secure infra)

---

## Phase 2 — Reconnaissance

Run the full recon pipeline:
```bash
python scripts/recon/full_recon.py --target example.com --passive
```

**Manual recon checklist:**
- [ ] Subdomain enumeration (subfinder + amass + crt.sh)
- [ ] Port scan (nmap -sV -T4 — only if in scope)
- [ ] Technology fingerprinting (whatweb, wappalyzer)
- [ ] JavaScript file analysis (look for hidden endpoints, API keys)
- [ ] GitHub organization recon (look for leaked secrets, old code)
- [ ] Google dorking: `site:target.com filetype:pdf`, `site:target.com inurl:api`
- [ ] Shodan: `org:"Company Name"` or `ssl:"target.com"`
- [ ] Wayback Machine: find old, forgotten endpoints

---

## Phase 3 — Map the Application

Understand how the application works before trying to break it.

**Spider the app:**
- Browse every page as an unauthenticated user
- Register an account, browse as authenticated user
- If multi-tier (free/premium/admin), get each tier
- Map all endpoints: URLs, API routes, parameters

**Identify authentication boundaries:**
- What can unauthenticated users access?
- What's the difference between user roles?
- Where are access control decisions made?

---

## Phase 4 — Attack

**Prioritization (highest ROI first):**

1. **Access control issues (IDOR, BAC)** — Most common high-value finding
2. **Authentication flaws** — Password reset, 2FA bypass, session management
3. **Business logic flaws** — Only a human can find these
4. **Injection** — SQLi, XXE, SSTI (often caught by scanners but not always)
5. **Information disclosure** — Error messages, debug endpoints, stack traces
6. **SSRF** — Especially valuable in cloud environments

---

## Phase 5 — Verify

Before reporting, confirm:
- [ ] The vulnerability is reproducible with fresh steps
- [ ] The endpoint is in scope
- [ ] You have not accessed real user data (stop at PoC)
- [ ] You understand the full impact
- [ ] Your reproduction steps work for someone else

---

## Phase 6 — Report

Use the templates in `templates/reports/`.

**A great report has:**
- Precise, one-paragraph summary
- Exact numbered reproduction steps
- PoC showing the vulnerability (not the data)
- Clear, business-focused impact statement
- Specific remediation recommendation

The difference between a $500 and $5,000 report is often the quality of the report, not the finding itself.
