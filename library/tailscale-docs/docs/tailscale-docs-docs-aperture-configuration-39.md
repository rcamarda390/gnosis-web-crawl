---
title: "Aperture configuration reference: chat_models (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: chat_models (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-38.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-40.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: chat_models (cont. 3).

## chat_models (cont. 3)

| Field                   | Type    | Default               | Description                                                                                                                                                                                                                                      |
| ----------------------- | ------- | --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| native_tool_loading   | boolean | false               | Uses the provider's own tool search instead of Aperture's. Applies only to Anthropic Messages and OpenAI Responses models, and only when model is an exact model ID rather than a pattern.                                                     |

When multiple entries match the same model, the most specific glob wins. For example, "anthropic/claude-opus-5-5" takes precedence over "anthropic/", which takes precedence over "". If patterns are equally specific, the earlier entry in the configuration wins.

> Note:
>
> The chat picker only includes models whose provider declares a chat-compatible API: anthropic_messages, openai_chat, openai_responses, gemini_generate_content, or google_generate_content (for Gemini models). Models served only through other formats, such as Amazon Bedrock, do not appear regardless of chat_models entries.

## visible_agent_harnesses

The optional visible_agent_harnesses field controls which third-party agent harnesses appear on the Agents page and in the setup tour. It filters every generated configuration variant for each harness, including shell and MCP snippets. For how users configure clients from the Agents page, refer to [gateway-generated configuration][docs-aperture-use-your-tools].

This setting controls setup recommendations, not software installation or gateway access. It also does not grant model access. Users still need compatible providers and model grants.

The following table describes how Aperture handles each value:

| Value             | Behavior                                                                     |
| ----------------- | ---------------------------------------------------------------------------- |
| Omitted or null | Show all compatible harnesses, including new ones.                           |
| Array of strings  | Show only the listed harnesses when compatible configurations are available. |
| []              | Hide all harnesses.                                                          |

Harness IDs include claude-code, codex, opencode, copilot, pi, kilo, hermes, and grok. Unrecognized IDs do not match any harness, and duplicate IDs have no additional effect. An explicit list does not automatically include new harnesses.

To show only Claude Code and Codex, add this field to your existing configuration:

```json
{
  "visible_agent_harnesses": ["claude-code", "codex"]
}
```

Admins can edit this setting at /admin/settings/agents, under Administration > Agents in the [admin dashboard][docs-aperture-dashboard-admin-agents]. You can also edit it on the Configuration page at /admin/settings/config.

## visible_agent_harnesses (cont. 1)

When Aperture loads a configuration where visible_agent_harnesses has the wrong type or contains a non-string entry, such as the null in ["codex", null], it produces a warning and hides all harnesses. The rest of the configuration still loads. If you save an invalid list from the admin dashboard, Aperture rejects it with an HTTP 400 error and keeps the saved configuration unchanged. A top-level null value is valid and does not restrict which harnesses appear.
