---
title: "Funnel vs. sharing devices: Example scenarios"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/funnel-vs-sharing.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Funnel vs. sharing devices: Example scenarios."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-funnel-vs-sharing.md
---

# Funnel vs. sharing devices

> Source: https://tailscale.com/docs/reference/funnel-vs-sharing.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Funnel vs. sharing devices: Example scenarios.

## Example scenarios

The following section describes example scenarios and whether Funnel or device sharing would work best.

| Scenario                                                                                                                                 | Recommendation                 |
| :------------------------------------------------------------------------------------------------------------------------------------------- | :--------------------------------- |
| You have a local development build of a web server running on your device and you want to share a preview of your changes with a co-worker.  | [Use Funnel][docs-funnel]          |
| You're hosting a Plex media server in your tailnet and you want to give a friend access to it so they can access your movie collection.      | [Use device sharing][docs-sharing] |
| You're running a Minecraft server in your tailnet and you want to let one or more of your friends join.                                      | [Use device sharing][docs-sharing] |
| You hired a contract developer and you want to give them access to a development server in your tailnet.                                     | [Use device sharing][docs-sharing] |
| You're working on an integration project locally and you want to test a GitHub webhook receiver without deploying your project to the cloud. | [Use Funnel][docs-funnel]          |

[docs-access-control]: /docs/features/access-control

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-funnel]: /docs/features/tailscale-funnel

[docs-invite-users]: /docs/features/sharing/how-to/invite-users

[docs-sharing-quarantine]: /docs/features/sharing#quarantine

[docs-sharing]: /docs/features/sharing

[docs-subnets]: /docs/features/subnet-routers

[docs-tailnet]: /docs/concepts/tailnet
