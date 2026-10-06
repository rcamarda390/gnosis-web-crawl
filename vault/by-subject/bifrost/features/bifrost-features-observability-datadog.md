---
title: "Datadog"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Datadog."
relates_to: ["bifrost-features-observability-datadog-2"]
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Datadog.

> Native Datadog integration for APM traces, LLM Observability, and metrics

## Overview

<Frame>
  <img src="https://mintcdn.com/bifrost/HE3esZlo6PW0-gsx/media/dd-trace.png?fit=max&auto=format&n=HE3esZlo6PW0-gsx&q=85&s=0cdb006e115843fd17c76077b219fc2e" alt="Datadog LLM Observability dashboard" width="2200" height="1218" data-path="media/dd-trace.png" />
</Frame>

The **Datadog plugin** provides native integration with the Datadog observability platform, offering three pillars of observability for your LLM operations:

* **APM Traces** - Distributed tracing via dd-trace-go v2 with W3C Trace Context support for end-to-end request visibility
* **LLM Observability** - Native Datadog LLM Obs integration for AI/ML-specific monitoring
* **Metrics** - Operational metrics via DogStatsD or the Metrics API

Unlike the [OTel plugin](/features/observability/otel) which sends generic OpenTelemetry data, the Datadog plugin leverages Datadog's native SDKs for richer integration with Datadog-specific features like LLM Observability dashboards and ML App grouping.

***

## Deployment Modes

<Frame>
  <img src="https://mintcdn.com/bifrost/HE3esZlo6PW0-gsx/media/dd-mode.png?fit=max&auto=format&n=HE3esZlo6PW0-gsx&q=85&s=c907bef2a9c33c241a04572ec73723c6" alt="Datadog LLM Observability dashboard" width="2294" height="1086" data-path="media/dd-mode.png" />
</Frame>

The plugin supports two deployment modes:

| Mode | Description | Requirements | Best For |
| - | - | - | - |
| **Agent** (default) | Sends data through a local Datadog Agent | Datadog Agent running on host | Production deployments with existing agent infrastructure |
| **Agentless** | Sends data directly to Datadog APIs | API key only | Serverless, containers, or simplified deployments |

## Agent Mode

In agent mode, the plugin communicates with a locally running Datadog Agent:

* **APM Traces** → Agent at `localhost:8126`
* **Metrics** → DogStatsD at `localhost:8125`

The agent handles batching, retries, and provides lower latency. This is the recommended mode for production deployments where you already have the Datadog Agent installed.

## Agentless Mode

In agentless mode, the plugin sends data directly to Datadog's intake APIs (`{site}` is your configured Datadog site, e.g. `datadoghq.com`):

* **LLM Observability** → `https://api.{site}/api/intake/llm-obs/v1/trace/spans`
* **Metrics** → `https://api.{site}` Metrics API (series to `/api/v2/series`, distributions to `/api/v1/distribution_points`)

This mode requires an API key but simplifies deployment by eliminating the need for a local agent. Ideal for serverless environments, Kubernetes pods, or quick testing.

<Note>
  Datadog officially supports agentless submission for [LLM Observability](https://docs.datadoghq.com/llm_observability/instrumentation/api/) and [metrics](https://docs.datadoghq.com/api/latest/metrics/), but **not** for general APM tracing - the [dd-trace-go setup](https://docs.datadoghq.com/tracing/trace_collection/dd_libraries/go/) assumes a running Agent (or the serverless extension). The plugin points the tracer at the public trace intake so APM spans are still emitted, but if you need fully-supported APM, run the Datadog Agent (agent mode). LLM Observability and metrics are unaffected.
</Note>

***
