---
title: "BigQuery"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/bigquery.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use BigQuery."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-bigquery-2.md
---

# BigQuery

> Source: https://docs.getbifrost.ai/features/observability/bigquery.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use BigQuery.

> Stream every LLM trace into Google BigQuery as one row per request for SQL-based analytics, cost reporting, and long-term retention.

## Overview

The BigQuery plugin stores a structured record of every request that flows through Bifrost in a Google BigQuery table. Each completed trace becomes a single row — provider, model, token usage, cost, latency breakdown, governance attribution, and (optionally) the full conversation — so you can run SQL analytics, build dashboards, and retain history for as long as your BigQuery dataset keeps it.

Unlike the [OTel](by-subject/bifrost/features/bifrost-features-observability-otel.md) and [Datadog](by-subject/bifrost/features/bifrost-features-observability-datadog.md) connectors, which stream spans to a tracing backend, the BigQuery plugin writes a flat, query-optimized table. It is ideal when you want to own the data, join it against your warehouse, or report on cost and usage with plain SQL.

> [!NOTE]
>
> The BigQuery plugin is a Bifrost Enterprise feature.

Key benefits:

* SQL-native analytics — Query traces directly, or join them against the rest of your warehouse.
* One row per request — A wide, denormalized table that is easy to aggregate, with no span-tree traversal.
* Cost & token attribution — Per-request cost plus fine-grained token breakdowns, attributable to teams, customers, virtual keys, and users.
* Long-term retention — Keep history far beyond what a logs database or APM retention window allows.
* Zero request-latency impact — Traces are buffered and flushed asynchronously in the background.

## Authentication

The plugin supports two ways to authenticate with Google Cloud:

| Mode | When to use | How |
| - | - | - |
| Application Default Credentials (ADC) | Recommended. Works out of the box on GKE, Cloud Run, and GCE using the workload's attached service account. | Omit service_account_key. |
| Service Account Key | Running outside GCP, or when you need an explicit key. | Set service_account_key to the service account JSON, typically via an env.VAR_NAME reference. |

> [!WARNING]
>
> When you provide a service_account_key, pass it as an env.VAR_NAME reference rather than pasting the raw JSON into stored configuration. The referenced environment variable should contain the unescaped service account JSON (for example '{"project_number": ...}'). The resolved value is never persisted, and API responses redact it.

The service account (whether from ADC or an explicit key) needs permission to read/write the target table and, if create_table_if_not_exists is enabled, to create datasets and tables — for example the roles/bigquery.dataEditor role on the dataset (plus roles/bigquery.user on the project for job execution).

## Configuration

> [tab] Web UI
>
> 1. Open the Observability page in the Bifrost dashboard.
>
> 2. Select the BigQuery connector.
>
> 3. Fill in the configuration fields:
>    * GCP Project ID — the project that contains your dataset (required).
>    * Dataset ID and Table ID — defaults are bifrost_traces and traces.
>    * Location — the dataset region (e.g. US, EU, us-central1).
>    * Authentication Mode — Application Default Credentials (recommended) or Service Account Key.
>    * Disable Content Logging, Auto-Create Table, Request Headers, Flush Interval, Buffer Size, and Custom Labels as needed.
>
> 4. Toggle Enabled on and click Save BigQuery Configuration.
>
>    BigQuery connector configuration in the Observability page
>
> > [!TIP]
> >
> > If you turn Auto-Create Table off, the form exposes a View table schema dialog with a ready-to-run CREATE TABLE statement (including partitioning and clustering) that you can copy and run in BigQuery yourself. See Table Schema below.
