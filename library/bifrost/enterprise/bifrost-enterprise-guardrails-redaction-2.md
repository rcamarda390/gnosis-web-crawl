---
title: "Redaction Modes: Bifrost-Managed vs Provider-Managed Rewrites (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/redaction.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Redaction Modes: Bifrost-Managed vs Provider-Managed Rewrites (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction-3.md
---

# Redaction Modes

> Source: https://docs.getbifrost.ai/enterprise/guardrails/redaction.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Redaction Modes: Bifrost-Managed vs Provider-Managed Rewrites (cont. 1).

## Bifrost-Managed vs Provider-Managed Rewrites (cont. 1)

Noma Security uses Noma-controlled, Bifrost-applied redaction. The Runtime Protection profile assigned to the Noma application decides when content is masked. For a mask decision, Noma reports the sensitive values it found, and Bifrost replaces every occurrence of them in the masked message, tool-call argument, or tool result using the profile's redaction_strategy and redaction_mode. A masked value Bifrost cannot locate in the content fails closed instead of forwarding the original content.

Dash Security uses provider-managed transformation. A Redact data action in a Dash Interactions policy returns the masked prompt or response text, and Bifrost applies it to the request or response. Dash profiles do not expose Bifrost action, strategy, or mode settings. See [Dash Security](by-subject/bifrost/integrations/bifrost-integrations-guardrails-dash-security.md).

## Actions

The action field controls what happens when the provider finds sensitive text.

| Action | Behavior |
| - | - |
| detect_only | Records the detection but does not block or rewrite content. |
| block | Returns a guardrail intervention when a detection is found. |
| redact | Rewrites detected text using the selected redaction strategy and mode. |

redaction_strategy and redaction_mode only change request, response, log, or trace content when action is redact.

## Redaction Strategies

Strategies control the replacement value used by the non-reversible runtime mode.

| Strategy | Example | Notes |
| - | - | - |
| replace | alex@example.com -> [EMAIL] | Default strategy. Keeps only the entity type. |
| mask | alex@example.com -> `[EMAIL:****************]` | Preserves approximate value length with *. |
| hash | alex@example.com -> [EMAIL:8c7dd922ad47494f] | Uses a deterministic short hash for the detected value. |

Reversible modes use numbered placeholders such as [EMAIL-1] so a permitted user can reveal the original values in Bifrost logs.

## Redaction Modes

Redaction mode decides where Bifrost applies the rewrite.

Regex guardrail configuration showing the redaction mode selector with Runtime, Logs only, and Runtime plus reversible logs options

| Mode | API value | Runtime request/response | Bifrost logs | Trace/export connectors | Reveal supported |
| - | - | - | - | - | - |
| Runtime | runtime | Redacted with replace, mask, or hash | Redacted the same way | Redacted content only | No |
| Logs only | logs_only | Left raw | Redacted with reversible placeholders | Placeholderized content | Yes, for Bifrost logs only |
| Runtime + reversible logs | runtime_reversible | Redacted with reversible placeholders | Redacted with reversible placeholders | Placeholderized content | Yes, for Bifrost logs only |

For streaming output, runtime redaction checks buffered text segments before releasing their redacted content. Logs-only redaction does not delay client delivery. If the same matched rule set can also block, Bifrost holds the complete stream until the final guardrail decision; see [Streaming Output Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md).

## LLM and MCP Payloads

The same modes apply at both guardrail targets:

| Target | Input redaction | Output redaction | Stored log fields protected |
| - | - | - | - |
| LLM | Request content before the model call | Model response content | Request, response, and related error fields |
| MCP | Parsed tool arguments before execution | Text-bearing tool results after execution | Arguments, result, and related error fields |

For reversible MCP redaction, the MCP tool log stores phase-scoped input and output mappings just like an LLM log. A caller with Logs:Reveal can use those mappings on the MCP log detail view; callers without that permission receive only the placeholderized content.
