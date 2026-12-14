---
title: "Routing Rules: Time to First Token (TTFT) Cutoff (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routing Rules: Time to First Token (TTFT) Cutoff (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-routing-rules.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-8.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-10.md
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routing Rules: Time to First Token (TTFT) Cutoff (cont. 1).

## Time to First Token (TTFT) Cutoff (cont. 1)

* Streaming only. Non-streaming requests ignore it.
* The last attempt is never cut off. In the example, OpenAI and Azure each get 1.5 s. Bedrock, the last fallback, is never cut off by the TTFT deadline and runs under the normal timeouts, so a slow last provider still gets its full request timeout. A rule without fallbacks (and a request that brings none) is never cut off.
* No retry on the same provider. A TTFT miss goes straight to the next fallback. It does not use the provider's max_retries, because retrying a slow provider adds more latency.
* What counts as the first token. Real output: text, reasoning, tool call arguments, audio or image data, a finish reason, or usage. Startup events such as response.created or an empty assistant role delta do not count. The deadline covers the whole wait, from sending the request to the first token, including the wait for response headers.
* Rule chaining. The value comes from the last matched rule, together with that rule's fallbacks.
* Range. 1 to 300000 ms. Omit it (or send 0 over the API) to turn it off.

A cutoff is recorded in the routing engine logs as TTFT timeout: <provider>/<model> produced no first token within <duration>, and in the key attempt trail as ttft_timeout.

> [!NOTE]
>
> The provider may still bill the prompt tokens of an attempt that was cut off, because it already received the request.

## Execution & Performance

### CEL Compilation

* First evaluation: CEL expression is compiled into a bytecode program
* Subsequent evaluations: Program is cached and reused
* Performance: Cached program evaluation is very fast (microseconds)
* Memory: Compiled programs cached in memory until Bifrost restart

### Priority & Ordering

Rules within the same scope are evaluated in ascending priority order:

```
Priority 0 → Priority 5 → Priority 10 → Priority 100 (first match wins)
```

Two rules in the same scope cannot share a priority: creating or updating a rule with a priority already taken in its scope returns 409 Conflict. Rules in different scopes, or for different virtual keys, teams or customers, can use the same number. Rules synced from config.json are checked on the final set, so swapping two priorities in one change works. When two rules in one scope end up on the same priority (for example both omit priority and default to 0), the first one in the file is applied and the other is skipped with a warning. A rule whose priority is held by a stored rule that config.json does not declare is skipped the same way, and startup continues.

Best Practice: Use priority 0-10 for critical rules, 100+ for fallbacks.

### Optimization Tips

1. Order rules by likelihood: Put frequently matching rules first
2. Use specific scopes: Avoid global scope when possible (narrower = faster)
3. Avoid expensive string operations: Prefer == over .matches() with regex
4. Keep expressions simple: Complex conditions increase evaluation time
5. Use reasonable priorities: Gaps in priorities (0, 10, 20) make reordering easy
