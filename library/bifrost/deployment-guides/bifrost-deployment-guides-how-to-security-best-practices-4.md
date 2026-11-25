---
title: "Security best practices: 5. Send security headers from the reverse proxy"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/how-to/security-best-practices.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Security best practices: 5. Send security headers from the reverse proxy."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-security-best-practices.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-security-best-practices-3.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-security-best-practices-5.md
---

# Security best practices

> Source: https://docs.getbifrost.ai/deployment-guides/how-to/security-best-practices.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security best practices: 5. Send security headers from the reverse proxy.

## 5. Send security headers from the reverse proxy

Add hardening response headers at the proxy layer to defend the dashboard against clickjacking, MIME sniffing, and protocol downgrade. Bifrost is served behind the proxy, so this is the right place to set them once for every response.

> [tab] NGINX
>
> ```nginx theme={null}
> server {
>     listen 443 ssl;
>     server_name bifrost.example.com;
>
>     # Force HTTPS for one year, including subdomains
>     add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
>
>     # Clickjacking / iframe embedding protection
>     add_header X-Frame-Options "DENY" always;
>     add_header Content-Security-Policy "frame-ancestors 'none'" always;
>
>     # Block MIME-type sniffing
>     add_header X-Content-Type-Options "nosniff" always;
>
>     # Limit referrer leakage
>     add_header Referrer-Policy "strict-origin-when-cross-origin" always;
>
>     location / {
>         proxy_pass http://bifrost_backend;
>         # ... streaming-safe proxy settings (see nginx guide)
>     }
> }
> ```

> [tab] Kubernetes (NGINX Ingress)
>
> ```yaml theme={null}
> ingress:
>   enabled: true
>   className: nginx
>   annotations:
>     nginx.ingress.kubernetes.io/configuration-snippet: |
>       more_set_headers "Strict-Transport-Security: max-age=31536000; includeSubDomains";
>       more_set_headers "X-Frame-Options: DENY";
>       more_set_headers "Content-Security-Policy: frame-ancestors 'none'";
>       more_set_headers "X-Content-Type-Options: nosniff";
>       more_set_headers "Referrer-Policy: strict-origin-when-cross-origin";
> ```

| Header | Protects against |
| - | - |
| Strict-Transport-Security | Protocol downgrade / SSL-stripping attacks |
| X-Frame-Options / Content-Security-Policy: frame-ancestors | Clickjacking and embedding the dashboard in a hostile iframe |
| X-Content-Type-Options: nosniff | MIME-type sniffing |
| Referrer-Policy | Leaking dashboard URLs to third-party sites |

## 5. Send security headers from the reverse proxy (cont. 1)

> [!NOTE]
>
> Use the always flag (NGINX) so headers are sent even on error responses. Only enable HSTS once you are confident HTTPS will stay on. Browsers cache it for the full max-age.

## 6. Restrict network exposure

Network-level controls limit the impact of a misconfiguration:

* Don't publish the raw container port. Expose only the reverse proxy; keep Bifrost on an internal network or localhost upstream.
* Firewall / security groups. Allow inbound traffic only on 443 (and 80 for the ACME/HTTP-to-HTTPS redirect). Block everything else.
* Restrict the admin surface. If only your team needs the dashboard, put it behind a VPN, an IP allowlist, or an identity-aware proxy rather than the open internet.
* Run as non-root. The official maximhq/bifrost image already runs as an unprivileged user. Keep it that way and avoid mounting host paths writable.

## Hardening checklist

1. Strong dashboard password (or SSO)

12+ chars with mixed case, number, and symbol. Upgrade to OSS v1.6.0 / Enterprise v1.5.0+ so the policy is enforced.

2. Auth enforced on inference

enforce_auth_on_inference: true: no anonymous path to a model.

3. Direct API keys disabled

allow_direct_keys: false unless you have a specific reason.

4. CORS locked to your origins

Explicit allowed_origins, never * in production.

5. TLS terminated at a reverse proxy

No raw HTTP port exposed to the internet.

6. Security headers set at the proxy

HSTS, frame-ancestors / X-Frame-Options, nosniff, Referrer-Policy.

7. Budgets and rate limits configured

Per-virtual-key limits before the first real request.

8. Network exposure minimized

Firewall to 443, admin surface behind VPN/allowlist where possible.
