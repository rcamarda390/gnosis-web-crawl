---
title: "Logging: GET /api/logs/{id}: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/{id}: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-73.md
  - by-subject/bifrost-api/general/bifrost-api-logging-75.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/{id}: responses (cont. 2).

## GET /api/logs/{id}: responses (cont. 2)

- session_total_tokens: integer. Tokens summed over the whole session, this row included, under the same filters as the listing. Present only on the root of a collapsed session (group_sessions responses), and absent for a session with a single matching row or when the total is zero.
- stream: boolean
- raw_request: string
- raw_response: string
- redaction_mapping: object. Phase-scoped placeholder-to-original-value mappings for reversible redactions. Present only on log detail responses when the caller has Logs:Reveal.
  - input: object, map of string to string
  - output: object, map of string to string
- guardrail_debug: BifrostGuardrailMetadata. Guardrail judge calls and matches recorded for a request.
  - judge_calls: array of BifrostGuardrailJudgeCall. Billable guardrail judge invocations (LLM-backed guardrail providers)
    - phase: string
    - rule_id: integer
    - rule_name: string
    - guardrail_name: string
    - guardrail_provider: string
    - action: string
    - reason: string
    - judge_provider: string
    - judge_model: string
    - judge_request_type: string
    - prompt_tokens: integer
    - prompt_tokens_details: object
    - completion_tokens: integer
    - completion_tokens_details: object
    - total_tokens: integer
  - detections: array of BifrostGuardrailDetection. Guardrail matches. Enforced rules record detect-only matches; output-monitor rules record every match they see, with the action enforcement would have taken.
    - phase: string. Phase the match was found in (input, output, or mcp-<source>)
    - rule_id: integer
    - rule_name: string
    - guardrail_name: string. Guardrail profile that matched
    - guardrail_provider: string. Guardrail provider type of the profile (for example regex or bedrock)
    - reason: string
    - assessments: array of string. Sanitized policy categories; never the matched text

## GET /api/logs/{id}: responses (cont. 3)

    - action: string. What the guardrail did, or would have done when the rule only monitors. One of: detect, block, redact, transform
    - enforced: boolean. False when an output-monitor rule recorded the match without acting on it
- plugin_logs: string. JSON object of plugin log entries grouped by plugin name. Output-monitor guardrail lines are prefixed [output-monitor]. Present only on log detail responses.
- created_at: string (date-time)
- token_usage: BifrostLLMUsage. Token usage information
  - prompt_tokens: integer. Total input tokens including any prompt-cache tokens (read + write). Subtract prompt_tokens_details.cached_read_tokens and prompt_tokens_details.cached_write_tokens to get the non-cached portion.
  - prompt_tokens_details: ChatPromptTokensDetails
    - text_tokens: integer
    - audio_tokens: integer
    - image_tokens: integer
    - cached_read_tokens: integer. Tokens served from the prompt cache (cache hit). These tokens are already included in prompt_tokens and are billed at the reduced cache-read rate. Populated for all providers that support prompt caching (Anthropic, Bedrock, OpenAI, Gemini, xAI, etc.).
    - cached_write_tokens: integer. Tokens written to the prompt cache on this request (cache creation / write). These tokens are already included in prompt_tokens and are billed at the cache-creation rate. Populated for providers that separately report cache write tokens (Anthropic, Bedrock).
  - completion_tokens: integer. Number of output/completion tokens generated.
  - completion_tokens_details: ChatCompletionTokensDetails
    - text_tokens: integer
    - accepted_prediction_tokens: integer
    - audio_tokens: integer
    - citation_tokens: integer
    - num_search_queries: integer. Deprecated, use tool_usage.web_search.num_requests. Will be removed in 3.0.0.. Deprecated
    - reasoning_tokens: integer
    - image_tokens: integer
    - rejected_prediction_tokens: integer
  - total_tokens: integer
