# Recon Methodology Guide

> Good recon = more bugs. This is where most beginners cut corners. Don't.

## The Goal

Map every possible entry point into the target's systems before you start testing.
Attack surface you haven't found = bugs you'll never find.

## Step 1 — Asset Discovery

### Subdomain Enumeration

Run multiple tools in parallel — each finds different subdomains:

```bash
# Passive (fast, no direct target contact)
subfinder -d target.com -silent | anew subdomains.txt
amass enum -passive -d target.com | anew subdomains.txt

# Certificate Transparency
curl -s "https://crt.sh/?q=%.target.com&output=json" | \
  jq -r '.[].name_value' | sort -u | anew subdomains.txt

# Wayback Machine
waybackurls target.com | grep -oP '^https?://[^/]+' | sort -u | anew subdomains.txt
```

### DNS Brute Force (Active — only if authorized)
```bash
dnsx -l subdomains.txt -silent | anew resolved.txt
```

## Step 2 — Live Host Detection

```bash
# Probe all subdomains for HTTP/HTTPS
httpx -l subdomains.txt -silent -title -status-code -tech-detect -o live.txt

# Screenshot everything for visual review
gowitness file -f live.txt -P screenshots/
```

**Look for:**
- Admin panels (`/admin`, `/dashboard`, `/management`)
- Login pages
- API endpoints
- Development/staging environments (`dev.`, `staging.`, `test.`)
- Old or forgotten services

## Step 3 — JavaScript Analysis

JavaScript files contain hidden endpoints, API keys, and internal URLs:

```bash
# Crawl and extract JS files
katana -u https://target.com -js-crawl -silent -o js_urls.txt

# Extract endpoints from JS
cat js_urls.txt | grep "\.js" | while read url; do
  curl -s "$url" | grep -oP '(?<=["'\''`])/[a-zA-Z0-9/_-]+(?=["'\''`])'
done | sort -u > js_endpoints.txt

# Scan for secrets
trufflehog filesystem /path/to/js/files --json
```

## Step 4 — Google Dorking

Find exposed sensitive files and forgotten endpoints:

```
site:target.com ext:pdf
site:target.com ext:xlsx OR ext:csv
site:target.com inurl:admin
site:target.com inurl:debug
site:target.com inurl:api
site:target.com "internal use only"
site:target.com filetype:env
```

## Step 5 — GitHub Recon

Companies often accidentally commit secrets, internal URLs, and API keys:

```bash
# Search GitHub for the company name
# Look for: API keys, tokens, internal hostnames, credentials

# Useful search queries on GitHub:
# org:CompanyName password
# org:CompanyName secret
# org:CompanyName api_key
# org:CompanyName internal

# Use TruffleHog to scan repos
trufflehog github --org=CompanyName --json
```

## Step 6 — Shodan/Censys

Find internet-exposed services:

```
# Shodan queries
ssl:"target.com"              # All certs mentioning target
org:"Company Name"             # By organization
hostname:target.com            # By hostname
```

## Recon Checklist

- [ ] Subdomain enumeration (3+ tools)
- [ ] DNS resolution of all subdomains
- [ ] HTTP probing (titles, status codes, tech)
- [ ] Screenshots reviewed visually
- [ ] JavaScript files analyzed for endpoints/secrets
- [ ] Wayback Machine queried for old endpoints
- [ ] GitHub org searched for leaked secrets
- [ ] Google dorking completed
- [ ] Shodan/Censys checked (if API key available)
- [ ] Port scan on interesting hosts (if in scope)
