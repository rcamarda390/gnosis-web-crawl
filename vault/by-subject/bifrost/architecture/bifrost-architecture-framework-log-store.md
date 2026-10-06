---
title: "Log Store"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/framework/log-store.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Log Store."
relates_to: ["bifrost-architecture-framework-log-store-2"]
---

# Log Store

> Source: https://docs.getbifrost.ai/architecture/framework/log-store.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Log Store.

> A robust and queryable system for persisting API request and response logs, with support for multiple database backends.

The LogStore is a core component of the Bifrost framework responsible for capturing, storing, and retrieving detailed logs of API requests and responses. It provides a persistent, queryable audit trail of all activity passing through the gateway, which is essential for debugging, monitoring, analytics, and compliance.

## Core Features

* **Persistent Logging**: Automatically saves detailed information about each API request, including input, output, status, latency, and cost.
* **Multiple Backend Support**: Comes with built-in support for SQLite, PostgreSQL, and ClickHouse, allowing you to choose the best storage solution for your deployment needs.
* **Rich Querying and Filtering**: A powerful search API allows you to filter and sort logs based on a wide range of criteria such as provider, model, status, latency, cost, and content.
* **Performance Analytics**: The search functionality also provides aggregated statistics, including total requests, success rate, average latency, total tokens, and total cost for the queried data.
* **Structured Data Model**: Logs are stored in a structured format, with complex objects like message history and tool calls serialized as JSON for efficient storage and retrieval.
* **Automatic Data Management**: Includes GORM hooks to automatically handle JSON serialization/deserialization and to build a searchable content summary.

## Architecture

The LogStore is built around the `LogStore` interface, which defines the standard methods for interacting with the log database. The primary implementation, `RDBLogStore`, uses GORM to provide an abstraction over relational databases.

## Supported Backends

* **SQLite**: The default, file-based database, ideal for local development and smaller, single-node deployments.
* **PostgreSQL**: A production-ready database for scalable and high-availability deployments.
* **ClickHouse**: A column-oriented database for high-volume log storage and analytics.

The backend is configured in Bifrost's main configuration file.

## Hiding request types from the dashboard

Set `client.hidden_request_types` to an array of request type strings in `config.json`:

```json theme={null}
{
  "client": {
    "hidden_request_types": ["count_tokens", "embedding"]
  }
}
```

For Helm deployments, use `storage.logsStore.hiddenRequestTypes`:

```yaml theme={null}
storage:
  logsStore:
    hiddenRequestTypes:
      - count_tokens
      - embedding
```

The setting is also editable in the UI under **Logs Settings** as **Hidden Request Types**.
Changes from either place apply to the next request, no restart needed. The value is stored
on the client config and reconciled like every other client setting on boot: when
`config.json` changed, the file value is applied; when it is unchanged, edits made in the
UI are kept.

This setting hides matching log rows from the dashboard and log read APIs, including
pagination counts, statistics, charts, rankings, session details, and filter options.
A direct lookup of a hidden log returns not found. All requests continue to be logged
in the database; logging, retention, deletion, and cost recalculation are unchanged.
MCP tool logs are unaffected.

Use exact request type values, such as `count_tokens`, `embedding`, `chat_completion`,
`chat_completion_stream`, `responses`, or `responses_stream`. Streaming and
non-streaming types are separate. An omitted or empty array shows all request types.
The setting works with SQLite, PostgreSQL, and ClickHouse, including object storage
for log payloads.
