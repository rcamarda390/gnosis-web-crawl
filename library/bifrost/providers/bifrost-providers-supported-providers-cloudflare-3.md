---
title: "Cloudflare: Caveats"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/cloudflare.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Cloudflare: Caveats."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-cloudflare.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-cloudflare-2.md
---

# Cloudflare

> Source: https://docs.getbifrost.ai/providers/supported-providers/cloudflare.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Cloudflare: Caveats.

## Caveats

> [accordion] Errors come from Cloudflare's envelope
>
> Cloudflare wraps every failure in {"success": false, "errors": [...]}. Bifrost keeps Cloudflare's status and joins the messages with ; , for example AiError: No such model: ...; Expected array, received string.

> [accordion] Self-hosted Clef
>
> To run Clef on your own hardware, pull it in [Ollama](by-subject/bifrost/providers/bifrost-providers-supported-providers-ollama.md).
