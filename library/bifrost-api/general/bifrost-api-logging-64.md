---
title: "Logging: GET /api/logs/sessions/{session_id}: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/sessions/{session_id}: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-63.md
  - by-subject/bifrost-api/general/bifrost-api-logging-65.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/sessions/{session_id}: responses (cont. 2).

## GET /api/logs/sessions/{session_id}: responses (cont. 2)

  - complexity_mechanism: string or null. How the effective complexity tier was determined. decision means the configured decision model supplied the tier; session means retained session state supplied it; skipped means classification was demanded but produced no tier.. One of: semantic, decision, llm, session, skipped, None
  - complexity_score: number, nullable. Similarity score of the nearest reference phrase behind the tier. Absent for decision-model, LLM, session, and skipped decisions.
  - session_id: string, nullable. Raw opaque Bifrost session ID resolved at ingress for key stickiness and request correlation.
  - user_email: string, nullable. Email of the user the request was attributed to, recorded at request time. Set by enterprise governance for user sessions and for virtual keys assigned to a user.
  - client_ip: string, nullable. The caller's IP, taken from the leftmost X-Forwarded-For entry, else X-Real-IP, else the TCP peer address. The headers are sent by the caller and not verified. Recorded only when logs_store.capture_client_ip is true.
  - child_count: integer. Rows nesting under this one (fallback attempts, and settled async cost rows). Present only on roots_only responses.
  - children_cost: number. Cost summed over those nested rows, under the same filters as the listing. Present only on roots_only responses.
  - children_tokens: integer. Tokens summed over those nested rows, under the same filters as the listing. Present only on roots_only responses.
  - session_child_count: integer. Rows in this session other than this one. Present only on the root of a collapsed session (group_sessions responses), and absent for a session with a single matching row.
  - session_total_cost: number. Cost summed over the whole session, this row included, under the same filters as the listing. Present only on the root of a collapsed session (group_sessions responses), and absent for a session with a single matching row or when the total is zero.

## GET /api/logs/sessions/{session_id}: responses (cont. 3)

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
