---
title: "Provider configuration: Authorization types"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/provider-compatibility.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Provider configuration: Authorization types."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-provider-compatibility.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-provider-compatibility-3.md
---

# Provider configuration

> Source: https://tailscale.com/docs/aperture/provider-compatibility.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider configuration: Authorization types.

## Authorization types

The authorization field selects the upstream header format. Anthropic uses x-api-key, and direct Google Gemini uses x-goog-api-key. The other named providers in the [provider matrix][docs-provider-matrix] use bearer, which is also the default for generic and self-hosted providers.

| Value                  | Header format                        | Used by                     |
| ---------------------- | ------------------------------------ | --------------------------- |
| bearer               | Authorization: Bearer <key>        | OpenAI and most providers   |
| x-api-key            | x-api-key: <key>                   | Anthropic                   |
| x-goog-api-key       | x-goog-api-key: <key>              | Google Gemini               |
| hec                  | Authorization: Splunk <key>        | Splunk HTTP Event Collector |
| cf-aig-authorization | cf-aig-authorization: Bearer <key> | Cloudflare AI Gateway       |

\[Missing snippet: aperture\_provider\_auth\_note.mdx]

## Credential source

The auth_mode field selects whether Aperture uses the configured apikey or the client's credential. It is independent of authorization, which sets the header format.

| Value          | Behavior                                                                                                                                                                 |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| "" (default) | Inject the configured apikey on every request.                                                                                                                         |
| override     | Explicit form of the default. Inject the configured apikey. Requires a non-empty apikey, or the configuration fails to save.                                         |
| passthrough  | Forward the client's own Authorization or x-api-key header to the upstream unchanged. Fall back to the configured apikey only when the client sends no credential. |
| none         | Strip all upstream credentials, for providers that need none.                                                                                                            |

A passthrough provider without an apikey is passthrough-only. Its models appear in /v1/models, but not in built-in chat. Chat requests have no client credential to forward. For setup instructions, including subscription-plan OAuth tokens, refer to [set up passthrough mode][docs-use-passthrough-mode].

## Custom headers

Some providers require additional headers beyond the standard authorization field. Use add_headers on the provider to include custom headers in every request Aperture sends to that provider. Each entry is a string in "Header-Name: value" format:

```json
{
  "providers": {
    "example-provider": {
      "baseurl": "https://api.example.com",
      "apikey": "<your-key>",
      "authorization": "bearer",
      "models": ["model-name"],
      "add_headers": [
        "Custom-Header: value"
      ]
    }
  }
}
```
