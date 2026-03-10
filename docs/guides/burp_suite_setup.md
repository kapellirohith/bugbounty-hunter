# Burp Suite Setup Guide

> Burp Suite is your most important tool. Master it before anything else.

## Installation

1. Download Community edition (free): https://portswigger.net/burp/communitydownload
2. Install Java 17+ if not present: https://adoptium.net
3. Launch Burp → Temporary project → Use Burp defaults

## Configure Browser Proxy

### Firefox (Recommended)
1. Settings → Network Settings → Manual proxy
2. HTTP Proxy: `127.0.0.1` Port: `8080`
3. Also use this proxy for HTTPS: ✓

### Chrome / Chromium
```bash
# Launch Chrome with Burp proxy
google-chrome --proxy-server="127.0.0.1:8080"
```

## Install CA Certificate

1. With proxy on, visit: `http://burpsuite`
2. Click "CA Certificate" → Download
3. Firefox: Settings → Privacy → Certificates → Import
4. Chrome: Settings → Security → Manage certificates → Import

**Test:** Visit `https://google.com` — if no SSL error, you're set.

## Essential Settings

### Proxy → Options
- Intercept: Turn OFF (toggle with Ctrl+T when needed)
- Response interception: On (catch JS files, API responses)

### Target → Scope
Always add your target to scope before testing:
1. Right-click a request → "Add to scope"
2. Or manually: Target → Scope → Add → `https://*.example.com`

## Key Tabs You'll Use Daily

| Tab | What it does |
|-----|-------------|
| **Proxy → HTTP History** | Every request your browser made |
| **Repeater** | Manually replay and modify requests |
| **Intruder** | Fuzzing and brute force (rate-limited in Community) |
| **Scanner** | Passive scanning (Community has limited active scan) |
| **Target → Site Map** | Visual map of the application |

## Repeater Tips

- Right-click any request in History → "Send to Repeater"
- Ctrl+R to send, Ctrl+Shift+R for new tab
- Highlight a value, Ctrl+U to URL-encode it
- Right-click → "Change request method" to switch GET↔POST

## Useful Burp Extensions (BApp Store)

| Extension | Purpose |
|-----------|---------|
| Autorize | Test for IDOR/access control automatically |
| Param Miner | Find hidden parameters |
| JSON Web Tokens | Decode and tamper JWTs |
| Logger++ | Enhanced request logging |
| Upload Scanner | Test file upload endpoints |

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Ctrl+T | Toggle intercept |
| Ctrl+R | Send to Repeater |
| Ctrl+I | Send to Intruder |
| Ctrl+Shift+Space | Send to Scanner |
| Ctrl+U | URL encode selection |
| Ctrl+Shift+U | URL decode selection |
