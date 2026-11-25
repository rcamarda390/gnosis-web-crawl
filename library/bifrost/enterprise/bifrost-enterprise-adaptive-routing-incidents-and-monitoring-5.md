---
title: "Incidents and Monitoring: Key rejected"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/incidents-and-monitoring.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Incidents and Monitoring: Key rejected."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring-4.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring-6.md
---

# Incidents and Monitoring

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/incidents-and-monitoring.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incidents and Monitoring: Key rejected.

## Key rejected

The OpenAI gpt-4o row with prod-key-2 hatched as held for the last two hours, and an incident that needs attention: key rejected, held the key and checked it 9 times

What you see: a key row turns hatched red with a Held chip, the provider row shows 1 key held, and an incident on Key, every model says Needs attention with cause Key rejected.

What it means: the provider returned an authentication error for the key, for example because it was revoked or rotated outside Bifrost. The key is out of rotation on every node and gets one request after each wait. The provider's other keys carry its traffic.

What to do: replace the key in the provider's settings. Editing the key releases the hold, and adaptive routing checks the new key with live traffic. To check the existing key at once, release it from Held keys.

## Key rate limited

The Azure gpt-4o row with eu-key-1 briefly hatched amber, and a resolved incident: rate limited, held the key and checked it once

What you see: a short amber hatch on one key and a resolved incident with cause Rate limited.

What it means: the provider rate limited the key for one model. Adaptive routing held it for as long as the provider asked (or a short wait when it did not say), sent its traffic to the other keys, and the first check after the wait served.

What to do: nothing, unless it keeps happening. Frequent rate limits on one key mean it needs more capacity or another key alongside it.

## Provider outage

The AWS Bedrock claude-sonnet-4-5 row and both its keys Failed for six hours, the keys recovering afterwards, and a resolved incident: every key under it failed, moved traffic off

What you see: a provider row and all of its keys turn Failed together, the keys pass through Recovering when it ends, and an incident on Provider · model says Every key under it failed and Moved traffic off.

What it means: the provider was down or erroring for the model. Requests that did not name a provider were sent to the other providers for the model. Requests that named it were moved only with redirecting on, and those count in Requests saved.

What to do: nothing for requests adaptive routing could move. If the incident shows requests failing with nothing healthier to send them to, add another provider for the model, or a fallback to the requests or a routing rule.

## Key out of quota, recovering

The Anthropic claude-sonnet-4-5 row degraded while backup-key was held for out of quota, the key recovering after it was edited, and a recovering incident: held the key and checked it 51 times

What you see: a key held for Out of quota keeps its provider Degraded while the provider's other keys serve. After the quota is fixed the key shows Recovering, and the incident's Recent changes shows the key edit.

What it means: the key's account ran out of credit, so every model on it was held. Editing the key released the hold, and the key is earning its traffic back.

What to do: nothing more. The incident resolves once the key serves its share cleanly.

## Requests kept on a failing provider

The OpenAI gpt-4o-mini row Failed for the last four hours, an incident that needs attention because requests that name the provider keep failing while redirecting is off, and the Kept on it figure

What you see: a provider is Failed, its incident Needs attention, Requests failed says how many were kept on a failing provider, and the incident counts them under Kept on it.

What it means: these requests named the provider, by provider/model, a routing rule or the virtual key, and Redirect Away from Failing Providers is off, so adaptive routing left them on it.

What to do: turn on Redirect Away from Failing Providers, and Add Fallbacks When a Provider Is Named if you want those requests to fall back while the provider recovers. Or give the requests fallbacks of their own.
