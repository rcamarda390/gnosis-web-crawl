---
title: "Anthropic: Workload Identity Federation (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/anthropic.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Anthropic: Workload Identity Federation (cont. 2)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic-4.md
---

# Anthropic

> Source: https://docs.getbifrost.ai/providers/supported-providers/anthropic.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Anthropic: Workload Identity Federation (cont. 2).

## Workload Identity Federation (cont. 2)

> [!NOTE]
>
> * API key wins: a key with a non-empty value uses that value and ignores workload_identity.
> * Token file location: the file must be under /var/run/secrets or /run/secrets. To read from other directories, set BIFROST_OIDC_ALLOWED_CREDENTIAL_DIRS on the Bifrost server to a comma-separated list, which replaces the defaults. It is read from the environment only.
> * Token rotation: Kubernetes tokens are accepted only once. Set the rule's token_lifetime_seconds to at least the projection's expirationSeconds, so the kubelet writes a new token before Bifrost needs a new access token.
> * Inline tokens: a token set as inline or pasted in the Web UI stays the same until the key is updated. Exchanges fail once it expires, or, if it carries a jti, as soon as the first access token needs renewing. Use a token file for long-running workloads.
> * Several clusters: each cluster has its own OIDC issuer, and a rule is bound to one issuer. Register one issuer and rule per cluster, set federation_rule_id to an env. reference, and give each cluster its own rule ID in that variable.

## Beta Headers

Bifrost automatically manages Anthropic beta headers - detecting required headers from request features and injecting them. Headers are validated per provider to prevent unsupported headers from reaching the upstream API.

| Beta Header | Anthropic | Azure | Vertex | Bedrock | Auto-Injected |
| - | - | - | - | - | - |
| computer-use-2025-01-24 / computer-use-2025-11-24 | ✅ | ✅ | ✅ | ✅ | ✅ (tool type detection) |
| structured-outputs-2025-11-13 | ✅ | ✅ | ❌ | ✅ | ✅ (strict/output\_format) |
| advanced-tool-use-2025-11-20 | ✅ | ✅ | ❌ | ❌ | ✅ (defer\_loading/input\_examples/allowed\_callers) |
| mcp-client-2025-11-20 | ✅ | ✅ | ❌ | ❌ | ✅ (mcp\_servers detection) |
| prompt-caching-scope-2026-01-05 | ✅ | ✅ | ❌ | ❌ | ✅ (cache\_control.scope) |
| compact-2026-01-12 | ✅ | ✅ | ✅ | ✅ (routes the request to InvokeModel or InvokeModelWithResponseStream, since the Converse API does not support compaction) | ✅ (compaction edit) |
| tool-search-tool-2025-10-19 | ✅ | ✅ | ✅ | ✅ (routes the request to InvokeModel or InvokeModelWithResponseStream, since the Converse API does not support tool search) | ✅ (tool\_search tool / defer\_loading) |
| context-management-2025-06-27 | ✅ | ✅ | ✅ | ✅ | ✅ (clear edits) |
| files-api-2025-04-14 | ✅ | ✅ | ❌ | ❌ | ✅ (files endpoint) |
| interleaved-thinking-2025-05-14 | ✅ | ✅ | ✅ | ✅ | ✅ (thinking enabled/adaptive) |
| skills-2025-10-02 | ✅ | ✅ | ❌ | ❌ | Passthrough |
| context-1m-2025-08-07 | ✅ | ✅ | ✅ | ✅ | Passthrough |
| fast-mode-2026-02-01 | ✅ | ❌ | ❌ | ❌ | ✅ (speed=fast) |
| redact-thinking-2026-02-12 | ✅ | ✅ | ❌ | ❌ | Passthrough |

## Beta Headers (cont. 1)

> [!NOTE]
>
> Passthrough headers are not auto-injected but are validated and forwarded when set manually via the anthropic-beta request header. Unknown headers are forwarded to Anthropic only; for other providers (Vertex, Bedrock, Azure), unknown headers are silently dropped by default to prevent upstream errors.
>
> Beta header overrides: You can override the default support per provider via the Beta Headers tab in provider configuration, or by setting beta_header_overrides in the provider's network_config. See [Beta Header Overrides](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) for details.

## 1. Chat Completions

## Parameter Mapping

| Parameter | Transformation |
| - | - |
| max_completion_tokens | Renamed to max_tokens |
| temperature, top_p | Direct pass-through |
| stop | Renamed to stop_sequences |
| response_format | Converted to output_format |
| tools | Schema restructured (see Tool Conversion) |
| tool_choice | Type mapped (see Tool Conversion) |
| parallel_tool_calls | false → tool_choice.disable_parallel_tool_use |
| reasoning | Mapped to thinking (see Reasoning / Thinking) |
| user | Wrapped in metadata.user_id |
| top_k | Via extra_params (Anthropic-specific) |
