---
title: "Open WebUI: Environment Variables (Alternative)"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/open-webui.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Open WebUI: Environment Variables (Alternative)."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-open-webui.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-open-webui-2.md
---

# Open WebUI

> Source: https://docs.getbifrost.ai/cli-agents/open-webui.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Open WebUI: Environment Variables (Alternative).

## Environment Variables (Alternative)

You can also configure Bifrost via environment variables when running Open WebUI:

```bash theme={null}
# Single connection
OPENAI_API_BASE_URLS="http://localhost:8080/v1"
OPENAI_API_KEYS="<YOUR-BIFROST-VIRTUAL-KEY>"

# Multiple connections (semicolon-separated)
OPENAI_API_BASE_URLS="http://localhost:8080/v1;https://other-gateway.com/v1"
OPENAI_API_KEYS="key1;key2"
```

## Observability

All Open WebUI traffic through Bifrost is logged. Monitor it at http://localhost:8080/logs - filter by provider, model, or search through conversation content to track usage across your team.

## Next Steps

* [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Configure AI providers in Bifrost
* [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) - Set up usage limits and access control
