---
title: "Incidents and Monitoring: Waiting for traffic"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/incidents-and-monitoring.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Incidents and Monitoring: Waiting for traffic."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring-5.md
---

# Incidents and Monitoring

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/incidents-and-monitoring.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incidents and Monitoring: Waiting for traffic.

## Waiting for traffic

The Groq llama-3.3-70b-versatile row failed briefly, its key recovering for the rest of the day with no traffic, and an incident waiting for traffic

What you see: a key stays Recovering for hours, and its incident shows Waiting for traffic.

What it means: the key came back after a failure, but no request has reached it for an hour, so adaptive routing has not seen it serve its share yet. This is common for a provider that only serves as a fallback.

What to do: nothing. The next requests that reach it confirm the recovery.
