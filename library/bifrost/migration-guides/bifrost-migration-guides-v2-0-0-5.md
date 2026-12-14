---
title: "Migrating to v2.0.0: Breaking Change 4: HTTPTransportPreHook Now Runs After Authentication (cont. 1)"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v2.0.0.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Migrating to v2.0.0: Breaking Change 4: HTTPTransportPreHook Now Runs After Authentication (cont. 1)."
relates_to:
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v2-0-0.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v2-0-0-4.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v2-0-0-6.md
---

# Migrating to v2.0.0

> Source: https://docs.getbifrost.ai/migration-guides/v2.0.0.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Migrating to v2.0.0: Breaking Change 4: HTTPTransportPreHook Now Runs After Authentication (cont. 1).

## Breaking Change 4: HTTPTransportPreHook Now Runs After Authentication (cont. 1)

```go theme={null}
func HTTPTransportPreHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest) (*schemas.HTTPResponse, error) {
	if userID := req.Headers["x-my-idp-user"]; userID != "" {
		req.Headers["x-bf-vk"] = virtualKeyFor(userID)
	}
	return nil, nil
}
```

After (v2.0 — same body, new phase):

```go theme={null}
func HTTPTransportPreAuthHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest) (*schemas.HTTPResponse, error) {
	if userID := req.Headers["x-my-idp-user"]; userID != "" {
		req.Headers["x-bf-vk"] = virtualKeyFor(userID)
	}
	return nil, nil
}
```

A plugin may export both hooks; they are independent phases. HTTPTransportPreAuthHook runs once per request. HTTPTransportPreHook runs once per request too, but only for requests that reach it: a pre-auth hook that short-circuits, or authentication rejecting the request, skips it.

Plugins that do not touch credentials need no behavioural change — and gain something. Because authentication has already run, HTTPTransportPreHook now sees the resolved caller identity on ctx. They do still need the new method to compile, as the Note below explains.

Two differences between the phases are worth knowing:

| | HTTPTransportPreAuthHook | HTTPTransportPreHook |
| - | - | - |
| Runs for a request authentication rejects | Yes | No |
| Post-hook counterpart | None | HTTPTransportPostHook |

A plugin that must observe *every* request, including rejected ones, should not rely on HTTPTransportPreHook for that bookkeeping.

> [!NOTE]
>
> HTTPTransportPreAuthHook is part of the HTTPTransportPlugin interface, so Go plugins compiled against v2.0 must define it. Plugins with nothing to do before authentication return (nil, nil). Native .so plugins are unaffected unless they opt in: the symbol is looked up optionally, and a plugin that never exports it is skipped by the phase.

See the [Plugin Migration Guide](by-subject/bifrost/plugins/bifrost-plugins-migration-guide.md) for the full hook contract.

## Breaking Change 5: Request Cost Is Now a Per-Category Breakdown

The BifrostCost object (returned as cost on inference responses and as token_usage.cost on log entries) was restructured from a flat list of token-category costs into three buckets (input, output, additional), each with an optional nested details object, that reconcile to total_cost.

What changed: the flat fields (input_tokens_cost, output_tokens_cost, reasoning_tokens_cost, citation_tokens_cost, search_queries_cost, request_cost) were replaced by input_cost, output_cost, and additional_cost aggregates plus input_cost_details, output_cost_details, and additional_cost_details. When the category split is populated, input_cost + output_cost + additional_cost == total_cost. A cost parsed from the legacy bare-number shape is the exception: UnmarshalJSON sets only total_cost and leaves the category fields zero, so treat total_cost as authoritative and check the category fields before relying on the equality.

Who is affected: any client that parses the cost object from an inference response or the logs API, any Go code that reads schemas.BifrostCost, and any custom framework/logstore implementation.

How to fix it: remap the fields you read using the table below.
