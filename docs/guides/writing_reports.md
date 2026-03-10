# How to Write Winning Bug Reports

> The difference between a $500 report and a $5,000 report is often the *report quality*, not the finding.

## The Golden Rules

1. **Be precise.** Every step should work copy-paste. No assumptions.
2. **Be concise.** Triagers read 50+ reports a day. Respect their time.
3. **Show impact.** Help them understand *why* this matters.
4. **Be professional.** No urgency demands, no threats, no "pay me or I'll disclose."

## Report Structure

### 1. Title
Write it like a newspaper headline — specific, factual, impactful.

❌ Bad: `XSS vulnerability`
✅ Good: `Stored XSS in user profile bio field allows account takeover`

❌ Bad: `IDOR found`
✅ Good: `IDOR in /api/v2/orders/{id} allows any authenticated user to read all order history`

### 2. Summary (2–3 sentences)
- What is the vulnerability?
- Where is it?
- What can an attacker do?

### 3. Steps to Reproduce
This is the most important section. Be obsessively precise.

```markdown
**Prerequisites:**
- Account A (attacker): attacker@test.com
- Account B (victim): victim@test.com  
- Tool: Firefox + Burp Suite Community

**Steps:**
1. Log in as Account A at https://example.com/login
2. Navigate to https://example.com/settings/profile
3. Intercept the POST request to /api/v1/profile/update
4. Change the `user_id` parameter from `1001` to `1002`
5. Forward the modified request

**Observed:** Server responds with Account B's profile data (HTTP 200)
**Expected:** Server returns HTTP 403 Forbidden
```

### 4. Proof of Concept
- Screenshots: Annotate them. Circle the key part.
- Video: OBS or Loom. Keep it under 3 minutes.
- Request/Response: Use Burp's "copy as curl" or copy raw request

### 5. Impact
Think about impact from the *business owner's* perspective:

❌ Weak: "Attacker can read user data"
✅ Strong: "An attacker can enumerate all 2.3M user records including names, emails, addresses, and payment method details — constituting a reportable data breach under GDPR Article 33 with potential fines up to 4% of annual revenue."

### 6. Remediation
Give them a specific fix, not "validate input better."

❌ Weak: "Add authorization check"
✅ Strong: "On every user-scoped endpoint, verify `request.user.id == resource.owner_id` before returning data. Consider implementing a centralized authorization middleware."

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Vague steps | Be so specific a junior dev can reproduce it |
| No PoC | Always include screenshot or request |
| Accessing real user data | STOP at proof of concept |
| Testing out of scope | Read scope page before every test |
| Demanding fast payout | Be patient; follow the program timeline |
| Duplicate report frustration | It happens; move on |

## Severity Self-Assessment

Before submitting, ask: "If this were my own company's app, how bad would this be?"

| Severity | Example |
|----------|---------|
| Critical | RCE, SQLi on prod, auth bypass affecting all users |
| High | IDOR exposing sensitive PII, stored XSS + session theft |
| Medium | CSRF on important action, reflected XSS, open redirect |
| Low | Info disclosure, missing security header, rate limit bypass |
| Info | No direct impact, best-practice deviation |

## After Submitting

1. **Be patient.** Most programs respond in 3–10 days.
2. **Be available.** Respond quickly if triager asks questions.
3. **Be gracious.** Even if severity is downgraded, don't fight — ask for reasoning.
4. **Learn.** Every interaction teaches you what that program values.
