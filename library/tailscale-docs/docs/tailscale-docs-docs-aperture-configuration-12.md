---
title: "Aperture configuration reference: grants (cont. 8)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: grants (cont. 8)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-11.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-13.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: grants (cont. 8).

## grants (cont. 8)

| Field                          | Type       | Description                                                                                                                                                                                                                                                                                                                          |
| ------------------------------ | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Access-Control-Allow-Headers | string     | Value for the Access-Control-Allow-Headers response header.                                                                                                                                                                                                                                                                        |

#### CORS headers

CORS header injection lets browser-based clients access Aperture's LLM endpoints directly. You configure CORS for each grant, so users can have different CORS policies or none. CORS does not grant model access. The user still needs a models grant, either in the same grant entry or a different one.

Aperture sets CORS headers only when both set_cors: true and a non-empty cors_paths list are configured. The cors_paths field uses the same glob syntax as models, but matches URL paths, which must begin with /. When a CORS grant matches, Aperture automatically returns 200 OK with the configured headers for OPTIONS preflight requests.

## grants (cont. 9)

```json
{
  "src": ["browser-app@example.com"],
  "app": {
    "tailscale.com/cap/aperture": [
      {
        "set_cors": true,
        "cors_paths": ["/v1/**", "/bedrock/**"],
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Methods": "POST, OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type, Authorization"
      }
    ]
  }
}
```

> Warning:
>
> Using Access-Control-Allow-Origin: * lets any website make requests to Aperture on behalf of the matched user. Restrict the origin to specific domains when possible (for example, "https://app.example.com").

#### Custom app capabilities

Grants can include capability keys beyond tailscale.com/cap/aperture. Aperture passes these through to hooks when you include the "grants" send type:

```json
{
  "src": ["admin@example.com"],
  "app": {
    "tailscale.com/cap/aperture": [
      { "role": "admin" },
      { "models": "**" },
    ],
    // Custom capability: forwarded to hooks via "grants" send type
    "mycompany.com/cap/policy": [
      { "tier": "enterprise", "department": "engineering" },
    ],
  },
},
```

When a hook includes "grants" in its send array, these custom capabilities appear in the hook metadata. External systems can use these capabilities to make authorization decisions.
