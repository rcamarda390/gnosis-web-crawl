---
title: "How Adaptive Routing Works: Requests that name a provider (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/how-it-works.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use How Adaptive Routing Works: Requests that name a provider (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works-4.md
---

# How Adaptive Routing Works

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/how-it-works.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Adaptive Routing Works: Requests that name a provider (cont. 1).

## Requests that name a provider (cont. 1)

* With Redirect To set to Best healthy provider, the request goes to a healthy provider that adaptive routing picks among the others serving the same model.
* With Redirect To set to The request's own fallbacks, it goes to the first of its own fallbacks that is not failing, whatever its provider or model. When every fallback is failing, the best healthy provider is used instead.
* The failing provider stays as the last fallback, since a node's view of a failure can be out of date.
* If nothing healthier is available, the request stays on the named provider.
* If a held key on the named provider is due for its check, the request goes to the named provider to check it, with the healthy providers behind it.
* While the named provider is recovering, requests that name it are sent to it, so its recovery can be measured. Turn on Add Fallbacks When a Provider Is Named so those requests fall back if it is still down.

Each node judges failures from its own traffic, so whether a request is redirected can differ between nodes and over time.

## Key pins and direct keys

* A key pinned by the caller (x-bf-api-key-id or x-bf-api-key) applies to the first provider of the chain, its retries included. When adaptive routing redirects the request to another provider, the pin goes with it: if the new provider has no such key, the attempt fails without a call and the request moves to its fallbacks. The pin is not carried to the failing provider kept as the last fallback.
* A key pinned by a routing rule outranks the caller's pin on the primary attempt (see [Fallback Chain](https://docs.getbifrost.ai/providers/routing-rules.md#fallback-chain)) and stays with its provider. When the request is redirected, the failing provider kept as the last fallback still uses the rule's key.
* A key the caller sends in the request (x-bf-direct-key) is used on the first provider the request is routed to, whichever that is. Picking a provider for a request that names none, redirecting a failing provider, and a [circuit breaker](by-subject/bifrost/enterprise/bifrost-enterprise-circuit-breaker.md) redirect can each send that key to a provider it was not issued for. Fallbacks always use the provider's own keys. For traffic that brings its own keys, name the provider and keep redirecting and cross-provider circuit breaker policies off.

## Held keys

Error rates describe how a key is doing. Some provider answers say more than that: the key is rejected, its account is out of credit, it cannot reach the model, the model was retired, the provider refuses the region, or it is rate limited. These answers repeat on every request until something changes, so waiting for an error rate to climb only costs requests.

When a provider gives one of these answers, adaptive routing holds the key. A held key is out of rotation on every node, and its state is Failed with the provider's reason. After a wait, one request is let through to check whether the key serves again.

## What holds a key

| Reason (dashboard) | failure_class | What is held | Longest wait without a provider hint |
| - | - | - | - |
| Key rejected | credential | The whole key, for every model | 15 minutes |
| Out of quota | quota | The whole key, for every model. A quota that applies to one model is treated as a rate limit. | 5 minutes |
| No model access | model_access | The model | 5 minutes |
| Model retired | model_gone | The model | 30 minutes |
| Region blocked | region_blocked | The model | 15 minutes |
| Rate limited | rate_limit | The model | 2 minutes |

Transient failures (network errors, and a 500, 502, 503, 504 or 529 that does not report a rate limit), request errors (caller_fault), timeouts (timeout), cancellations (cancelled) and unrecognised failures (unknown) never hold a key. A 5xx that reports a rate limit is classed rate_limit and holds the model like a 429.

A hold on one model leaves the key serving its other models. A key that cannot reach gpt-4o on one Azure resource keeps serving gpt-4o-mini there.
