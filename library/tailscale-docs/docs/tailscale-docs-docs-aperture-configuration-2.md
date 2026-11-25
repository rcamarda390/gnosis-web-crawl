---
title: "Aperture configuration reference: Default configuration"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Default configuration."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-3.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Default configuration.

## Default configuration

New Aperture gateways include the managed Aperture provider and subscription passthrough providers for Claude and ChatGPT. The default grants everyone who can reach the gateway admin access, access to all models, and access to Aperture's built-in system tools until you narrow the grants.

The following configuration shows the shipped defaults. These model lists are a configuration snapshot, not recommendations or a guarantee of upstream availability. Refer to the [subscription passthrough guides][docs-use-passthrough-mode] when configuring clients and updating these lists.

```json
{
  "providers": {
    "aperture": {},
    "anthropic-sub": {
      "name": "Anthropic (Subscription)",
      "apikey": "",
      "auth_mode": "passthrough",
      "authorization": "x-api-key",
      "baseurl": "https://api.anthropic.com",
      "compatibility": {"anthropic_messages": true},
      "models": [
        "claude-fable-5",
        "claude-haiku-4-5-20251001",
        "claude-haiku-4-5",
        "claude-opus-4-7",
        "claude-opus-4-8",
        "claude-opus-5",
        "claude-sonnet-4-6",
        "claude-sonnet-5"
      ]
    },
    "openai-sub": {
      "name": "OpenAI (Subscription)",
      "apikey": "",
      "auth_mode": "passthrough",
      "authorization": "bearer",
      "baseurl": "https://chatgpt.com/backend-api/codex",
      "compatibility": {
        "openai_chat": true,
        "openai_responses": true
      },
      "models": [
        "gpt-5.5",
        "gpt-5.5-pro",
        "gpt-5.6-luna",
        "gpt-5.6-sol",
        "gpt-5.6-terra"
      ]
    }
  },
  "chat_models": [{"model": "**"}],
  "grants": [
    {
      "src": ["*"],
      "app": {
        "tailscale.com/cap/aperture": [{"role": "admin"}]
      }
    },
    {
      "src": ["*"],
      "app": {
        "tailscale.com/cap/aperture": [
          {"role": "user", "models": "**"},
          {"connectors": ["label:system"]}
        ]
      }
    }
  ]
}
```

## Configuration reference

The following table describes the top-level configuration sections and the Aperture behavior each controls:

| Section                   | Required | Description                                                                                                                                                                                                                                                                                                            |
| ------------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| providers               | No       | Map of LLM provider configurations. Tailscale recommends at least one provider or MCP server/connector.                                                                                                                                                                                                                |
| model_aliases           | No       | Model aliases that map names to provider/model destinations.                                                                                                                                                                                                                                                         |
| grants                  | No       | Access control policies for users, models, and quotas. Uses the Tailscale grant structure.                                                                                                                                                                                                                             |
