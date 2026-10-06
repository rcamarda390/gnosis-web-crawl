---
title: "Open WebUI: Docker Networking"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/open-webui.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Open WebUI: Docker Networking."
relates_to: ["bifrost-cli-agents-open-webui", "bifrost-cli-agents-open-webui-2"]
---

# Open WebUI

> Source: https://docs.getbifrost.ai/cli-agents/open-webui.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Open WebUI: Docker Networking.

## Docker Networking

Choose the correct URL for your setup:

| Setup | URL |
| - | - |
| Open WebUI and Bifrost on same host | `http://localhost:8080/v1` |
| Open WebUI in Docker, Bifrost on host | `http://host.docker.internal:8080/v1` |
| Both in same Docker network | `http://bifrost-container-name:8080/v1` |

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

All Open WebUI traffic through Bifrost is logged. Monitor it at `http://localhost:8080/logs` - filter by provider, model, or search through conversation content to track usage across your team.

## Next Steps

* [Provider Configuration](/quickstart/gateway/provider-configuration) - Configure AI providers in Bifrost
* [Virtual Keys](/features/governance/virtual-keys) - Set up usage limits and access control

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
