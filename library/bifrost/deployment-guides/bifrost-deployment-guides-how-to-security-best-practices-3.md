---
title: "Security best practices: 3. Review the rest of the Security Settings page"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/how-to/security-best-practices.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Security best practices: 3. Review the rest of the Security Settings page."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-security-best-practices.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-security-best-practices-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-security-best-practices-4.md
---

# Security best practices

> Source: https://docs.getbifrost.ai/deployment-guides/how-to/security-best-practices.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security best practices: 3. Review the rest of the Security Settings page.

## 3. Review the rest of the Security Settings page

The Security Settings page (/workspace/config/security) exposes several more controls worth checking before going public:

| Setting | Config key | Recommendation for public hosts |
| - | - | - |
| Allow Direct API Keys | allow_direct_keys | Keep off (default). When on, callers can pass their own provider key in a header (x-bf-direct-key: true), bypassing your registered key pool. |
| Allowed Origins | allowed_origins | Set an explicit list. Never * in production. A wildcard lets JavaScript from any page on the internet call your gateway. While dashboard auth is disabled, * does not admit browser requests to the management API; only localhost, the gateway's own origin, and explicitly listed origins do. While inference auth is off, * does not admit browser requests to the MCP gateway either; only localhost and explicitly listed origins do. |
| Allowed Headers | allowed_headers | Narrow to the minimum your callers need (e.g. Authorization, Content-Type, your virtual-key and tracing headers). |
| Required Headers | required_headers | Optionally require headers on every request; missing ones are rejected with 400. |
| Whitelisted Routes | whitelisted_routes | Only add routes that must bypass auth. System routes (/health, login, etc.) are always whitelisted. |

```json theme={null}
{
  "client": {
    "allow_direct_keys": false,
    "allowed_origins": [
      "https://app.example.com",
      "https://internal-dashboard.example.com"
    ],
    "allowed_headers": ["Authorization", "Content-Type", "X-Request-Id"]
  }
}
```

> [!TIP]
>
> Changing allowed_origins or allowed_headers requires a Bifrost restart to take effect.

Enterprise deployments should also tighten the provider-forwarded x-bf-eh-* header allowlist (header_filter_config). See [Tighten both header allowlists](by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-security-hardening.md) for details.

## 4. Terminate TLS and serve from a reverse proxy

Never expose Bifrost's HTTP port directly to the internet. Put a reverse proxy (NGINX, an Ingress controller, or a cloud load balancer) in front of it to terminate TLS, so all traffic, including dashboard logins, virtual keys, and prompts, is encrypted in transit.

See the [Nginx reverse proxy guide](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-how-to-nginx-reverse-proxy.md) for streaming-safe proxy settings, and bind Bifrost itself to an internal interface so it is only reachable through the proxy.
