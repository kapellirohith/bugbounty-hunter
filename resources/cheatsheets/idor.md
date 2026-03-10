# IDOR Testing Cheatsheet

> Insecure Direct Object References — the most common high-severity finding in bug bounty.

## What to Look For

### Common IDOR Patterns

```
/api/users/{id}
/api/orders/{order_id}
/api/invoices/{invoice_number}
/api/documents/{doc_id}
/download?file_id=12345
/profile?user=john@example.com
```

### Parameter Types That Often Have IDORs

- Sequential integers: `?id=1234` → try `1235`, `1236`
- UUIDs: sometimes predictable or enumerable
- Usernames/emails: `?user=victim@example.com`
- Encoded values: Base64, hex — decode and modify
- GUIDs: try other users' GUIDs from public pages

## Testing Methodology

### Account A / Account B Pattern

1. Create Account A (attacker)
2. Create Account B (victim) with separate browser/email
3. Perform an action as Account B, note the object ID
4. Use Account A's session with Account B's object ID
5. Observe: does Account A see Account B's data?

### HTTP Methods

Don't just test GET. Test:
```
GET    /api/users/12346          → Read
PUT    /api/users/12346          → Update
PATCH  /api/users/12346          → Partial update
DELETE /api/users/12346          → Delete
POST   /api/users/12346/reset    → Action
```

### Indirect IDORs

```
# Not just changing IDs — look for object references in:
POST /api/orders
{"items": [{"product_id": 123}]}  ← is product_id checked?

# Or references embedded in JWT/session
# Decode JWT: eyJhbGci... → {"user_id": 12345}
# Can you tamper with the JWT if signed with weak key?
```

## CVSS for IDOR

Typical IDOR range:
- **Read-only, non-sensitive:** Medium (~5.3)
- **Read PII/financial data:** High (~7.5)
- **Write/modify other users' data:** High (~8.1)
- **Delete other users' data:** High (~8.1)
- **Admin data read/write:** Critical (~9.1)

## Resources
- [PortSwigger IDOR Guide](https://portswigger.net/web-security/access-control/idor)
- [OWASP Testing Guide — IDOR](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/05-Authorization_Testing/04-Testing_for_Insecure_Direct_Object_References)
