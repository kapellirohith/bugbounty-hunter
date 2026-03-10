# Bug Report: [Vulnerability Title]

> **Severity:** [Critical / High / Medium / Low / Informational]  
> **Program:** [Program Name on HackerOne/Bugcrowd]  
> **Reporter:** [Your username]  
> **Date:** [YYYY-MM-DD]  
> **Status:** New

---

## 1. Executive Summary

*2–3 sentences. What is the vulnerability? What can an attacker do? Why does it matter for this program specifically?*

---

## 2. Vulnerability Details

| Field | Value |
|-------|-------|
| **Type** | e.g. Insecure Direct Object Reference (IDOR) |
| **CWE** | [CWE-639](https://cwe.mitre.org/data/definitions/639.html) |
| **CVSS 3.1** | `8.1` — `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N` |
| **Affected Endpoint** | `GET /api/v2/users/{id}/profile` |
| **Authentication** | Required (Standard User) |
| **User Interaction** | None |

---

## 3. Technical Description

*Detailed technical explanation. How does the vulnerability work? Why does the code fail? Include relevant request/response context.*

---

## 4. Steps to Reproduce

**Prerequisites:**
- Account A: `attacker@example.com` (your account)
- Account B: `victim@example.com` (any other account)
- Tool: Browser or Burp Suite

**Steps:**

1. Log in as Account A at `https://target.example.com/login`
2. Navigate to your profile: `https://target.example.com/dashboard/profile`
3. Intercept the following request in Burp Suite:
   ```
   GET /api/v2/users/12345/profile HTTP/1.1
   Host: target.example.com
   Authorization: Bearer <Account A token>
   ```
4. Change `12345` to another user's ID (e.g. `12346`)
5. Forward the request

**Observed:** The response returns Account B's full profile data including email, phone number, and address.  
**Expected:** A 403 Forbidden response.

---

## 5. Proof of Concept

### Request
```http
GET /api/v2/users/12346/profile HTTP/1.1
Host: target.example.com
Authorization: Bearer eyJhbGciOiJSUzI1NiJ9...
Accept: application/json
```

### Response
```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": 12346,
  "email": "victim@example.com",
  "phone": "+1-555-0100",
  "address": "123 Main St, Springfield",
  "payment_methods": [...]
}
```

*[Attach screenshot or video recording]*

---

## 6. Impact

**Direct Impact:**
- Any authenticated user can access the profile data of any other user
- Exposed data includes: email, phone, physical address, payment methods

**Affected Users:** All registered users (~X million based on public data)

**Business Impact:**
- Violation of user privacy and applicable data protection regulations (GDPR, CCPA)
- Potential regulatory fines and reputational damage
- Enables targeted phishing attacks using harvested PII

---

## 7. Remediation

**Root Cause:** The API does not verify that the authenticated user owns the requested resource — it only checks that a valid session token exists.

**Fix:** Implement authorization checks on every user-scoped endpoint:
```python
# Example fix (pseudo-code)
def get_user_profile(request, user_id):
    if request.user.id != user_id and not request.user.is_admin:
        return 403  # Forbidden
    return UserProfile.objects.get(id=user_id)
```

**References:**
- [OWASP IDOR](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/05-Authorization_Testing/04-Testing_for_Insecure_Direct_Object_References)
- [CWE-639](https://cwe.mitre.org/data/definitions/639.html)
- [PortSwigger IDOR Guide](https://portswigger.net/web-security/access-control/idor)

---

## 8. Timeline

| Date | Event |
|------|-------|
| [Date] | Vulnerability discovered |
| [Date] | PoC verified |
| [Date] | Report submitted |

---

*Submitted in good faith as part of responsible security research.*  
*Generated with [Bug Bounty Hunter](https://github.com/kapellirohith/bugbounty-hunter)*
