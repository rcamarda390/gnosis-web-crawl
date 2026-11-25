---
title: "Privacy and data retention: Data destruction and grace period"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/privacy-and-data-retention.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Privacy and data retention: Data destruction and grace period."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-privacy-and-data-retention.md
---

# Privacy and data retention

> Source: https://tailscale.com/docs/aperture/privacy-and-data-retention.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Privacy and data retention: Data destruction and grace period.

## Data destruction and grace period

When you start gateway deletion, the gateway device node goes offline immediately, and Aperture places the gateway into a 7-day grace period buffer. This window prevents accidental deletion and enables Tailscale to restore the gateway from backup if needed.

Following the expiration of the grace period:

* Configuration and credentials: Your gateway configuration, stored provider API keys and credentials, access grants, and quota definitions are permanently deleted.
* Captured content: All request and response bodies, headers, tool-call details, and database backups are destroyed.
* Node removal: Once the gateway is fully erased, its offline device node is automatically removed from the [Machines](https://console.tailscale.com/admin/machines) page of the Tailscale admin console (unless the node was registered as ephemeral).

[co-contact-support]: /contact/support

[docs-connectors]: /docs/aperture/connectors

[docs-guardrails]: /docs/aperture/guardrails

[docs-integrate]: /docs/aperture/integrate

[docs-retention]: /docs/aperture/configuration#database
