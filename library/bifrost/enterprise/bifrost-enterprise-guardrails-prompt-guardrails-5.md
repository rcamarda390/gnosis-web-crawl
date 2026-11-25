---
title: "Prompt Guardrails: What Verify Checks"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Prompt Guardrails: What Verify Checks."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails-4.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails-6.md
---

# Prompt Guardrails

> Source: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prompt Guardrails: What Verify Checks.

## What Verify Checks

Verify performs a real internal judge request with the selected provider and model. It checks:

* Configuration-field validation.
* Provider configuration and model reachability.
* Chat Completions or Responses API support for an LLM judge, or decisions support for a decision model judge.
* The judge model's ability to return a valid JSON ALLOW or BLOCK decision, or a violation probability. For a decision model, the result names the probability and whether it would block at the configured threshold.

Verification evaluates a dummy text value, "test". It does not test whether your policy makes the correct decision on real application content.

> [!WARNING]
>
> A successful verification proves configuration and connectivity, not policy quality. Test representative allowed, blocked, ambiguous, and adversarial inputs before enabling the profile in production.

## Decisions and Failure Behavior

An LLM judge returns:

```json theme={null}
{
  "action": "ALLOW",
  "reason": "The content does not violate the configured policy."
}
```

For BLOCK, Bifrost returns a guardrail intervention containing the judge's short reason. For ALLOW, processing continues normally. A decision model judge has no reason to return, so its intervention names the profile, and the violation probability and threshold are recorded in the guardrail log.

If the judge request times out, the provider rejects it, the response cannot be parsed, or a decision model refuses or returns no probability, Bifrost logs the provider failure and continues the application request or response. Prompt Guardrails therefore fails open on judge/runtime errors. Monitor guardrail logs and alerts if the policy protects a security-critical boundary.

## Streaming and MCP

Prompt Guardrails can be attached to LLM and MCP guardrail rules:

* For LLM input rules, it evaluates extracted request text before the model call.
* For LLM output rules, it evaluates extracted response text.
* For MCP input rules, it evaluates text extracted from tool arguments before execution.
* For MCP output rules, it evaluates text extracted from a successful tool result before it is returned.

Because Prompt Guardrails can block output, matched streaming-output rules hold the completed stream until the judge allows or blocks it. See [Streaming Output Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) for replay pacing and delivery behavior.

## Cost, Latency, and Logs

Each evaluated input or output phase makes an additional request to the judge: a chat or Responses request for an LLM judge, a decisions request for a decision model judge. Multiple matching rules or Prompt Guardrails profiles can produce multiple judge calls for one application request.

Judge calls add:

* Provider latency, bounded by the configured timeout.
* Prompt and completion token usage.
* Judge-model cost when pricing is available in the model catalog.

In LLM Logs, open a request and review Guardrail Details to see the rule, phase, action, guardrail profile, judge provider and model, token usage, and block reason. Judge-model cost is included in the request cost calculation when Bifrost has pricing for the selected model.

## Writing Effective Policies

Write one narrow, testable policy per profile. For example:

```text theme={null}
Block responses that claim a user definitely has a specific medical condition.
Allow general educational information and recommendations to consult a clinician.
```

Recommended practice:

* State exactly what must be blocked and what closely related content is allowed.
* Test clear allow, clear block, ambiguous, and prompt-injection examples.
* Keep deterministic checks in Secrets Detection or Custom Regex.
* Use rule sampling when full coverage is not required and judge cost is significant.
* Use descriptive profile names so logs identify the policy without opening its configuration.
* Review judge reasons and false positives before expanding traffic coverage.
