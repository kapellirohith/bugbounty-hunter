# Public Bug Bounty Writeup Index

> Curated list of high-quality public writeups to learn from.
> Reading writeups is the single best way to level up quickly.

## How to Use This Index

For each writeup, ask yourself:
1. How did they find the target endpoint?
2. What made them suspect a vulnerability?
3. What was the exact payload or technique?
4. How did they prove impact?
5. How was the report structured?

## Critical Findings

| Finding | Program | Author | Link |
|---------|---------|--------|------|
| RCE via ImageMagick | Various | Multiple | [HackerOne Hacktivity](https://hackerone.com/hacktivity) |
| SQLi in HackerOne itself | HackerOne | [Search H1] | hackerone.com/hacktivity |
| SSRF → Internal AWS | Multiple | Multiple | pentester.land |
| XXE in Office 365 | Microsoft | Various | msrc.microsoft.com |

## High Severity

| Finding | Type | Learn |
|---------|------|-------|
| IDOR exposing all user orders | IDOR | How to test sequential IDs |
| Stored XSS → account takeover | XSS | Chaining XSS to bigger impact |
| OAuth token theft | OAuth | Redirect URI validation flaws |
| Password reset bypass | Auth | Race conditions in reset flows |

## Where to Find More Writeups

- **HackerOne Hacktivity:** https://hackerone.com/hacktivity?type=public
- **Pentester Land:** https://pentester.land/writeups
- **Bug Bounty Writeups (GitHub):** https://github.com/devanshbatham/Awesome-Bugbounty-Writeups
- **Medium / InfoSec Writeups:** https://infosecwriteups.com
- **Reddit r/netsec:** https://reddit.com/r/netsec

## Add Your Writeup

After your first disclosure, submit a PR to add it here!

```markdown
| [Finding title] | [Type] | [Your name] | [URL to writeup] |
```
