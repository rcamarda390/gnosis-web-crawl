---
title: "v2.3.0: 🐙 Closed GitHub Issues (cont. 7)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐙 Closed GitHub Issues (cont. 7)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-30.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-32.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐙 Closed GitHub Issues (cont. 7).

## 🐙 Closed GitHub Issues (cont. 7)

* feat: bedrock passthrough for InvokeAgent, knowledge-base Retrieve and ApplyGuardrail; pass through azure content filter annotations
* feat: vertex aws workload identity federation and sdk-chain resolution for aws external\_account json
* feat: add ToolUsage.WebSearch usage and deprecate NumSearchQueries
* feat: add IgnoreProviderCost to provider config
* feat: add BifrostContextKeyCompatForceReasoningOnlyToResponses
* feat: route chat requests with reasoning.mode to the responses api on openai and azure, and carry reasoning.summary through chat to responses conversion
* feat: stamp the deepseek served model and read server\_side\_model from the datasheet
* feat: classify provider failures (including timeout and cancelled), rotate keys past permanent per-key failures and carry provider retry hints on errors
* feat: per-attempt first-token deadline for stream attempts with fallback handover
* feat: requested\_provider and requested\_model on RoutingInfo and as reserved context keys
* feat: Access.AllowsEveryModel for provider-wide model grants
* feat: passthrough body model fields for governance checks
* feat: require\_public\_target on MCP clients, enforced on every dial
* feat: allowlisted private dialer for MCP OAuth
* feat: capture, aggregate and inject upstream MCP server instructions, with per-client and total byte caps
* feat: RefreshMCPClientTools for on-demand tool rediscovery
* feat: detect dead MCP sessions on tool calls and reconnect; retry probe timeouts but not dead sessions or auth failures
* feat: bound code mode execution with step, memory, source, log, tool-call, value and nesting limits
* feat: process-wide HTTP client factory so MCP, OAuth, catalog sync and OTLP follow the global API proxy
* feat: BifrostContextKeyGovernanceDisableContentLogging and bifrost.content\_logging.disabled span attribute
* feat: BifrostContextKeyLoadBalancerAttempt and LoadBalancerMetadataPrefix

## 🐙 Closed GitHub Issues (cont. 8)

* feat: add HTTPTransportResponseHeadersHook and pooled HTTPResponseMetadata to HTTP transport plugins
* feat: add Warp config schema, log embedding configuration, multi-model selection and agent error codes
* feat: add BifrostContextKeyCacheLookup to carry the cache lookup outcome before a response exists
* feat: add RawPayloadConsumer and raw request/response fields on LLM spans
* feat: add StripTraceAttributes for per-connector attribute denylists
* feat: add bifrost.cost.\* attributes and BifrostContext.CalculateCostBreakdown for plugins
* feat: add bifrost.app span attribute derived from User-Agent
* feat: add TraceSessionID and TraceDimensions accessors for connector metric tags
* feat: add typed LLMSpanData, SpanEnrichment and connector demand interfaces
* feat: expose failure identity for pre-dispatch errors
* feat: add BifrostGuardrailDetection for detect-only guardrail policy matches
* feat: Bedrock guardrail selective evaluation: guardContent blocks (text and image) survive conversion, guardrailConfig accepts a validated tagSuffix and streamProcessingMode, InvokeModel reads X-Amzn-Bedrock-Guardrail\* headers, and the same guard\_content marker is available on Chat Completions content blocks [@akshaydeo](https://github.com/akshaydeo)
* chore: deprecate attribution context keys in favour of ctx.Grant() accessors
* fix: gpt-5.6+ requests carrying cache\_control are no longer switched to prompt\_cache\_options.mode "explicit"; markers still become prompt\_cache\_breakpoint (at most three in implicit mode, four when the caller sets explicit mode) [@akshaydeo](https://github.com/akshaydeo)
* fix: report truncated Content-Length response streams and discard incomplete connections (thanks [@Constantine3](https://github.com/Constantine3)!)
* fix: a tool\_result flagged is\_error keeps its status "incomplete" marker on the OpenAI Responses wire (thanks [@shreyanshj10](https://github.com/shreyanshj10)!)
