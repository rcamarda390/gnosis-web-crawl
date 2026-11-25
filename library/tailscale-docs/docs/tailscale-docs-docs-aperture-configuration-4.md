---
title: "Aperture configuration reference: Configuration reference (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Configuration reference (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-5.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Configuration reference (cont. 3).

## Configuration reference (cont. 3)

| Section                   | Required | Description                                                                                                                                                                                                                                                                                                            |
| ------------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| visible_agent_harnesses | No       | Agent harness IDs to show on the Agents page and in the setup tour. If the field is omitted or null, all compatible harnesses appear. An empty array ([]) hides all harnesses.                                                                                                                                 |
| flags                   | No       | Experimental feature flags. Each key is a flag ID containing a value boolean. Refer to the [flags reference][ar-flags-section] for flag statuses and validation behavior.                                                                                                                                            |
| virtual                 | No       | Deprecated model alias syntax. Use model_aliases instead.                                                                                                                                                                                                                                                            |

## Configuration reference (cont. 4)

| Section                   | Required | Description                                                                                                                                                                                                                                                                                                            |
| ------------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| mcp                     | No       | Deprecated MCP server proxying configuration. Use connectors instead.                                                                                                                                                                                                                                                |
| temp_grants             | No       | Deprecated access control syntax. Use grants instead.                                                                                                                                                                                                                                                                |

## providers

The providers section specifies the LLM providers to which Aperture routes requests. A unique string key identifies each provider. The following example shows the basic structure:

```json
{
  "providers": {
    "openai": { ... },
    "anthropic": { ... },
    "private": { ... }
  }
}
```

Each provider configuration accepts the following fields:
