---
title: "Security best practices: 3. Review the rest of the Security Settings page"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/how-to/security-best-practices.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Security best practices: 3. Review the rest of the Security Settings page."
relates_to: ["bifrost-deployment-guides-how-to-security-best-practices", "bifrost-deployment-guides-how-to-security-best-practices-2", "bifrost-deployment-guides-how-to-security-best-practices-4"]
---

# Security best practices

> Source: https://docs.getbifrost.ai/deployment-guides/how-to/security-best-practices.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Security best practices: 3. Review the rest of the Security Settings page.

## 3. Review the rest of the Security Settings page

The Security Settings page (`/workspace/config/security`) exposes several more controls worth checking before going public:

| Setting | Config key | Recommendation for public hosts |
| - | - | - |
| **Allow Direct API Keys** | `allow_direct_keys` | Keep **off** (default). When on, callers can pass their own provider key in a header (`x-bf-direct-key: true`), bypassing your registered key pool. |
| **Allowed Origins** | `allowed_origins` | Set an explicit list. Never `*` in production. A wildcard lets JavaScript from any page on the internet call your gateway. |
| **Allowed Headers** | `allowed_headers` | Narrow to the minimum your callers need (e.g. `Authorization`, `Content-Type`, your virtual-key and tracing headers). |
| **Required Headers** | `required_headers` | Optionally require headers on every request; missing ones are rejected with 400. |
| **Whitelisted Routes** | `whitelisted_routes` | Only add routes that must bypass auth. System routes (`/health`, login, etc.) are always whitelisted. |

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

<Tip>
  Changing `allowed_origins` or `allowed_headers` requires a Bifrost restart to take effect.
</Tip>

Enterprise deployments should also tighten the provider-forwarded `x-bf-eh-*` header allowlist (`header_filter_config`). See [Tighten both header allowlists](/enterprise/moving-from-oss/security-hardening) for details.

***

## 4. Terminate TLS and serve from a reverse proxy

Never expose Bifrost's HTTP port directly to the internet. Put a reverse proxy (NGINX, an Ingress controller, or a cloud load balancer) in front of it to terminate TLS, so all traffic, including dashboard logins, virtual keys, and prompts, is encrypted in transit.

See the [Nginx reverse proxy guide](/deployment-guides/how-to/nginx-reverse-proxy) for streaming-safe proxy settings, and bind Bifrost itself to an internal interface so it is only reachable through the proxy.

***

## 5. Send security headers from the reverse proxy

Add hardening response headers at the proxy layer to defend the dashboard against clickjacking, MIME sniffing, and protocol downgrade. Bifrost is served behind the proxy, so this is the right place to set them once for every response.

<Tabs>
  <Tab title="NGINX">
    ```nginx theme={null}
    server {
        listen 443 ssl;
        server_name bifrost.example.com;

        # Force HTTPS for one year, including subdomains
        add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;

        # Clickjacking / iframe embedding protection
        add_header X-Frame-Options "DENY" always;
        add_header Content-Security-Policy "frame-ancestors 'none'" always;

        # Block MIME-type sniffing
        add_header X-Content-Type-Options "nosniff" always;

        # Limit referrer leakage
        add_header Referrer-Policy "strict-origin-when-cross-origin" always;

        location / {
            proxy_pass http://bifrost_backend;
            # ... streaming-safe proxy settings (see nginx guide)
        }
    }
    ```
  </Tab>

  <Tab title="Kubernetes (NGINX Ingress)">
    ```yaml theme={null}
    ingress:
      enabled: true
      className: nginx
      annotations:
        nginx.ingress.kubernetes.io/configuration-snippet: |
          more_set_headers "Strict-Transport-Security: max-age=31536000; includeSubDomains";
          more_set_headers "X-Frame-Options: DENY";
          more_set_headers "Content-Security-Policy: frame-ancestors 'none'";
          more_set_headers "X-Content-Type-Options: nosniff";
          more_set_headers "Referrer-Policy: strict-origin-when-cross-origin";
    ```
  </Tab>
</Tabs>
