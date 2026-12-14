---
title: "Session Affinity: A virtual key that load balances"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/session-affinity.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Session Affinity: A virtual key that load balances."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-session-affinity.md
  - by-subject/bifrost/providers/bifrost-providers-session-affinity-6.md
  - by-subject/bifrost/providers/bifrost-providers-session-affinity-8.md
---

# Session Affinity

> Source: https://docs.getbifrost.ai/providers/session-affinity.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Session Affinity: A virtual key that load balances.

## A virtual key that load balances

A virtual key allows gpt-4o on OpenAI with weight 70 and Azure with weight 30. Azure has two keys. A Claude Code session sends its session header on every request.

1. Turn 1: governance rolls the weights and picks Azure, with OpenAI as the fallback. Key selection picks Azure key prod-eu-2. The request is served, and the session is bound to Azure for gpt-4o and to prod-eu-2 on Azure.
2. Turn 2: governance rolls OpenAI this time and builds the chain [openai, azure]. Affinity moves Azure to the front and the trail says Session stays on azure/gpt-4o for gpt-4o; routing proposed openai/gpt-4o. Key selection reuses prod-eu-2. The Azure prompt cache warmed by turn 1 is hit.
3. Turn 3: the virtual key's Azure budget is exhausted, so governance excludes Azure and offers only OpenAI. The bound provider is not in the chain, so the binding is deleted with …which this request cannot use… in the trail. OpenAI serves and the session rebinds to OpenAI and to the OpenAI key that served.

## A fallback that serves

The same session is bound to Azure and prod-eu-2.

1. Azure returns a server error on every retry. Retries reuse prod-eu-2, because the session is bound to it.
2. The fallback attempt on OpenAI selects a key freely, say openai-main, and serves.
3. The session moves: the provider binding now points at OpenAI, and a key binding for OpenAI and gpt-4o points at openai-main. The Azure key binding is deleted, because the request followed prod-eu-2 and it did not serve; if Azure serves this session again, a key is picked normally and bound.
4. The next turn's chain, whatever governance rolls, is reordered to put OpenAI first.

## A provider that fails on one node (Enterprise)

A three-node cluster. The session is bound to Azure and prod-eu-2.

1. Azure starts timing out. Node B's Adaptive Load Balancer marks the Azure direction for gpt-4o as failed after every key in it has failed.
2. The next request lands on node B. Before following the binding, affinity asks the load balancer and learns the direction is failed. The binding is dropped, replicated to nodes A and C, and the trail says …which is failing on this node, so the routing decision stands. The load balancer's own choice, OpenAI, serves, and the session rebinds to OpenAI.
3. Had the request landed on node A before A observed the failure, A would have followed the Azure binding. The request would then fail on Azure, the fallback would serve, and the session would move exactly as in the fallback walk-through.
