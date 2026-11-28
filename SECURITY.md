# 🛡️ AeroSathi Security Policy

AeroSathi takes the security and privacy of families, communities, and air quality infrastructure seriously. This document outlines our security architecture, defensive measures, and responsible vulnerability disclosure process.

---

## 1. Supported Versions

| Version | Supported          | Security Maintenance Status |
| ------- | ------------------ | --------------------------- |
| 2.x     | :white_check_mark: | Active support & hardening  |
| 1.x     | :x:                | Deprecated                  |

---

## 2. Defensive Security Architecture & Hardening

AeroSathi enforces multiple layers of defense to protect user privacy and system integrity:

### 2.1 Content Security Policy (CSP) & Transport Hardening
Every HTTP response is fortified with zero-trust defensive headers:
- **`Content-Security-Policy`**: Restricts scripts to trusted first-party sources, Google Fonts, and safe inline styling tokens. Prevents unauthorized cross-site script execution.
- **`X-Content-Type-Options: nosniff`**: Prevents MIME-type confusion attacks.
- **`X-Frame-Options: DENY`**: Protects against clickjacking and UI redressing.
- **`Strict-Transport-Security`**: Enforces HTTPS with `max-age=31536000; includeSubDomains; preload`.
- **`X-XSS-Protection: 1; mode=block`**: Activates legacy browser anti-XSS filters.
- **`Permissions-Policy`**: Restricts sensitive browser features (`camera=(), microphone=(), payment=()`).
- **`Referrer-Policy: strict-origin-when-cross-origin`**: Protects user referrers from leaking across domains.

### 2.2 Rate Limiting & Denial-of-Service (DoS) Mitigation
- In-memory sliding-window token bucket limits requests to a maximum of **120 requests per minute per IP address**.
- Excessive requests automatically receive HTTP `429 Too Many Requests` with a `Retry-After` header.

### 2.3 Strict Payload Bounds & Memory Protection
- **`Content-Length` Capping**: Enforces a strict 10 MB payload limit for base64 image inspection and a 64 KB limit for standard JSON API requests. Payloads exceeding bounds immediately trigger HTTP `413 Payload Too Large`.
- **Numerical Clamping**: All CADR, ACH, room dimension, and impact calculations are bounded within defensive ranges (e.g. room dimensions clamped between 1.0m and 50.0m) preventing buffer exhaustion, divide-by-zero, or numerical overflow exceptions.

### 2.4 Input Sanitization & Anti-XSS
- All user inputs in the AI Assistant, incident reporter, and community boards are escaped using `escapeHtml()` on the client and strictly validated against regex schemas on the server.
- The GenAI function-calling architecture ensures the LLM never executes arbitrary SQL or raw operating system commands.

### 2.5 Privacy by Design
- Geolocation coordinates are used solely in client-side memory to calculate distance to the nearest CPCB monitoring station; coordinates are never permanently logged or tied to user identities.
- Community incident reports are aggregated anonymously.

---

## 3. Reporting a Vulnerability

If you discover a potential security vulnerability in AeroSathi, please report it responsibly:

1. **Email**: Open a confidential security inquiry to `security@aerosathi.local` or contact the repository owner via GitHub Security Advisories.
2. **Details**: Provide a step-by-step description to reproduce the vulnerability, including payload examples and affected endpoints.
3. **Response SLA**: We acknowledge receipt of vulnerability reports within 24 hours and aim to deploy remediations within 72 hours.
4. **Public Disclosure**: Please do not publicly disclose vulnerabilities until a verified patch has been merged.
