---
title: "Codex CLI: 1. Create a model catalog file (cont. 1)"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/codex-cli.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Codex CLI: 1. Create a model catalog file (cont. 1)."
relates_to: ["bifrost-cli-agents-codex-cli", "bifrost-cli-agents-codex-cli-2"]
---

# Codex CLI

> Source: https://docs.getbifrost.ai/cli-agents/codex-cli.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Codex CLI: 1. Create a model catalog file (cont. 1).

## 1. Create a model catalog file (cont. 1)

```json theme={null}
{
  "models": [
    {
      "slug": "bedrock/anthropic.claude-haiku-4-5",
      "display_name": "Claude Haiku 4.5 (Bifrost)",
      "description": "Small, fast, and cost-efficient model for simpler coding tasks.",
      "default_reasoning_level": "medium",
      "supported_reasoning_levels": [
        {
          "effort": "low",
          "description": "Fast responses with lighter reasoning"
        },
        {
          "effort": "medium",
          "description": "Balances speed and reasoning depth for everyday tasks"
        },
        {
          "effort": "high",
          "description": "Greater reasoning depth for complex problems"
        },
        {
          "effort": "xhigh",
          "description": "Extra high reasoning depth for complex problems"
        }
      ],
      "shell_type": "shell_command",
      "visibility": "list",
      "supported_in_api": true,
      "priority": 23,
      "additional_speed_tiers": [],
      "service_tiers": [],
      "availability_nux": null,
      "upgrade": null,
      "base_instructions": "<COPY-FULL-BASE-INSTRUCTIONS-FROM-SOURCE-ENTRY>",
      "model_messages": {
        "instructions_template": "<COPY-FULL-INSTRUCTIONS-TEMPLATE-FROM-SOURCE-ENTRY>",
        "instructions_variables": {},
        "approvals": null,
        "auto_review": null,
        "permissions": null
      },
      "include_skills_usage_instructions": true,
      "default_reasoning_summary": "none",
      "support_verbosity": true,
      "default_verbosity": "medium",
      "apply_patch_tool_type": "freeform",
      "web_search_tool_type": "text_and_image",
      "truncation_policy": {
        "mode": "tokens",
        "limit": 10000
      },
      "supports_parallel_tool_calls": true,
      "supports_image_detail_original": true,
      "context_window": 200000,
      "max_context_window": 272000,
      "comp_hash": "2911",
      "effective_context_window_percent": 95,
      "experimental_supported_tools": [],
      "input_modalities": [
        "text",
        "image"
      ],
      "supports_search_tool": true,
      "use_responses_lite": false
    }
  ]
}
```

## 1. Create a model catalog file (cont. 2)

<Note>
  The catalog JSON schema is internal to Codex and can change between versions. Select a source entry whose API behavior and capabilities are closest to the target model. Preserve every other field from that entry, including compatibility, response parsing, priority, visibility, truncation, reasoning, and tooling metadata. Do not trim the copied object into a minimal entry or remove fields that appear optional.
</Note>

## 2. Reference it from config.toml

Add the `model_catalog_json` key to your `~/.codex/config.toml`, pointing at the file:

```toml theme={null}
model_catalog_json = "/Users/<you>/.codex/bifrost_catalog.json"
```

Restart Codex and run `/models` — your Bifrost models now appear in the picker, and the metadata warning is gone.

<Warning>
  This makes non-OpenAI models appear in the **Codex CLI** picker only. The Codex desktop app's model dropdown is populated from your OpenAI account's catalogue and does **not** merge the local `model_catalog_json` file. Non-OpenAI models won't appear there. In the app, select them with the in-session `/model bedrock/...` command instead.
</Warning>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
