---
title: "Security best practices: 5. Send security headers from the reverse proxy (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/how-to/security-best-practices.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Security best practices: 5. Send security headers from the reverse proxy (cont. 1)."
relates_to: ["bifrost-deployment-guides-how-to-security-best-practices", "bifrost-deployment-guides-how-to-security-best-practices-3"]
---

# Security best practices

> Source: https://docs.getbifrost.ai/deployment-guides/how-to/security-best-practices.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Security best practices: 5. Send security headers from the reverse proxy (cont. 1).

## 5. Send security headers from the reverse proxy (cont. 1)

| Header | Protects against |
| - | - |
| `Strict-Transport-Security` | Protocol downgrade / SSL-stripping attacks |
| `X-Frame-Options` / `Content-Security-Policy: frame-ancestors` | Clickjacking and embedding the dashboard in a hostile iframe |
| `X-Content-Type-Options: nosniff` | MIME-type sniffing |
| `Referrer-Policy` | Leaking dashboard URLs to third-party sites |

<Note>
  Use the `always` flag (NGINX) so headers are sent even on error responses. Only enable HSTS once you are confident HTTPS will stay on. Browsers cache it for the full `max-age`.
</Note>

***

## 6. Restrict network exposure

Network-level controls limit the impact of a misconfiguration:

* **Don't publish the raw container port.** Expose only the reverse proxy; keep Bifrost on an internal network or `localhost` upstream.
* **Firewall / security groups.** Allow inbound traffic only on `443` (and `80` for the ACME/HTTP-to-HTTPS redirect). Block everything else.
* **Restrict the admin surface.** If only your team needs the dashboard, put it behind a VPN, an IP allowlist, or an identity-aware proxy rather than the open internet.
* **Run as non-root.** The official `maximhq/bifrost` image already runs as an unprivileged user. Keep it that way and avoid mounting host paths writable.

***

## Hardening checklist

<Steps>
  <Step title="Strong dashboard password (or SSO)">
    12+ chars with mixed case, number, and symbol. Upgrade to OSS v1.6.0 / Enterprise v1.5.0+ so the policy is enforced.
  </Step>

  <Step title="Auth enforced on inference">
    `enforce_auth_on_inference: true`: no anonymous path to a model.
  </Step>

  <Step title="Direct API keys disabled">
    `allow_direct_keys: false` unless you have a specific reason.
  </Step>

  <Step title="CORS locked to your origins">
    Explicit `allowed_origins`, never `*` in production.
  </Step>

  <Step title="TLS terminated at a reverse proxy">
    No raw HTTP port exposed to the internet.
  </Step>

  <Step title="Security headers set at the proxy">
    HSTS, frame-ancestors / X-Frame-Options, nosniff, Referrer-Policy.
  </Step>

  <Step title="Budgets and rate limits configured">
    Per-virtual-key limits before the first real request.
  </Step>

  <Step title="Network exposure minimized">
    Firewall to 443, admin surface behind VPN/allowlist where possible.
  </Step>
</Steps>

***

## Related guides

* [Nginx reverse proxy](/deployment-guides/how-to/nginx-reverse-proxy)
* [Enterprise security hardening](/enterprise/moving-from-oss/security-hardening)
* [Virtual keys](/features/governance/virtual-keys)
* [Budgets and limits](/features/governance/budget-and-limits)
* [Security at Bifrost](/security): how Bifrost itself is built and scanned

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
