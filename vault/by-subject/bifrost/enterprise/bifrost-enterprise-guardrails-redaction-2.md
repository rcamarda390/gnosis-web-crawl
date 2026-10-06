---
title: "Redaction Modes: Redaction Strategies"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/redaction.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Redaction Modes: Redaction Strategies."
relates_to: ["bifrost-enterprise-guardrails-redaction", "bifrost-enterprise-guardrails-redaction-3"]
---

# Redaction Modes

> Source: https://docs.getbifrost.ai/enterprise/guardrails/redaction.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Redaction Modes: Redaction Strategies.

## Redaction Strategies

Strategies control the replacement value used by the non-reversible `runtime` mode.

| Strategy | Example | Notes |
| - | - | - |
| `replace` | `alex@example.com` -> `[EMAIL]` | Default strategy. Keeps only the entity type. |
| `mask` | `alex@example.com` -> `[EMAIL:****************]` | Preserves approximate value length with `*`. |
| `hash` | `alex@example.com` -> `[EMAIL:8c7dd922ad47494f]` | Uses a deterministic short hash for the detected value. |

Reversible modes use numbered placeholders such as `[EMAIL-1]` so a permitted user can reveal the original values in Bifrost logs.

## Redaction Modes

Redaction mode decides where Bifrost applies the rewrite.

<Frame>
  <img src="https://mintcdn.com/bifrost/jDyyEEAzScsiSA7i/media/guardrails/redaction-mode-selector.png?fit=max&auto=format&n=jDyyEEAzScsiSA7i&q=85&s=0c608b2475b0af1057c8ccb72921d884" alt="Regex guardrail configuration showing the redaction mode selector with Runtime, Logs only, and Runtime plus reversible logs options" width="3132" height="1140" data-path="media/guardrails/redaction-mode-selector.png" />
</Frame>

| Mode | API value | Runtime request/response | Bifrost logs | Trace/export connectors | Reveal supported |
| - | - | - | - | - | - |
| Runtime | `runtime` | Redacted with `replace`, `mask`, or `hash` | Redacted the same way | Redacted content only | No |
| Logs only | `logs_only` | Left raw | Redacted with reversible placeholders | Placeholderized content | Yes, for Bifrost logs only |
| Runtime + reversible logs | `runtime_reversible` | Redacted with reversible placeholders | Redacted with reversible placeholders | Placeholderized content | Yes, for Bifrost logs only |

For streaming output, runtime redaction checks buffered text segments before releasing their redacted content. Logs-only redaction does not delay client delivery. If the same matched rule set can also block, Bifrost holds the complete stream until the final guardrail decision; see [Streaming Output Guardrails](/enterprise/guardrails#streaming-output-guardrails).

## LLM and MCP Payloads

The same modes apply at both guardrail targets:

| Target | Input redaction | Output redaction | Stored log fields protected |
| - | - | - | - |
| LLM | Request content before the model call | Model response content | Request, response, and related error fields |
| MCP | Parsed tool arguments before execution | Text-bearing tool results after execution | Arguments, result, and related error fields |

For reversible MCP redaction, the MCP tool log stores phase-scoped `input` and `output` mappings just like an LLM log. A caller with `Logs:Reveal` can use those mappings on the MCP log detail view; callers without that permission receive only the placeholderized content.

## Runtime (`runtime`)

Use `runtime` when sensitive text should not reach the model provider or the caller. Bifrost rewrites detected text in the live request or response and stores the already-redacted value in Bifrost logs.

Example with `redaction_strategy: "replace"`:

```text theme={null}
Contact alex@example.com
```

becomes:

```text theme={null}
Contact [EMAIL]
```

## Logs only (`logs_only`)

Use `logs_only` when the model should receive the original text, but Bifrost logs and trace exports should not store raw sensitive values.

Runtime content stays unchanged. Bifrost logs and trace-export connectors receive placeholders:

```text theme={null}
Contact [EMAIL-1]
```

The placeholder mapping is stored with the Bifrost log row for reveal. It is not sent to connectors.

## Runtime + reversible logs (`runtime_reversible`)

Use `runtime_reversible` when runtime content should be redacted, but authorized users still need a controlled way to view the original values in Bifrost logs.

Runtime content, Bifrost logs, and trace-export connectors use the same placeholder style:

```text theme={null}
Contact [EMAIL-1]
```
