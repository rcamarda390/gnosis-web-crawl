---
title: "Aperture configuration reference: providers (cont. 7)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: providers (cont. 7)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-7.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-9.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: providers (cont. 7).

## providers (cont. 7)

The compatibility object specifies which API formats the provider supports and which endpoints Aperture exposes for the provider's models. Flags include openai_chat, openai_responses, anthropic_messages, gemini_generate_content, bedrock_model_invoke, and others. The openai_chat flag is enabled by default. Aperture clears it if you enable another flag without explicitly setting openai_chat. For the complete table, refer to [compatibility flags][docs-provider-flags]. For provider API formats and setup links, refer to the [provider matrix][docs-provider-matrix].

#### Provider examples

For complete configuration examples for each supported provider (OpenAI, Anthropic, Google Gemini, the Gemini Enterprise Agent Platform, Amazon Bedrock, OpenRouter, self-hosted LLMs, and [OpenAI-compatible providers][docs-aperture-openai-compatible-provider]), refer to the [provider setup guides][docs-aperture-set-up-providers].

## Pricing and cost estimation

Aperture estimates the dollar cost of each LLM request for quota deductions, hook metadata, and per-model pricing in the admin dashboard. You can override inferred pricing with the cost_basis and model_cost_map provider fields. For supported pricing sources, refer to [cost basis][docs-aperture-provider-compatibility-cost-basis]. For mapping syntax, refer to [model cost map][docs-aperture-provider-compatibility-model-cost-map].

Aperture surfaces cost data in several places:

* Models (/admin/models): Each model shows per-million-token pricing (input/output) with a tooltip that includes cache, reasoning, image, and web search rates.
* Usage Overview (/admin/adoption): The CSV button exports organization-wide usage data including token counts per model, user, and date.
* Hooks: Include "estimated_cost" in a hook's send array to receive dollar cost, cost basis, and token usage with every hook call. Refer to [hook send types][ar-hook-send-types] for details.

## model_aliases

The model_aliases section maps stable client model names to configured provider/model destinations. Its default selection strategy is first. An omitted or empty section defines no aliases unless the deprecated virtual fallback supplies them. For fields, defaults, and examples, refer to the [model alias configuration schema][docs-model-alias-schema].

## grants

The grants section specifies access control policies that determine which users can access which models, what hooks fire, and which quotas apply. Grants use the [Tailscale grant structure][docs-tailscale-grants] with capabilities scoped under "tailscale.com/cap/aperture". Aperture is deny-by-default: without a matching grant, a user cannot access any models.

For step-by-step instructions on configuring access, refer to [grant access to models][docs-aperture-grant-model-access], [grant access to MCP tools][docs-aperture-grant-mcp-tool-access], and [set up admin access][docs-aperture-set-up-admin-access].

> Note:
>
> The grants section replaces the deprecated temp_grants syntax with a new structure. The temp_grants syntax still works but Tailscale does not recommend it for new configurations.

Configure grants on Administration > Grants at /admin/settings/grants or in the Configuration editor at /admin/settings/config.

To update grants through the API:

1. Call GET http://<aperture-hostname>/api/config to get the complete configuration and its hash.
2. Modify the returned configuration.
3. Send a JSON object to PUT http://<aperture-hostname>/api/config. Set config to the complete HuJSON configuration string and hash to the original hash. This replaces the complete configuration.

#### Basic structure

A grant specifies a source (src) and a set of app capabilities:

```json
"grants": [
  {
    "src": ["*"],               // who this grant applies to
    "app": {
      "tailscale.com/cap/aperture": [
        // array of individual capabilities
        { "models": "**" },     // allow access to all models
      ],
    },
  },
]
```

\[Missing snippet: aperture\_grant\_dst\_note.mdx]

#### Source match (src)

The src field determines which users a grant applies to:
