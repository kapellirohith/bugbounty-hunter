# Recon Notes — [Target Name]

**Date:** [YYYY-MM-DD]
**Program:** [HackerOne / Bugcrowd / etc.]
**Scope Page:** [URL]
**In Scope:** [List key in-scope domains]
**Out of Scope:** [List key out-of-scope items]

---

## Asset Discovery

### Subdomains Found: [N]
Interesting ones:
- [ ] admin.target.com — admin panel
- [ ] api.target.com — API server
- [ ] staging.target.com — staging env
- [ ] dev.target.com — dev env (likely out of scope, check)

### Technologies
| Subdomain | Tech Stack | Interesting? |
|-----------|-----------|-------------|
| www | React, Node.js | No |
| api | Express, PostgreSQL | Yes |

---

## Interesting Endpoints Found

| URL | Method | Notes |
|-----|--------|-------|
| /api/v1/users/{id} | GET | No auth check? |
| /api/internal/stats | GET | 401 but try different creds |
| /admin/users | GET | Admin panel — in scope? |

---

## JS Files Analyzed

- `https://cdn.target.com/app.js` — Found `/api/v2/internal/debug` endpoint
- `https://target.com/static/vendor.js` — AWS key? Check → `AKIA...`

---

## Potential Findings to Test

- [ ] IDOR: Change user_id in /api/v1/users/{id}
- [ ] Auth bypass: Try unauthenticated access to /api/internal/*
- [ ] XSS: Test bio field in profile update
- [ ] Rate limit: Test login endpoint for brute force protection

---

## Notes
[Free text for anything that doesn't fit above]
