---
title: "Noma Security: Streaming Responses"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/noma-security.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Noma Security: Streaming Responses."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-noma-security.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-noma-security-3.md
---

# Noma Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/noma-security.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Noma Security: Streaming Responses.

## Streaming Responses

When the only enforced output rule matching a streaming request has Noma as its only profile, Bifrost streams the response progressively. Once at least 200 characters of new text end at a sentence boundary (., !, or ? followed by whitespace, or a newline), Bifrost sends Noma the response generated so far and releases that text when Noma clears it. Later scans wait for more new text as the response grows, so text arrives in bursts at sentence boundaries rather than token by token. A response shorter than 200 characters is scanned once, when it completes, and is delivered then.

* A block ends the stream after the text already delivered.
* A mask is applied to text that has not been delivered yet. A later scan sees more of the response and can flag text that an earlier scan cleared and the client already received. That text stays as delivered, the rest of the response is still masked, and the stream continues; the request log shows findings fall in text already delivered to the client. To guarantee that no unmasked value reaches the client, hold the full response instead: add another enforced output rule that matches the request.
* If Noma cannot be reached during a stream, Bifrost follows the standard guardrail behavior: the error is reported and the affected text continues to the client unscanned.
* If Noma returns no decision for the response on an intermediate scan, the text stays held and the next scan covers it again; the request log shows has no verdict yet; keeping text held.
* On Responses API streams, including Claude Code through Bifrost, a tool call and everything after it is held until Noma's final verdict, so a blocked tool call never reaches the client.

## Streaming Responses (cont. 1)

Bifrost holds the complete response and evaluates it once when any other enforced output rule also matches the request (including detect-only rules), when the Noma rule links another profile, for Chat Completions requests that declare tools or carry earlier tool calls, and for requests that ask for more than one choice. Rules in [monitor mode](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) do not count.

## Configuration Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| client_id | string | Yes | - | Noma client credential ID. Supports env.NOMA_CLIENT_ID. |
| client_secret | string | Yes | - | Noma client credential secret. Supports env.NOMA_CLIENT_SECRET. |
| application_id | string | No | virtual key name | Noma application whose Runtime Protection profile decides each action. When empty, each request reports to an application named after its virtual key, which Noma creates on first use; requests without a virtual key send no application. |
| base_url | string | No | https://api.noma.security | Noma API root: https://api.us2.noma.security (Azure), https://api.eu.noma.security, https://api.ap.noma.security, https://api.ap5.noma.security, or your Noma broker URL. Changing it on a saved profile requires re-entering client_secret. |
| redaction_strategy | string | No | replace | How masked values are rendered: replace, mask, or hash. |
| redaction_mode | string | No | runtime | Where masking applies: runtime and runtime_reversible mask the request and response, while logs_only leaves them unchanged and masks only stored logs. See [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md). |
| timeout | integer | No | 30 | Not applied to scans: each scan uses the timeout of the guardrail rule that runs it (default 60 seconds). Set the rule's timeout to bound how long Bifrost waits for Noma. |
