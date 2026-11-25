---
title: "Using Tailscale with captive portals: Disable captive portal detection"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/captive-portals.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Using Tailscale with captive portals: Disable captive portal detection."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-captive-portals.md
---

# Using Tailscale with captive portals

> Source: https://tailscale.com/docs/integrations/captive-portals.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using Tailscale with captive portals: Disable captive portal detection.

## Disable captive portal detection

You can turn off captive portal detection if you always use your computer in the same location or want to avoid detection-related traffic to our servers by configuring the disable-captive-portal-detection [node attribute][docs-policy-syntax-node-attributes] in your tailnet [access control policies][docs-access-control]:

```json
{
  "nodeAttrs": [
    {
      "target": [
        "autogroup:member"
      ],
      "attr": [
        "disable-captive-portal-detection"
      ]
    }
  ]
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

[docs-access-control]: /docs/features/access-control

[docs-policy-syntax-node-attributes]: /docs/reference/syntax/policy-file#nodeattrs

[docs-cli]: /docs/reference/tailscale-cli

[docs-coordination-server]: /docs/reference/glossary#coordination-server

[docs-derp]: /docs/reference/derp-servers

[docs-dns]: /docs/reference/dns-in-tailscale

[xt-rfc-8952-captive]: https://www.rfc-editor.org/rfc/rfc8952.html

[xt-example-com]: http://www.example.com

[xt-wikipedia-captive-portal]: https://en.wikipedia.org/wiki/Captive_portal
